\# STRING Graph Summary



\## Goal



Summarize the graph structure of STRING functional associations among the top old-associated classifier genes.



\## Graph Summary



\- Nodes: 33

\- Edges: 79

\- Mean combined score: 0.662

\- Median combined score: 0.616

\- Maximum combined score: 0.999



\## Top Hubs



| Gene | Degree |

|---|---:|

| Il1b | 18 |

| Cd74 | 9 |

| Ins1 | 9 |

| Lcn2 | 9 |

| Hp | 9 |

| Ins2 | 9 |

| Retnlg | 8 |

| S100a9 | 7 |

| S100a8 | 6 |

| Rac2 | 6 |

| Fabp4 | 5 |

| Ubd | 5 |

| H2-Ab1 | 4 |



\## Top Non-Ribosomal Edges



| Gene A | Gene B | Combined Score | Interpretation |

|---|---|---:|---|

| H2-Ab1 | Cd74 | 0.999 | Antigen-presentation / immune activation |

| S100a8 | S100a9 | 0.999 | Inflammatory myeloid/stress-response module |

| Ins1 | Ins2 | 0.998 | Insulin gene pair; interpret cautiously in heart data |

| Ccl11 | Il1b | 0.958 | Inflammatory cytokine/chemokine relationship |

| Prkcz | Rac2 | 0.932 | Signaling / immune-cell-associated network edge |

| Il1b | Lcn2 | 0.788 | Inflammatory stress-response connection |

| Lrg1 | Hp | 0.748 | Inflammatory/acute-phase-associated signal |

| Rac2 | S100a8 | 0.744 | Immune/myeloid-associated module |

| Lcn2 | Hp | 0.731 | Acute-phase/stress-response connection |

| Lcn2 | Slpi | 0.704 | Inflammatory/stress-response connection |



\## Interpretation



The STRING graph connected top old-associated classifier genes into immune, inflammatory, antigen-presentation, and stress-response modules. `Il1b` emerged as the strongest hub, with 18 graph connections, suggesting that inflammatory signaling was central among the top model-selected aging features.



High-confidence edges such as `S100a8`--`S100a9`, `H2-Ab1`--`Cd74`, `Ccl11`--`Il1b`, and `Il1b`--`Lcn2` support the interpretation that the classifier is capturing an inflammatory and immune-associated aging signature in the heart dataset.



Several high-degree or high-confidence edges involved `Ins1` and `Ins2`. These are treated as hypothesis-generating rather than definitive heart-aging markers because insulin gene expression in heart single-cell data may reflect ambient RNA, doublets, or dataset-specific effects. Future validation should include cell-type localization, expression distribution checks, doublet/ambient RNA analysis, and replication in independent datasets.

