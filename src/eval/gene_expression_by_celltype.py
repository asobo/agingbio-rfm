"""Summarize selected gene expression by age group and cell type."""

from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import scanpy as sc


TARGET_GENES = [
    "S100a8",
    "S100a9",
    "Cd74",
    "H2-Ab1",
    "Il1b",
    "Lcn2",
    "Fabp4",
    "Ins1",
    "Ins2",
]


def make_age_group(age_value: str) -> str:
    """Maps month-based age labels to young or old groups.

    Args:
        age_value: Age label from AnnData observations.

    Returns:
        Age group label.
    """
    age = str(age_value).lower()

    if age in {"1m", "3m"}:
        return "young"
    if age in {"18m", "21m", "24m", "30m"}:
        return "old"

    return "unknown"


def get_gene_expression(adata: ad.AnnData, gene_symbol: str) -> np.ndarray | None:
    """Gets expression values for a gene symbol.

    Args:
        adata: AnnData object with gene symbols in var["feature_name"].
        gene_symbol: Gene symbol to extract.

    Returns:
        Array of expression values, or None if gene is absent.
    """
    if "feature_name" not in adata.var.columns:
        raise ValueError("Expected adata.var['feature_name'] to contain gene symbols.")

    matches = adata.var["feature_name"].astype(str) == gene_symbol

    if matches.sum() == 0:
        return None

    gene_idx = np.where(matches.to_numpy())[0][0]
    values = adata.X[:, gene_idx]

    if not isinstance(values, np.ndarray):
        values = values.toarray().ravel()
    else:
        values = np.asarray(values).ravel()

    return values


def main() -> None:
    """Computes selected gene expression summaries by cell type and age group."""
    input_path = Path("data/raw/heart_smartseq2.h5ad")
    report_dir = Path("reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading {input_path}")
    adata = ad.read_h5ad(input_path)

    sc.pp.filter_cells(adata, min_genes=200)
    sc.pp.filter_genes(adata, min_cells=5)
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)

    adata.obs["age_group"] = adata.obs["age"].apply(make_age_group)
    adata = adata[adata.obs["age_group"].isin(["young", "old"])].copy()

    rows = []

    for gene in TARGET_GENES:
        values = get_gene_expression(adata, gene)

        if values is None:
            rows.append(
                {
                    "gene": gene,
                    "cell_type": "not_found",
                    "age_group": "not_found",
                    "n_cells": 0,
                    "mean_expression": np.nan,
                    "fraction_expressing": np.nan,
                }
            )
            continue

        temp = adata.obs[["cell_type", "age_group"]].copy()
        temp["expression"] = values
        temp["expressed"] = values > 0

        grouped = (
            temp.groupby(["cell_type", "age_group"], observed=True)
            .agg(
                n_cells=("expression", "size"),
                mean_expression=("expression", "mean"),
                fraction_expressing=("expressed", "mean"),
            )
            .reset_index()
        )

        grouped.insert(0, "gene", gene)
        rows.append(grouped)

    results = pd.concat(rows, ignore_index=True)
    results = results.sort_values(
        ["gene", "mean_expression", "fraction_expressing"],
        ascending=[True, False, False],
    )

    output_path = report_dir / "gene_expression_by_celltype.csv"
    results.to_csv(output_path, index=False)

    print(f"\nSaved {output_path}")

    for gene in TARGET_GENES:
        print(f"\nTop expression rows for {gene}:")
        gene_rows = results[results["gene"] == gene]
        print(gene_rows.head(10).to_string(index=False))


if __name__ == "__main__":
    main()