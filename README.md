# Geographic Generalization of AMR Prediction in Klebsiella pneumoniae

Code and result tables for evaluating how curated antimicrobial resistance (AMR) gene models and k-mer models trained on non-Asian Klebsiella pneumoniae isolates generalize to Asian test cohorts for ciprofloxacin and meropenem resistance.

## Data Sources
- NCBI Pathogen Detection: Klebsiella pneumoniae isolate exports (isolates (3).csv for the primary Asian cohort; kp_ast_all_regions.csv for the global cohort filtered to Contigs <= 500 and N50 >= 10000, with shared SNP clusters removed from the non-Asian training set).
- https://www.ncbi.nlm.nih.gov/pathogens/
- HuiNet External Cohort: Assembly archive (assembly.tar.gz) and AST phenotype table (Additional file 2.xlsx, Sheet S2) from Li et al. (external third-party files are not redistributed in this repository; huinet_labels.csv and huinet_assembly_qc.csv contain the derived labels and assembly QC metrics).
- https://www.researchsquare.com/article/rs-10893567/v1

## Setup
```bash
pip install -r requirements.txt
python check_environment.py
```

## Execution Order
1. baseline_rules.ipynb - Evaluates known-determinant rules and majority-class baselines with exact Clopper-Pearson confidence intervals (X_curated_asia.csv, baseline_results_asia.csv, train_cohort_frozen.csv).
2. curated_amr_models.ipynb - Trains group-aware L1-regularized logistic regression and Random Forest models on curated AMR alleles and gene families (results_allele.csv, results_family.csv).
3. kmer_comparison.ipynb - Builds the assembly-filtered cohort (cohort.csv), generates FracMinHash sketches (k=21, scaled=100 and 1000), and runs paired cluster-bootstrap comparisons (results_curated_asm.csv, results_kmer_s100_asm.csv, results_kmer_s1000_asm.csv, results_h2_s100.csv, results_h2_s1000.csv).
4. meropenem_diagnostics.ipynb - Breaks down false-negative meropenem predictions by carbapenemase carriage and country.
5. lineage_and_auroc.ipynb - Computes rank-based AUROC, 80% matched training-size subsampling, and Mash-distance sketch lineages (results_auroc.csv, results_matched.csv, lineages.csv, results_lineage_overlap.csv, results_lineage_out.csv).
6. huinet_validation.ipynb - Evaluates the trained k-mer models on the external HuiNet cohort (results_huinet.csv, results_huinet_lineage.csv).
7. huinet_threshold_shift.ipynb - Compares external region trained against matched-size HuiNet-trained models on HuiNet (results_huinet_local_comparison.csv).
8. huinet_recalibration.ipynb - Evaluates threshold recalibration on 10%, 20%, and 40% subsets of HuiNet units across 100 splits (results_huinet_recalibration.csv, fig_operating.pdf).

## Notes on Tooling
AI coding assistants were used to help structure, refactor, and debug the analysis scripts. 
