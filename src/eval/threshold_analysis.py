from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def evaluate_threshold(y_true, y_score, threshold):
    pred = (y_score >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred).ravel()

    return {
        "threshold": threshold,
        "accuracy": accuracy_score(y_true, pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, pred),
        "precision_old": precision_score(y_true, pred, zero_division=0),
        "recall_old": recall_score(y_true, pred, zero_division=0),
        "f1_old": f1_score(y_true, pred, zero_division=0),
        "tn": int(tn),
        "fp": int(fp),
        "fn": int(fn),
        "tp": int(tp),
    }


def main():
    data_dir = Path("data/processed")
    model_dir = Path("reports/models")
    report_dir = Path("reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    X_test = np.load(data_dir / "X_test.npy")
    y_test = np.load(data_dir / "y_test.npy")

    rows = []

    for model_path in sorted(model_dir.glob("*.joblib")):
        model_name = model_path.stem
        model = joblib.load(model_path)

        if hasattr(model, "predict_proba"):
            y_score = model.predict_proba(X_test)[:, 1]
        else:
            raw_score = model.decision_function(X_test)
            y_score = (raw_score - raw_score.min()) / (raw_score.max() - raw_score.min())

        auroc = roc_auc_score(y_test, y_score)

        for threshold in np.arange(0.10, 0.91, 0.05):
            result = evaluate_threshold(y_test, y_score, float(round(threshold, 2)))
            result["model"] = model_name
            result["auroc"] = auroc
            rows.append(result)

    results = pd.DataFrame(rows)
    results = results[
        [
            "model",
            "threshold",
            "auroc",
            "accuracy",
            "balanced_accuracy",
            "precision_old",
            "recall_old",
            "f1_old",
            "tn",
            "fp",
            "fn",
            "tp",
        ]
    ]

    results.to_csv(report_dir / "threshold_analysis.csv", index=False)

    best = (
        results.sort_values(["balanced_accuracy", "f1_old"], ascending=False)
        .groupby("model")
        .head(1)
    )

    best.to_csv(report_dir / "best_thresholds.csv", index=False)

    print("\nBest thresholds by balanced accuracy:")
    print(best.to_string(index=False))

    print("\nSaved:")
    print("- reports/threshold_analysis.csv")
    print("- reports/best_thresholds.csv")


if __name__ == "__main__":
    main()