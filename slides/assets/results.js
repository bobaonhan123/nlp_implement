window.REPRO_RESULTS = {
  "summary": {
    "dataset_path": "c:\\Users\\hosyb\\Workspace\\ML\\nlppaper\\data\\raw\\Telco-Customer-Churn.csv",
    "n_rows": 7043,
    "n_columns": 20,
    "split_sizes": {
      "train": 4929,
      "validation": 1057,
      "test": 1057
    },
    "target_rate": {
      "train_before_smote": 0.26536822884966527,
      "train_after_smote": 0.5,
      "validation": 0.26584673604541154,
      "test": 0.26490066225165565
    },
    "feature_groups": {
      "numeric": [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
      ],
      "binary": [
        "gender",
        "Partner",
        "Dependents",
        "PhoneService",
        "PaperlessBilling"
      ],
      "multiclass": [
        "MultipleLines",
        "InternetService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "Contract",
        "PaymentMethod"
      ]
    },
    "best_model_by_test_f1": "LogisticRegression"
  },
  "test_metrics": [
    {
      "model": "XGBoost",
      "split": "test",
      "accuracy": 0.7842951750236519,
      "precision": 0.5942028985507246,
      "recall": 0.5857142857142857,
      "f1": 0.5899280575539568,
      "roc_auc": 0.8289828093399522
    },
    {
      "model": "RandomForest",
      "split": "test",
      "accuracy": 0.7644276253547777,
      "precision": 0.5422343324250681,
      "recall": 0.7107142857142857,
      "f1": 0.615146831530139,
      "roc_auc": 0.8417976650119506
    },
    {
      "model": "LogisticRegression",
      "split": "test",
      "accuracy": 0.7473982970671712,
      "precision": 0.5149425287356322,
      "recall": 0.8,
      "f1": 0.6265734265734266,
      "roc_auc": 0.8466698841698842
    },
    {
      "model": "KNN",
      "split": "test",
      "accuracy": 0.6802270577105014,
      "precision": 0.43829787234042555,
      "recall": 0.7357142857142858,
      "f1": 0.5493333333333333,
      "roc_auc": 0.7525073542930686
    }
  ],
  "validation_metrics": [
    {
      "model": "XGBoost",
      "split": "validation",
      "accuracy": 0.7748344370860927,
      "precision": 0.5836575875486382,
      "recall": 0.5338078291814946,
      "f1": 0.5576208178438662,
      "roc_auc": 0.8113970723116998
    },
    {
      "model": "RandomForest",
      "split": "validation",
      "accuracy": 0.783349101229896,
      "precision": 0.5760233918128655,
      "recall": 0.701067615658363,
      "f1": 0.6324237560192616,
      "roc_auc": 0.8332171552261803
    },
    {
      "model": "LogisticRegression",
      "split": "validation",
      "accuracy": 0.7521286660359509,
      "precision": 0.5232273838630807,
      "recall": 0.7615658362989324,
      "f1": 0.6202898550724638,
      "roc_auc": 0.8278882488901933
    },
    {
      "model": "KNN",
      "split": "validation",
      "accuracy": 0.6792809839167455,
      "precision": 0.43776824034334766,
      "recall": 0.7259786476868327,
      "f1": 0.5461847389558233,
      "roc_auc": 0.7541342590894082
    }
  ]
};
