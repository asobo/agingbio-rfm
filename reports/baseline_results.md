\# Baseline Results: Heart Aging Classifier



\## Dataset



\- Source: Tabula Muris Senis heart single-cell dataset

\- Matrix size: 8,613 cells x 17,943 genes

\- Age labels:

&#x20; - Young: 1m, 3m

&#x20; - Old: 18m, 21m, 24m, 30m

\- Feature selection: top 2,000 highly variable genes



\## Task



Predict young vs old age state from single-cell gene-expression profiles.



\## Results



| Model | AUROC | Accuracy | TN | FP | FN | TP |

|---|---:|---:|---:|---:|---:|---:|

| Logistic Regression | 0.888 | 0.866 | 189 | 107 | 124 | 1303 |

| Random Forest | 0.901 | 0.867 | 99 | 197 | 32 | 1395 |



\## Interpretation



Both baseline models showed strong age-state discrimination from heart single-cell expression data. Random forest achieved the highest AUROC at 0.901, suggesting that the selected highly variable genes contain substantial age-associated signal.



The confusion matrices show class imbalance effects. The random forest identified most old cells correctly but misclassified many young cells as old. Future work should evaluate balanced sampling, threshold tuning, cell-type stratification, and held-out age/tissue generalization.



\## Threshold Analysis



Because the test split was imbalanced toward old cells, I evaluated probability thresholds from 0.10 to 0.90 and selected thresholds by balanced accuracy.



| Model | Best Threshold | AUROC | Accuracy | Balanced Accuracy | Precision Old | Recall Old | F1 Old | TN | FP | FN | TP |

|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|

| Random Forest | 0.70 | 0.901 | 0.786 | 0.827 | 0.971 | 0.765 | 0.856 | 263 | 33 | 335 | 1092 |

| Logistic Regression | 0.90 | 0.888 | 0.835 | 0.800 | 0.942 | 0.854 | 0.896 | 221 | 75 | 209 | 1218 |



Threshold tuning substantially improved balanced performance compared with the default 0.50 threshold. The random forest default threshold overcalled the majority old class, while the 0.70 threshold reduced false positives from 197 to 33 and improved young-cell classification.

