from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple

import joblib
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from imblearn.over_sampling import SMOTE
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, OrdinalEncoder
from xgboost import XGBClassifier

RANDOM_STATE = 42
DATA_URLS = [
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv",
    "https://raw.githubusercontent.com/blastchar/telco-customer-churn/master/Telco-Customer-Churn.csv",
]


def ensure_dataset(dataset_path: Path) -> None:
    if dataset_path.exists():
        return

    dataset_path.parent.mkdir(parents=True, exist_ok=True)
    for url in DATA_URLS:
        try:
            frame = pd.read_csv(url)
            if "customerID" in frame.columns and "Churn" in frame.columns:
                frame.to_csv(dataset_path, index=False)
                print(f"Downloaded dataset from: {url}")
                return
        except Exception as exc:  # noqa: BLE001
            print(f"Failed to download from {url}: {exc}")

    raise RuntimeError(
        "Could not download Telco churn dataset automatically. "
        "Please place Telco-Customer-Churn.csv in data/raw/."
    )


def load_data(dataset_path: Path) -> pd.DataFrame:
    df = pd.read_csv(dataset_path)

    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    if "customerID" in df.columns:
        df = df.drop(columns=["customerID"])

    if "Churn" not in df.columns:
        raise ValueError("Expected target column 'Churn' in dataset.")

    if not pd.api.types.is_numeric_dtype(df["Churn"]):
        df["Churn"] = df["Churn"].astype(str).str.strip().map({"Yes": 1, "No": 0})

    df = df.dropna(subset=["Churn"]).copy()
    df["Churn"] = df["Churn"].astype(int)
    return df


def split_dataset(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, pd.Series]:
    X = df.drop(columns=["Churn"])
    y = df["Churn"]

    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X,
        y,
        test_size=0.15,
        stratify=y,
        random_state=RANDOM_STATE,
    )

    val_fraction = 0.15 / 0.85
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val,
        y_train_val,
        test_size=val_fraction,
        stratify=y_train_val,
        random_state=RANDOM_STATE,
    )

    return X_train, X_val, X_test, y_train, y_val, y_test


def detect_feature_groups(X_train: pd.DataFrame) -> Tuple[List[str], List[str], List[str]]:
    numeric_features = X_train.select_dtypes(include=[np.number]).columns.tolist()
    categorical_features = [col for col in X_train.columns if col not in numeric_features]

    binary_features = [
        col for col in categorical_features if X_train[col].nunique(dropna=True) == 2
    ]
    multiclass_features = [
        col for col in categorical_features if col not in binary_features
    ]

    return numeric_features, binary_features, multiclass_features


def build_preprocessor(
    numeric_features: List[str],
    binary_features: List[str],
    multiclass_features: List[str],
) -> ColumnTransformer:
    transformers = []

    if numeric_features:
        numeric_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", MinMaxScaler()),
            ]
        )
        transformers.append(("num", numeric_pipeline, numeric_features))

    if binary_features:
        binary_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                (
                    "encoder",
                    OrdinalEncoder(
                        handle_unknown="use_encoded_value",
                        unknown_value=-1,
                    ),
                ),
            ]
        )
        transformers.append(("bin", binary_pipeline, binary_features))

    if multiclass_features:
        multiclass_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                (
                    "encoder",
                    OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                ),
            ]
        )
        transformers.append(("cat", multiclass_pipeline, multiclass_features))

    return ColumnTransformer(
        transformers=transformers,
        remainder="drop",
        verbose_feature_names_out=False,
    )


def build_models() -> Dict[str, object]:
    return {
        "XGBoost": XGBClassifier(
            learning_rate=0.1,
            max_depth=6,
            n_estimators=300,
            colsample_bytree=0.8,
            subsample=0.8,
            objective="binary:logistic",
            eval_metric="logloss",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "RandomForest": RandomForestClassifier(
            n_estimators=500,
            max_depth=10,
            min_samples_split=4,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "LogisticRegression": LogisticRegression(
            penalty="l2",
            C=1.0,
            solver="lbfgs",
            max_iter=2000,
            random_state=RANDOM_STATE,
        ),
        "KNN": KNeighborsClassifier(
            n_neighbors=5,
            metric="euclidean",
            weights="uniform",
        ),
    }


def model_probabilities(model: object, X: np.ndarray) -> np.ndarray:
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, 1]

    if hasattr(model, "decision_function"):
        raw_scores = model.decision_function(X)
        return 1.0 / (1.0 + np.exp(-raw_scores))

    raise ValueError("Model does not support probability estimation.")


def evaluate_model(model: object, X: np.ndarray, y: pd.Series) -> Dict[str, float]:
    y_true = y.to_numpy()
    y_prob = model_probabilities(model, X)
    y_pred = (y_prob >= 0.5).astype(int)

    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_true, y_prob),
    }


def plot_confusion(y_true: pd.Series, y_prob: np.ndarray, model_name: str, figure_path: Path) -> None:
    y_pred = (y_prob >= 0.5).astype(int)
    cm = confusion_matrix(y_true, y_pred)

    plt.figure(figsize=(5, 4))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False)
    plt.title(f"Confusion Matrix - {model_name}")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig(figure_path, dpi=150)
    plt.close()


def plot_roc_curves(
    probabilities_by_model: Dict[str, np.ndarray],
    y_true: pd.Series,
    figure_path: Path,
) -> None:
    plt.figure(figsize=(7, 5))

    for model_name, y_prob in probabilities_by_model.items():
        fpr, tpr, _ = roc_curve(y_true, y_prob)
        auc_score = roc_auc_score(y_true, y_prob)
        plt.plot(fpr, tpr, label=f"{model_name} (AUC={auc_score:.3f})")

    plt.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Random")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curves on Test Set")
    plt.legend()
    plt.tight_layout()
    plt.savefig(figure_path, dpi=150)
    plt.close()


