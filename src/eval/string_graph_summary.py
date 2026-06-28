"""Summarize STRING graph structure for top aging classifier genes."""

from pathlib import Path

import pandas as pd


RIBOSOMAL_PREFIXES = ("Rpl", "Rps")


def is_ribosomal(gene: str) -> bool:
    """Checks whether a gene symbol has a ribosomal prefix.

    Args:
        gene: Gene symbol.

    Returns:
        True if the gene begins with a ribosomal protein prefix.
    """
    return gene.startswith(RIBOSOMAL_PREFIXES)


def main() -> None:
    """Computes node, edge, hub, and filtered-edge summaries."""
    report_dir = Path("reports")
    edge_path = report_dir / "string_top_genes_edges.csv"

    edges = pd.read_csv(edge_path)

    node_counts = pd.concat([edges["gene_a"], edges["gene_b"]]).value_counts()
    nodes = sorted(set(edges["gene_a"]).union(set(edges["gene_b"])))

    graph_summary = {
        "n_nodes": len(nodes),
        "n_edges": len(edges),
        "mean_combined_score": edges["combined_score"].mean(),
        "median_combined_score": edges["combined_score"].median(),
        "max_combined_score": edges["combined_score"].max(),
    }

    pd.Series(graph_summary).to_csv(report_dir / "string_graph_summary.csv")

    hubs = (
        node_counts.reset_index()
        .rename(columns={"index": "gene", 0: "degree"})
    )

    # Pandas version compatibility.
    hubs.columns = ["gene", "degree"]
    hubs.to_csv(report_dir / "string_graph_hubs.csv", index=False)

    non_ribosomal = edges[
        ~edges["gene_a"].apply(is_ribosomal)
        & ~edges["gene_b"].apply(is_ribosomal)
    ].sort_values("combined_score", ascending=False)

    non_ribosomal.to_csv(
        report_dir / "string_non_ribosomal_edges.csv",
        index=False,
    )

    print("Graph summary:")
    for key, value in graph_summary.items():
        print(f"{key}: {value}")

    print("\nTop hubs:")
    print(hubs.head(20).to_string(index=False))

    print("\nTop non-ribosomal edges:")
    print(non_ribosomal.head(20).to_string(index=False))

    print("\nSaved:")
    print("- reports/string_graph_summary.csv")
    print("- reports/string_graph_hubs.csv")
    print("- reports/string_non_ribosomal_edges.csv")


if __name__ == "__main__":
    main()