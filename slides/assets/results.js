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
    "nn_available": true
  },
  "part1": {
    "test_metrics": [
      {
        "model": "XGBoost",
        "split": "test",
        "accuracy": 0.7511825922421949,
        "precision": 0.5227882037533512,
        "recall": 0.6964285714285714,
        "f1": 0.5972434915773354,
        "roc_auc": 0.8176365140650854
      },
      {
        "model": "RandomForest",
        "split": "test",
        "accuracy": 0.7587511825922422,
        "precision": 0.5310173697270472,
        "recall": 0.7642857142857142,
        "f1": 0.6266471449487555,
        "roc_auc": 0.8390949623092481
      },
      {
        "model": "GradientBoosting",
        "split": "test",
        "accuracy": 0.7587511825922422,
        "precision": 0.5362318840579711,
        "recall": 0.6607142857142857,
        "f1": 0.592,
        "roc_auc": 0.8221502114359256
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
        "accuracy": 0.7540208136234626,
        "precision": 0.5294117647058824,
        "recall": 0.6725978647686833,
        "f1": 0.5924764890282131,
        "roc_auc": 0.8118006383681258
      },
      {
        "model": "RandomForest",
        "split": "validation",
        "accuracy": 0.7568590350047304,
        "precision": 0.5309278350515464,
        "recall": 0.7330960854092526,
        "f1": 0.6158445440956651,
        "roc_auc": 0.8240039255970943
      },
      {
        "model": "GradientBoosting",
        "split": "validation",
        "accuracy": 0.7625354777672658,
        "precision": 0.5474683544303798,
        "recall": 0.6156583629893239,
        "f1": 0.5795644891122278,
        "roc_auc": 0.8085675239388048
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
      "accuracy": 0.7530747398297067,
      "precision": 0.5221445221445221,
      "recall": 0.8,
      "f1": 0.6318758815232722,
      "roc_auc": 0.8502390145247287
    },
    "nn_val": {
      "model": "NeuralNetwork",
      "split": "validation",
      "accuracy": 0.7464522232734153,
      "precision": 0.5155875299760192,
      "recall": 0.7651245551601423,
      "f1": 0.6160458452722063,
      "roc_auc": 0.8275121987012511
    }
  }
};