def run_experiment(dataset_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)

    ensure_dataset(dataset_path)
    df = load_data(dataset_path)

    X_train, X_val, X_test, y_train, y_val, y_test = split_dataset(df)
    numeric_features, binary_features, multiclass_features = detect_feature_groups(X_train)

    preprocessor = build_preprocessor(
        numeric_features=numeric_features,
        binary_features=binary_features,
        multiclass_features=multiclass_features,
    )

    X_train_processed = preprocessor.fit_transform(X_train)
    X_val_processed = preprocessor.transform(X_val)
    X_test_processed = preprocessor.transform(X_test)

    smote = SMOTE(random_state=RANDOM_STATE)
    X_train_balanced, y_train_balanced = smote.fit_resample(X_train_processed, y_train)

    models = build_models()

    metric_rows = []
    test_probabilities = {}
    trained_models = {}

    for model_name, model in models.items():
        model.fit(X_train_balanced, y_train_balanced)
        trained_models[model_name] = model

        val_scores = evaluate_model(model, X_val_processed, y_val)
        test_scores = evaluate_model(model, X_test_processed, y_test)

        metric_rows.append(
            {
                "model": model_name,
                "split": "validation",
                **val_scores,
            }
        )
        metric_rows.append(
            {
                "model": model_name,
                "split": "test",
                **test_scores,
            }
        )

        y_prob_test = model_probabilities(model, X_test_processed)
        test_probabilities[model_name] = y_prob_test
        plot_confusion(
            y_true=y_test,
            y_prob=y_prob_test,
            model_name=model_name,
            figure_path=figure_dir / f"confusion_{model_name.lower()}.png",
        )

    metrics_df = pd.DataFrame(metric_rows)
    metrics_df.to_csv(output_dir / "metrics.csv", index=False)

    test_metrics = metrics_df[metrics_df["split"] == "test"].copy()
    best_model_name = test_metrics.sort_values("f1", ascending=False).iloc[0]["model"]

    joblib.dump(
        {
            "preprocessor": preprocessor,
            "model": trained_models[best_model_name],
            "model_name": best_model_name,
        },
        output_dir / "best_model.joblib",
    )

    plot_roc_curves(
        probabilities_by_model=test_probabilities,
        y_true=y_test,
        figure_path=figure_dir / "roc_curves_test.png",
    )

    summary = {
        "dataset_path": str(dataset_path),
        "n_rows": int(df.shape[0]),
        "n_columns": int(df.shape[1]),
        "split_sizes": {
            "train": int(len(X_train)),
            "validation": int(len(X_val)),
            "test": int(len(X_test)),
        },
        "target_rate": {
            "train_before_smote": float(y_train.mean()),
            "train_after_smote": float(np.mean(y_train_balanced)),
            "validation": float(y_val.mean()),
            "test": float(y_test.mean()),
        },
        "feature_groups": {
            "numeric": numeric_features,
            "binary": binary_features,
            "multiclass": multiclass_features,
        },
        "best_model_by_test_f1": best_model_name,
    }

    with (output_dir / "summary.json").open("w", encoding="utf-8") as fp:
        json.dump(summary, fp, indent=2)

    project_root = Path(__file__).resolve().parents[1]
    slide_results_path = export_slide_results(
        metrics_df=metrics_df,
        summary=summary,
        project_root=project_root,
    )

    print("Run completed.")
    print(f"Dataset saved at: {dataset_path}")
    print(f"Metrics file: {output_dir / 'metrics.csv'}")
    print(f"Summary file: {output_dir / 'summary.json'}")
    print(f"Slide data file: {slide_results_path}")


def _to_builtin(value: object) -> object:
    if isinstance(value, (np.integer, np.floating)):
        return value.item()
    return value


def _records_from_dataframe(df: pd.DataFrame) -> List[Dict[str, object]]:
    records: List[Dict[str, object]] = []
    for _, row in df.iterrows():
        row_dict = {key: _to_builtin(val) for key, val in row.to_dict().items()}
        records.append(row_dict)
    return records


def export_slide_results(
    metrics_df: pd.DataFrame,
    summary: Dict[str, object],
    project_root: Path,
) -> Path:
    assets_dir = project_root / "slides" / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    payload = {
        "summary": summary,
        "test_metrics": _records_from_dataframe(
            metrics_df[metrics_df["split"] == "test"].copy()
        ),
        "validation_metrics": _records_from_dataframe(
            metrics_df[metrics_df["split"] == "validation"].copy()
        ),
    }

    output_path = assets_dir / "results.js"
    output_path.write_text(
        "window.REPRO_RESULTS = " + json.dumps(payload, indent=2) + ";\n",
        encoding="utf-8",
    )
    return output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Reproduce Boozary et al. (2025) churn pipeline with IBM Telco data"
    )
    parser.add_argument(
        "--dataset",
        type=Path,
        default=Path("data/raw/Telco-Customer-Churn.csv"),
        help="Path to Telco churn CSV dataset",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs"),
        help="Directory to store metrics, model artifacts, and figures",
    )
    return parser.parse_args()


def main() -> None:
    np.random.seed(RANDOM_STATE)
    args = parse_args()
    run_experiment(dataset_path=args.dataset, output_dir=args.output)


if __name__ == "__main__":
    main()
