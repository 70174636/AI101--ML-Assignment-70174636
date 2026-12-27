# Verification record

The reference documents are Assignment_ML_Three_Data_Modalities.pdf, pages 5–20, and Report_Template_Two_Column.pdf. The baseline is 58fef26. The requested existing remote has a double hyphen in its name. Its URL and history were preserved.

## Original implementations

- **A1** correctly mapped malignant to 1 and used a stratified split. Plot ticks put malignant first although the default matrix orders labels 0, 1. Logistic regression was fit twice. Only two model families were compared. The revision labels matrices numerically, defines the positive class, adds an RBF SVM, uses five-fold searches and out-of-fold scores for the recall study, and evaluates a correlation-pruned variant. A validation threshold cannot guarantee 95% test recall.
- **B3** hardcoded a Colab path, imputed the target, used an 80/20 text-only comparison and claimed a forest in its completion message without fitting one. Its README described numerical data. The replacement drops missing labels and blank texts, excludes Recommended IND, merges title and review, uses a stratified 70/15/15 split, fits metadata and text features on training rows, and compares weighted and unweighted models. Naive Bayes remains a separate check.
- **C3** already split by image and counted training words. The notebook ended after training curves. There was no second encoder, test decoding, corpus BLEU or ranked caption comparison. The revised code caches image features, trains on shifted sequences, uses two backbones and compares widths 1, 3 and 5 against five references. Original PDF artifacts remain historical.
- No standalone training scripts existed in the original Git tree. The top-level instructions named nonexistent A/B/C paths. The old package list omitted data retrieval and sequence metrics. The revised requirements use PyTorch throughout Pool C.

## Implementation checklist

The following rows describe code coverage. Pools A and B have saved executions, figures and report drafts. The last column identifies points for personal review.

|ID|Implemented checks and comparisons|Evidence needed|
|---|---|---|
|A1|Class balance, correlation, scaled 80/20 split, five-fold searches, ROC, malignant F1, threshold precision cost, importances and feature removal|Check the test recall goal and compare false negatives|
|A2|Age, water ratio, correlation, linear and polynomial fits, forest, raw versus engineered five-fold RMSE, MAE, R², residuals|Inspect high-error mixes and importance|
|A3|Training ANOVA boxplots, PCA, stratification, validation weighting, seven-class metrics, 2/4/8/16 curve|Check confusion pairs and 98% retention|
|B1|Missingness, flags, text lengths, fraud rates, weighted models, validation thresholds, PR and ROC areas, false positives|Explain examples and compare to the all-real rule|
|B2|Deduplication, price and note EDA, log-price imputation, four baselines or estimators, band MAE, residuals, word weights|Explain extremes, leakage and added value of text|
|B3|Department and length EDA, ordinal MAE, class reports, three-class refit, misclassified examples|Review adjacent errors and business trade-offs|
|C1|50k filtered pairs, OOV, attention GRU, beam 4, Marian, sacreBLEU, chrF, length buckets, ten examples, two attention plots|Check OPUS overlap and Urdu error types|
|C2|20k/1k/1k, compression and novelty, Lead-1, GRU, two T5 epochs, ROUGE, lengths, five examples|Student fact review of 20 summaries and truncation analysis|
|C3|6,000/1,000/1,091, training vocabulary, CNN cache, merge LSTM, BLEU 1–4, diversity, six examples|Inspect counting, actions, colour and bias|

Pool B compares structured, text and combined inputs on a common test set. Pool C prints hardware and timing and saves loss curves and checkpoints. Hugging Face dataset metadata and both specified text model config endpoints returned HTTP 200. Flickr8k was downloaded successfully. Both frozen CNN backbones and their LSTM decoders were evaluated on 1,091 images.

- [x] A1 through B3 executed from fresh kernels with all 45 code cells saved.
- [x] Six PDF reports and their source files are linked from the task folders.

## Common requirements and release gates

- [x] Inspect original sources, branch from main and preserve history.
- [x] One notebook per task, student details, seven section headings, reproducible seeds, source instructions and local links.
- [x] Static compilation and partition checks via verify.py. Independent development checks are documented in README.md.
- [ ] Install and test the full Python 3.11 environment. Repeat all nine runs from clean kernels and preserve outputs.
- [ ] Inspect train-only transformations, validation selections, test metrics, plots, errors and limits from the real runs.
- [ ] Verify each task's author, licence and collection details, cite sources and check all table values against executed outputs.
- [ ] Prepare nine A4 IEEE double-column reports at 10 pt in report/70174636_ID_Report.pdf with source in report/source/. Two pages of content maximum. Only disclosure and references may extend to page three.
- [ ] Include task, name, roll, section, repository, introduction, problem, dataset, statistics, learning setting, split, parameter table, results, analysis, conclusion, disclosure and references. Include at least one EDA plot and a key result figure with labels and captions.
- [ ] Student personally verifies experiments and writes interpretations. Match the AI disclosures and prepare to explain every decision.
- [ ] Check at least five meaningful commits per task, submission eligibility, verified merge, final tag, public access and CR confirmation. No late acceptance is assumed.

The instructor does not permit AI analysis of results the student did not produce. The draft records measurements and review questions without certifying student authorship or completed reports.
