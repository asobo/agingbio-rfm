\# STRING Knowledge Graph Analysis



\## Goal



Connect top old-associated classifier genes to known biological relationships using STRING protein association data.



\## Method



The top 50 genes from the logistic regression age-state classifier were queried against the STRING mouse protein association network using the STRING API. Edges were exported with combined association scores and supporting evidence channels including coexpression, experimental evidence, database evidence, and text mining.



\## Graph Summary



\- Input genes queried: 50

\- STRING edges returned: 79

\- Species: mouse, NCBI taxonomy ID 10090

\- Network type: functional associations

\- Minimum required STRING score: 400



\## High-Confidence Non-Ribosomal Edges



| Gene A | Gene B | Combined Score | Interpretation |

|---|---|---:|---|

| H2-Ab1 | Cd74 | 0.999 | Antigen-presentation / immune activation module |

| S100a8 | S100a9 | 0.999 | Inflammatory myeloid/stress-response module |

| Ins1 | Ins2 | 0.998 | Insulin gene pair; interpret cautiously in heart data |



\## Interpretation



The STRING graph connected several top old-associated model features into known functional modules. The `S100a8`--`S100a9` edge supports an inflammatory/stress-response signal, while the `H2-Ab1`--`Cd74` edge supports an antigen-presentation/immune activation signal.



These graph relationships are consistent with the feature importance analysis, where `S100a8`, `S100a9`, `Cd74`, and `H2-Ab1` were among the strongest old-associated features. Together, the model and knowledge-graph results suggest that inflammatory and immune-related expression programs contribute strongly to the young-vs-old heart cell classification signal.



Ribosomal genes formed many of the highest-confidence STRING edges. These may reflect real translational-state differences, but they may also capture technical or compositional variation. Future work should separately analyze ribosomal, immune, vascular, and cardiomyocyte-associated modules.

