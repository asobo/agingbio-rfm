"""Build a STRING protein-interaction graph from top aging classifier genes."""

from pathlib import Path
from time import sleep

import pandas as pd
import requests


STRING_API_URL = "https://string-db.org/api"
OUTPUT_FORMAT = "tsv-no-header"
METHOD = "network"


def load_top_genes(feature_path: Path, n_genes: int) -> list[str]:
    """Loads top-ranked genes from a feature-importance CSV.

    Args:
        feature_path: Path to feature-importance CSV.
        n_genes: Number of top genes to load.

    Returns:
        List of gene symbols.
    """
    df = pd.read_csv(feature_path)
    genes = df["gene"].dropna().astype(str).head(n_genes).tolist()
    return genes


def query_string_network(genes: list[str], species: int = 10090) -> pd.DataFrame:
    """Queries STRING for protein-protein associations.

    Args:
        genes: Gene symbols to query.
        species: NCBI taxonomy ID. Mouse is 10090.

    Returns:
        DataFrame of STRING network edges.
    """
    request_url = f"{STRING_API_URL}/{OUTPUT_FORMAT}/{METHOD}"

    params = {
        "identifiers": "%0d".join(genes),
        "species": species,
        "required_score": 400,
        "network_type": "functional",
        "caller_identity": "agingbio-rfm",
    }

    response = requests.post(request_url, data=params, timeout=60)
    response.raise_for_status()

    rows = []
    for line in response.text.strip().split("\n"):
        if not line:
            continue

        parts = line.split("\t")
        if len(parts) < 13:
            continue

        rows.append(
            {
                "string_id_a": parts[0],
                "string_id_b": parts[1],
                "gene_a": parts[2],
                "gene_b": parts[3],
                "ncbi_taxon_id": int(parts[4]),
                "combined_score": float(parts[5]),
                "neighborhood": float(parts[6]),
                "fusion": float(parts[7]),
                "phylogenetic_profile": float(parts[8]),
                "coexpression": float(parts[9]),
                "experimental": float(parts[10]),
                "database": float(parts[11]),
                "textmining": float(parts[12]),
            }
        )

    return pd.DataFrame(rows)


def main() -> None:
    feature_path = Path("reports/logistic_regression_feature_importance.csv")
    report_dir = Path("reports")
    output_path = report_dir / "string_top_genes_edges.csv"

    genes = load_top_genes(feature_path, n_genes=50)

    print(f"Querying STRING for {len(genes)} genes:")
    print(", ".join(genes))

    # Be polite to external API.
    sleep(1)

    edges = query_string_network(genes)
    edges.to_csv(output_path, index=False)

    print(f"\nSaved {output_path}")
    print(f"Edges: {len(edges)}")

    if len(edges) > 0:
        print("\nTop edges by combined score:")
        print(
            edges.sort_values("combined_score", ascending=False)
            .head(20)
            .to_string(index=False)
        )


if __name__ == "__main__":
    main()