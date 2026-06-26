from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)


def main():
    data_dir = Path("data/processed")
    report_dir = Path("reports")
    model_dir = report_dir / "models"

    report_dir.mkdir(parents=True, exist_ok=True)
    model_dir.mkdir(parents=True, exist_ok=True)

    X_train = np.load(data_dir / "X_train.npy")
    X_test = np.load(data_dir / "X_test.npy")
    y_train = np.load(data_dir / "y_train.npy")
    y_test = np.load(data_dir / "y_test.npy")

    models = {
        "logistic_regression": LogisticRegression(
            max_iter=2000,
            n_jobs=-1,
            class_weight="balanced",
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=300,
            random_state=42,
            n_jobs=-1,
            class_weight="balanced",
        ),
    }

    rows = []

    for name, model in models.items():
        print(f"\nTraining {name}")
        model.fit(X_train, y_train)

        pred = model.predict(X_test)

        if hasattr(model, "predict_proba"):
            score = model.predict_proba(X_test)[:, 1]
        else:
            score = model.decision_function(X_test)

        auroc = roc_auc_score(y_test, score)
        acc = accuracy_score(y_test, pred)
        cm = confusion_matrix(y_test, pred)

        print(f"Model: {name}")
        print(f"AUROC: {auroc:.4f}")
        print(f"Accuracy: {acc:.4f}")
        print("Confusion matrix:")
        print(cm)
        print(classification_report(y_test, pred, target_names=["young", "old"]))

        joblib.dump(model, model_dir / f"{name}.joblib")

        rows.append(
            {
                "model": name,
                "auroc": auroc,
                "accuracy": acc,
                "tn": int(cm[0, 0]),
                "fp": int(cm[0, 1]),
                "fn": int(cm[1, 0]),
                "tp": int(cm[1, 1]),
            }
        )

    results = pd.DataFrame(rows)
    results.to_csv(report_dir / "baseline_results.csv", index=False)

    print("\nSaved results to reports/baseline_results.csv")
    print(results)


if __name__ == "__main__":
    main()