\# Cell-Type Stratified Aging Analysis



\## Dataset



\- Source: Tabula Muris Senis heart single-cell dataset

\- Input: 8,613 cells x 17,943 genes

\- Feature selection: top 2,000 highly variable genes

\- Labels:

&#x20; - Young: 1m, 3m

&#x20; - Old: 18m, 21m, 24m, 30m



\## Task



Train separate random forest classifiers within each heart cell type to evaluate which cell populations show the strongest age-associated transcriptomic signal.



\## Results



| Cell Type | Cells | Young | Old | AUROC | Balanced Accuracy |

|---|---:|---:|---:|---:|---:|

| Endothelial cell of coronary artery | 3,293 | 495 | 2,798 | 0.956 | 0.596 |

| Smooth muscle cell | 436 | 127 | 309 | 0.947 | 0.673 |

| Fibroblast of cardiac tissue | 2,409 | 476 | 1,933 | 0.942 | 0.754 |

| Leukocyte | 950 | 139 | 811 | 0.892 | 0.533 |

| Endocardial cell | 678 | 108 | 570 | 0.843 | 0.545 |

| Cardiac muscle cell | 334 | 100 | 234 | 0.780 | 0.676 |



\## Interpretation



Cell-type stratified evaluation showed that age-associated transcriptomic signal was strongest in coronary artery endothelial cells, smooth muscle cells, and cardiac fibroblasts. These results suggest prominent vascular and stromal aging signatures in the heart dataset.



The gap between AUROC and balanced accuracy for some cell types indicates that the models ranked young versus old cells well, but the default 0.50 probability threshold was not always well calibrated. Future work should add per-cell-type threshold tuning, differential-expression analysis, and pathway/knowledge-graph interpretation.

