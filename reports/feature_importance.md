\# Feature Importance Analysis



\## Goal



Identify the genes that contributed most strongly to young-vs-old heart cell classification.



\## Method



Feature importance was extracted from two baseline classifiers:



\- Random forest feature importance

\- Logistic regression coefficient magnitude and direction



Genes were mapped from Ensembl mouse gene IDs to gene symbols using the `feature\_name` field from the AnnData variable metadata.



\## Top Random Forest Features



| Rank | Gene | Importance |

|---:|---|---:|

| 1 | Rpl39 | 0.0248 |

| 2 | S100a8 | 0.0200 |

| 3 | Gda | 0.0153 |

| 4 | Rps29 | 0.0151 |

| 5 | S100a9 | 0.0141 |

| 6 | Rps24 | 0.0118 |

| 7 | Ftl1 | 0.0104 |

| 8 | Rpl41 | 0.0103 |

| 9 | Rplp2 | 0.0084 |

| 10 | Fabp4 | 0.0077 |



\## Top Logistic Regression Features



| Rank | Gene | Coefficient | Direction |

|---:|---|---:|---|

| 1 | S100a8 | 3.197 | Old-associated |

| 2 | S100a9 | 2.550 | Old-associated |

| 3 | Rpl39 | 2.101 | Old-associated |

| 4 | Fabp4 | 1.711 | Old-associated |

| 5 | Rps24 | 1.582 | Old-associated |

| 6 | Ubd | 1.478 | Old-associated |

| 7 | Gda | 1.462 | Old-associated |

| 8 | Cd74 | 1.419 | Old-associated |

| 9 | H2-Ab1 | 1.410 | Old-associated |

| 10 | Ftl1 | 1.325 | Old-associated |



\## Interpretation



The most important age-associated features included inflammatory, immune/antigen-presentation, lipid-associated, iron-handling, and stress-response genes. Examples include `S100a8`, `S100a9`, `Cd74`, `H2-Ab1`, `Il1b`, `Fabp4`, `Ftl1`, `Fth1`, and `Lcn2`.



These results are consistent with the cell-type stratified analysis, where the strongest young-vs-old separability appeared in coronary artery endothelial cells, smooth muscle cells, and cardiac fibroblasts. Together, the results suggest that vascular, stromal, inflammatory, and stress-response programs contribute strongly to age-associated transcriptional differences in the heart dataset.



Some top features were ribosomal genes, such as `Rpl39`, `Rps29`, `Rps24`, and `Rpl41`. These may represent biological stress-response or translational-state differences, but they could also reflect technical or compositional effects. Future work should add differential-expression testing, pathway enrichment, and cell-type-specific feature importance analysis before making stronger biological claims.

