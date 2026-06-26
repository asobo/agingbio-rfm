import argparse

import anndata as ad


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    adata = ad.read_h5ad(args.input)

    print("AnnData shape:")
    print(adata.shape)

    print("\nobs columns:")
    for col in adata.obs.columns:
        print("-", col)

    print("\nvar columns:")
    for col in adata.var.columns:
        print("-", col)

    print("\nFirst 5 obs rows:")
    print(adata.obs.head())

    print("\nPossible age-like columns:")
    for col in adata.obs.columns:
        name = col.lower()
        if "age" in name or "month" in name or "stage" in name:
            print(f"\n{col}")
            print(adata.obs[col].value_counts(dropna=False).head(20))


if __name__ == "__main__":
    main()