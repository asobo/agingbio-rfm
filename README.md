# \# AgingBio-RFM

# 

# AgingBio-RFM is a biomedical machine learning prototype for modeling age-associated transcriptional changes in mouse heart single-cell data. The project starts with young-vs-old cell-state classification, then adds model interpretation, cell-type stratification, STRING knowledge-graph analysis, and gene-expression validation.

# 

# \## Project Objective

# 

# The goal is to build a foundation-model-inspired biological ML workflow that connects:

# 

# \* single-cell transcriptomic data

# \* supervised age-state prediction

# \* cell-type-specific aging signal analysis

# \* feature importance

# \* biological knowledge graphs

# \* expression-level validation of model-selected genes

# 

# This project is designed as a practical bridge toward multimodal biological AI systems that combine structured biological data, graph relationships, and interpretable model outputs.

# 

# \## Dataset

# 

# \* Source: Tabula Muris Senis mouse heart single-cell dataset

# \* Input matrix: 8,613 cells x 17,943 genes

# \* Age labels:

# 

# &#x20; \* Young: 1m, 3m

# &#x20; \* Old: 18m, 21m, 24m, 30m

# \* Initial feature set: top 2,000 highly variable genes

# 

# Raw data files are not committed to the repository.

# 

# \## Methods

# 

# \### 1. Preprocessing

# 

# The AnnData `.h5ad` file is processed using Scanpy. Cells and genes are filtered, counts are normalized, log-transformed, and highly variable genes are selected. Age labels are converted into a binary young-vs-old classification task.

# 

# \### 2. Baseline Classification

# 

# Two baseline models were trained on single-cell expression profiles:

# 

# \* logistic regression

# \* random forest classifier

# 

# The models predict whether each heart cell is transcriptionally young-like or old-like.

# 

# \### 3. Threshold Analysis

# 

# Because the dataset is imbalanced toward old cells, model probabilities were evaluated across thresholds from 0.10 to 0.90. Thresholds were selected by balanced accuracy to reduce majority-class bias.

# 

# \### 4. Cell-Type Stratified Evaluation

# 

# Separate random forest classifiers were trained within heart cell types to identify which populations carried the strongest age-associated transcriptional signal.

# 

# \### 5. Feature Importance

# 

# Model-selected genes were extracted using:

# 

# \* random forest feature importance

# \* logistic regression coefficient magnitude and direction

# 

# Gene IDs were mapped to gene symbols using AnnData feature metadata.

# 

# \### 6. STRING Knowledge Graph Analysis

# 

# The top old-associated classifier genes were queried against the STRING mouse functional association network. Graph edges, hubs, and high-confidence non-ribosomal associations were summarized.

# 

# \### 7. Gene Expression Validation

# 

# Selected genes from the classifier and STRING graph were checked by cell type and age group to distinguish coherent biological signals from sparse or suspicious signals.

# 

# \## Key Results

# 

# \### Baseline Age-State Classification

# 

# | Model               | AUROC | Accuracy |

# | ------------------- | ----: | -------: |

# | Logistic Regression | 0.888 |    0.866 |

# | Random Forest       | 0.901 |    0.867 |

# 

# The random forest achieved the strongest overall age-state discrimination with AUROC = 0.901.

# 

# \### Threshold-Tuned Performance

# 

# | Model               | Best Threshold | AUROC | Balanced Accuracy |

# | ------------------- | -------------: | ----: | ----------------: |

# | Random Forest       |           0.70 | 0.901 |             0.827 |

# | Logistic Regression |           0.90 | 0.888 |             0.800 |

# 

# Threshold tuning reduced the random forest's tendency to overcall the majority old class.

# 

# \### Cell-Type Stratified Aging Signal

# 

# | Cell Type                           | AUROC |

# | ----------------------------------- | ----: |

# | Endothelial cell of coronary artery | 0.956 |

# | Smooth muscle cell                  | 0.947 |

# | Fibroblast of cardiac tissue        | 0.942 |

# | Leukocyte                           | 0.892 |

# | Endocardial cell                    | 0.843 |

# | Cardiac muscle cell                 | 0.780 |

# 

# The strongest age-associated signal appeared in coronary artery endothelial cells, smooth muscle cells, and cardiac fibroblasts, suggesting prominent vascular and stromal aging signatures.

# 

# \### Top Old-Associated Features

# 

# Important old-associated genes included:

# 

# \* `S100a8`

# \* `S100a9`

# \* `Fabp4`

# \* `Cd74`

# \* `H2-Ab1`

# \* `Il1b`

# \* `Lcn2`

# \* `Ftl1`

# \* `Hp`

# \* `Tnfaip2`

# 

# These genes suggest inflammatory, immune, antigen-presentation, lipid-associated, iron-handling, and stress-response programs.

# 

# \### STRING Graph Summary

# 

# The STRING graph from top classifier genes contained:

# 

# \* 33 nodes

# \* 79 edges

# \* mean combined score: 0.662

# \* median combined score: 0.616

# \* maximum combined score: 0.999

# 

# Top graph hubs included:

# 

