# Boozary et al. (2025) Reproduction - Customer Churn ML

This workspace reproduces the core machine learning pipeline described in:

**Boozary et al., 2025** - *Enhancing customer retention with machine learning: A comparative analysis of ensemble models for accurate churn prediction*.

## What is implemented

- Dataset proxy: IBM Telco Customer Churn (auto-download if not found locally)
- 70/15/15 split (train/validation/test), stratified by churn label
- Preprocessing pipeline:
  - Numerical missing values -> median imputation
  - Categorical missing values -> mode imputation
  - Binary categorical -> ordinal/binary encoding
  - Multi-class categorical -> one-hot encoding
  - Numerical scaling -> Min-Max normalization
- Imbalanced data handling:
  - SMOTE is applied **only to training data** after preprocessing
- Models with paper-aligned hyperparameters:
  - XGBoost
  - Random Forest
  - Logistic Regression
  - KNN
- Outputs:
  - metrics CSV
  - run summary JSON
  - confusion matrix plots and ROC plot
  - best model artifact (joblib)
  - auto-generated slide data (`slides/assets/results.js`)

## Run

From workspace root:

```powershell
C:/Users/hosyb/AppData/Local/Programs/Python/Python312/python.exe src/reproduce_boozary_2025.py
```

Optional custom paths:

```powershell
C:/Users/hosyb/AppData/Local/Programs/Python/Python312/python.exe src/reproduce_boozary_2025.py --dataset data/raw/Telco-Customer-Churn.csv --output outputs
```

## Generated outputs

- `data/raw/Telco-Customer-Churn.csv`
- `outputs/metrics.csv`
- `outputs/summary.json`
- `outputs/best_model.joblib`
- `outputs/figures/`
- `slides/assets/results.js`

## Slides (reveal.js)

- Deck file: `slides/index.html`
- Theme CSS: `slides/assets/custom.css`
- Data binding: `slides/assets/results.js` is refreshed on every training run.
