from pathlib import Path

import joblib
import numpy as np
import pandas as pd


def get_logistic_importance(model, genes):
    coefficients = model.coef_[0]

    results = pd.DataFrame(
        {
            "gene": genes,
            "importance": np.abs(coefficients),
            "coefficient": coefficients,
            "direction": np.where(coefficients > 0, "old_associated", "young_associated"),
        }
    )

    return results.sort_values("importance", ascending=False)


def get_random_forest_importance(model, genes):
    results = pd.DataFrame(
        {
            "gene": genes,
            "importance": model.feature_importances_,
        }
    )

    return results.sort_values("importance", ascending=False)


def main():
    data_dir = Path("data/processed")
    model_dir = Path("reports/models")
    report_dir = Path("reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    genes_df = pd.read_csv(data_dir / "genes.csv")

    if "gene_symbol" in genes_df.columns:
        genes = genes_df["gene_symbol"].to_numpy()
    else:
        genes = genes_df.iloc[:, 0].to_numpy()

    for model_path in sorted(model_dir.glob("*.joblib")):
        model_name = model_path.stem
        model = joblib.load(model_path)

        if model_name == "logistic_regression":
            results = get_logistic_importance(model, genes)
        elif model_name == "random_forest":
            results = get_random_forest_importance(model, genes)
        else:
            print(f"Skipping unsupported model: {model_name}")
            continue

        output_path = report_dir / f"{model_name}_feature_importance.csv"
        results.to_csv(output_path, index=False)

        print(f"\nTop 20 genes for {model_name}:")
        print(results.head(20).to_string(index=False))
        print(f"Saved {output_path}")


if __name__ == "__main__":
    main()