window.REPRO_RESULTS = {
  "summary": {
    "dataset_path": "C:\\Users\\hosyb\\Workspace\\ML\\nlppaper\\data\\raw\\Telco-Customer-Churn.csv",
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
    "nn_available": true
  },
  "part1": {
    "test_metrics": [
      {
        "model": "XGBoost",
        "split": "test",
        "accuracy": 0.7540208136234626,
        "precision": 0.527027027027027,
        "recall": 0.6964285714285714,
        "f1": 0.6,
        "roc_auc": 0.816420757492186
      },
      {
        "model": "RandomForest",
        "split": "test",
        "accuracy": 0.7568590350047304,
        "precision": 0.5281173594132029,
        "recall": 0.7714285714285715,
        "f1": 0.6269956458635704,
        "roc_auc": 0.8392259606545321
      },
      {
        "model": "GradientBoosting",
        "split": "test",
        "accuracy": 0.7587511825922422,
        "precision": 0.5366568914956011,
        "recall": 0.6535714285714286,
        "f1": 0.5893719806763285,
        "roc_auc": 0.8187235705092848
      },
      {
        "model": "LogisticRegression",
        "split": "test",
        "accuracy": 0.7398297067171239,
        "precision": 0.5056179775280899,
        "recall": 0.8035714285714286,
        "f1": 0.6206896551724138,
        "roc_auc": 0.8462676962676963
      },
      {
        "model": "KNN",
        "split": "test",
        "accuracy": 0.7332071901608326,
        "precision": 0.4975247524752475,
        "recall": 0.7178571428571429,
        "f1": 0.5877192982456141,
        "roc_auc": 0.7881159220444934
      }
    ],
    "validation_metrics": [
      {
        "model": "XGBoost",
        "split": "validation",
        "accuracy": 0.7511825922421949,
        "precision": 0.5257142857142857,
        "recall": 0.6548042704626335,
        "f1": 0.5832012678288431,
        "roc_auc": 0.8097873940639101
      },
      {
        "model": "RandomForest",
        "split": "validation",
        "accuracy": 0.7540208136234626,
        "precision": 0.5265822784810127,
        "recall": 0.7402135231316725,
        "f1": 0.6153846153846154,
        "roc_auc": 0.8255150053197343
      },
      {
        "model": "GradientBoosting",
        "split": "validation",
        "accuracy": 0.7625354777672658,
        "precision": 0.5490196078431373,
        "recall": 0.597864768683274,
        "f1": 0.5724020442930153,
        "roc_auc": 0.8092531276369372
      },
      {
        "model": "LogisticRegression",
        "split": "validation",
        "accuracy": 0.7483443708609272,
        "precision": 0.5180722891566265,
        "recall": 0.7651245551601423,
        "f1": 0.617816091954023,
        "roc_auc": 0.8257603551381296
      },
      {
        "model": "KNN",
        "split": "validation",
        "accuracy": 0.7209082308420057,
        "precision": 0.4818652849740932,
        "recall": 0.6619217081850534,
        "f1": 0.5577211394302849,
        "roc_auc": 0.7736590600579667
      }
    ]
  },
  "part2": {
    "nn_test": {
      "model": "NeuralNetwork",
      "split": "test",
      "accuracy": 0.7644276253547777,
      "precision": 0.5392405063291139,
      "recall": 0.7607142857142857,
      "f1": 0.6311111111111111,
      "roc_auc": 0.8517788196359626
    },
    "nn_val": {
      "model": "NeuralNetwork",
      "split": "validation",
      "accuracy": 0.7445600756859035,
      "precision": 0.5140664961636828,
      "recall": 0.7153024911032029,
      "f1": 0.5982142857142857,
      "roc_auc": 0.8274342370767143
    }
  }
};