# \* `Il1b`

# \* `Cd74`

# \* `Lcn2`

# \* `Hp`

# \* `S100a9`

# \* `S100a8`

# \* `Rac2`

# \* `Fabp4`

# \* `H2-Ab1`

# 

# High-confidence non-ribosomal edges included:

# 

# | Gene A   | Gene B   | Combined Score | Interpretation                               |

# | -------- | -------- | -------------: | -------------------------------------------- |

# | `H2-Ab1` | `Cd74`   |          0.999 | antigen-presentation / immune activation     |

# | `S100a8` | `S100a9` |          0.999 | inflammatory myeloid/stress-response module  |

# | `Ccl11`  | `Il1b`   |          0.958 | inflammatory cytokine/chemokine relationship |

# | `Il1b`   | `Lcn2`   |          0.788 | inflammatory stress-response connection      |

# 

# \## Biological Interpretation

# 

# The model and graph analyses suggest that old heart cells in this dataset are distinguished by immune, inflammatory, antigen-presentation, vascular, and stress-response programs.

# 

# The strongest age-state separability appeared in vascular and stromal populations rather than cardiomyocytes. Feature importance and STRING analysis highlighted inflammatory genes such as `S100a8`, `S100a9`, `Il1b`, and `Lcn2`, and antigen-presentation genes such as `Cd74` and `H2-Ab1`.

# 

# Expression validation supported this interpretation. `S100a8` and `S100a9` showed strong old-associated expression in mast cells and broader expression in old leukocyte, endothelial, smooth muscle, and fibroblast populations. `Cd74` and `H2-Ab1` were strongest in leukocytes, supporting the immune-activation module.

# 

# Some genes, especially `Ins1` and `Ins2`, were treated cautiously because they showed sparse low-fraction expression in heart cell populations. These signals may reflect ambient RNA, doublets, or dataset-specific artifacts and require additional validation before biological interpretation.

# 

# \## Repository Structure

# 

# ```text

# agingbio-rfm/

# &#x20; data/

# &#x20;   raw/              # raw .h5ad files, not committed

# &#x20;   processed/        # processed arrays, not committed

# &#x20; src/

# &#x20;   data/             # data inspection, preprocessing, STRING graph construction

# &#x20;   eval/             # threshold, cell-type, feature, graph, and expression analyses

# &#x20;   models/           # planned PyTorch models

# &#x20;   training/         # baseline training scripts

# &#x20; reports/            # tracked markdown summaries and ignored CSV outputs

# &#x20; configs/            # planned training configs

# &#x20; notebooks/          # optional exploratory notebooks

# ```

# 

# \## How to Run

# 

# Create and activate the environment:

# 

# ```bash

# python3 -m venv .venv

# source .venv/bin/activate

# pip install -r requirements.txt

# ```

# 

# Inspect the AnnData file:

# 

# ```bash

# python src/data/inspect\_h5ad.py --input data/raw/heart\_smartseq2.h5ad

# ```

# 

# Preprocess the dataset:

# 

# ```bash

# python src/data/prepare\_tms.py \\

# &#x20; --input data/raw/heart\_smartseq2.h5ad \\

# &#x20; --output-dir data/processed \\

# &#x20; --n-top-genes 2000

# ```

# 

# Train baseline classifiers:

# 

# ```bash

# python src/training/train\_baseline.py

# ```

# 

# Run evaluation and interpretation scripts:

# 

# ```bash

# python src/eval/threshold\_analysis.py

# python src/eval/celltype\_analysis.py

# python src/eval/feature\_importance.py

# python src/data/build\_string\_graph.py

# python src/eval/string\_graph\_summary.py

# python src/eval/gene\_expression\_by\_celltype.py

# ```

# 

# \## Limitations

# 

# This is a prototype analysis, not a definitive biological aging study.

# 

# Current limitations include:

# 

# \* one dataset

# \* one tissue

# \* binary young-vs-old labels

# \* no independent replication dataset yet

# \* no doublet or ambient RNA correction

# \* no pathway enrichment yet

# \* no deep learning model yet

# \* no perturbation/intervention ranking yet

# \* STRING edges are functional associations, not proof of causal mechanisms

# 

# \## Next Steps

# 

# Planned extensions:

# 

# 1\. Add pathway enrichment for top old-associated genes.

# 2\. Add per-cell-type feature importance.

# 3\. Add an independent heart aging dataset for replication.

# 4\. Add LINCS perturbation signature reversal analysis.

# 5\. Add PyTorch expression encoder.

# 6\. Add graph neural network features from STRING.

# 7\. Add biomedical text embeddings for gene/pathway descriptions.

# 8\. Add DDP/Accelerate-ready training configuration.

# 9\. Package a final model card and technical report.

# 

# \## Project Framing

# 

# This project demonstrates an end-to-end biological ML workflow connecting single-cell transcriptomics, supervised prediction, biological interpretation, graph-based knowledge integration, and validation checks. It is intended as a foundation for larger multimodal biological AI systems involving expression data, structured biological relationships, perturbation signatures, and text-derived biological knowledge.

# 

