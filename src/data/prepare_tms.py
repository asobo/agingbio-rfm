import argparse
from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import scanpy as sc
from sklearn.model_selection import train_test_split


def find_column(obs, candidates):
    lowered = {c.lower(): c for c in obs.columns}
    for candidate in candidates:
        if candidate.lower() in lowered:
            return lowered[candidate.lower()]
    raise ValueError(f"Could not find age column. Available: {list(obs.columns)}")


def make_binary_age_labels(age_values):
    age_raw = age_values.astype(str).str.lower()

    old_mask = age_raw.str.contains("old|aged|18|21|24|30", regex=True)
    young_mask = age_raw.str.contains("young|1|3|6", regex=True)

    labels = np.full(len(age_raw), -1, dtype=int)
    labels[young_mask.to_numpy()] = 0
    labels[old_mask.to_numpy()] = 1

    return labels


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output-dir", default="data/processed")
    parser.add_argument("--n-top-genes", type=int, default=2000)
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading {args.input}")
    adata = ad.read_h5ad(args.input)

    print("Initial shape:", adata.shape)
    print("obs columns:", list(adata.obs.columns))

    age_col = find_column(
        adata.obs,
        ["age", "age_months", "mouse.age", "donor_age", "development_stage", "age_in_months"],
    )

    print(f"Using age column: {age_col}")
    print(adata.obs[age_col].value_counts(dropna=False))

    sc.pp.filter_cells(adata, min_genes=200)
    sc.pp.filter_genes(adata, min_cells=5)
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, n_top_genes=args.n_top_genes, flavor="seurat")

    adata = adata[:, adata.var["highly_variable"]].copy()

    y_all = make_binary_age_labels(adata.obs[age_col])
    keep = y_all >= 0

    adata = adata[keep].copy()
    y = y_all[keep]

    if len(np.unique(y)) < 2:
        raise ValueError("Could not create both young and old labels.")

    X = adata.X
    if not isinstance(X, np.ndarray):
        X = X.toarray()

    gene_ids = np.array(adata.var_names)

    if "feature_name" in adata.var.columns:
        gene_symbols = adata.var["feature_name"].astype(str).to_numpy()
    else:
        gene_symbols = gene_ids

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=args.test_size, random_state=args.seed, stratify=y
    )

    np.save(output_dir / "X_train.npy", X_train)
    np.save(output_dir / "X_test.npy", X_test)
    np.save(output_dir / "y_train.npy", y_train)
    np.save(output_dir / "y_test.npy", y_test)

    genes_df = pd.DataFrame(
        {
            "gene_id": gene_ids,
            "gene_symbol": gene_symbols,
        }
    )
    genes_df.to_csv(output_dir / "genes.csv", index=False)

    metadata = {
        "input": args.input,
        "n_cells": int(X.shape[0]),
        "n_genes": int(X.shape[1]),
        "age_column": age_col,
        "positive_label": "old",
        "negative_label": "young",
        "class_balance": pd.Series(y).value_counts().to_dict(),
    }

    pd.Series(metadata).to_json(output_dir / "metadata.json", indent=2)

    print("Saved processed arrays to", output_dir)
    print("Final X shape:", X.shape)
    print("Class balance:", pd.Series(y).value_counts().to_dict())


if __name__ == "__main__":
    main()