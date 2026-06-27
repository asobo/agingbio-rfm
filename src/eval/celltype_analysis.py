from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import scanpy as sc
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, balanced_accuracy_score
from sklearn.model_selection import train_test_split


def make_binary_age_labels(age_values):
    age_raw = age_values.astype(str).str.lower()

    old_mask = age_raw.str.contains("old|aged|18|21|24|30", regex=True)
    young_mask = age_raw.str.contains("young|1|3|6", regex=True)

    labels = np.full(len(age_raw), -1, dtype=int)
    labels[young_mask.to_numpy()] = 0
    labels[old_mask.to_numpy()] = 1

    return labels


def main():
    input_path = Path("data/raw/heart_smartseq2.h5ad")
    report_dir = Path("reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading {input_path}")
    adata = ad.read_h5ad(input_path)

    sc.pp.filter_cells(adata, min_genes=200)
    sc.pp.filter_genes(adata, min_cells=5)
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat")
    adata = adata[:, adata.var["highly_variable"]].copy()

    y_all = make_binary_age_labels(adata.obs["age"])
    keep = y_all >= 0
    adata = adata[keep].copy()
    y_all = y_all[keep]

    celltype_col = "cell_type"
    rows = []

    for cell_type in sorted(adata.obs[celltype_col].dropna().unique()):
        mask = adata.obs[celltype_col] == cell_type
        n_cells = int(mask.sum())

        if n_cells < 100:
            continue

        y = y_all[mask.to_numpy()]

        if len(np.unique(y)) < 2:
            continue

        class_counts = pd.Series(y).value_counts().to_dict()
        if min(class_counts.values()) < 20:
            continue

        X = adata[mask].X
        if not isinstance(X, np.ndarray):
            X = X.toarray()

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y,
        )

        model = RandomForestClassifier(
            n_estimators=300,
            random_state=42,
            n_jobs=-1,
            class_weight="balanced",
        )

        model.fit(X_train, y_train)

        y_score = model.predict_proba(X_test)[:, 1]
        y_pred = model.predict(X_test)

        auroc = roc_auc_score(y_test, y_score)
        bal_acc = balanced_accuracy_score(y_test, y_pred)

        rows.append(
            {
                "cell_type": cell_type,
                "n_cells": n_cells,
                "n_young": int((y == 0).sum()),
                "n_old": int((y == 1).sum()),
                "auroc": auroc,
                "balanced_accuracy_default_threshold": bal_acc,
            }
        )

        print(cell_type, n_cells, auroc, bal_acc)

    results = pd.DataFrame(rows)
    results = results.sort_values("auroc", ascending=False)
    results.to_csv(report_dir / "celltype_age_results.csv", index=False)

    print("\nSaved reports/celltype_age_results.csv")
    print(results)


if __name__ == "__main__":
    main()