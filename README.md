# AI-101 · Machine learning across three data modalities

**Fiza Nadeem · 70174636 · Section C**

Department of Intelligent Systems · The University of Lahore · Fall 2026

Introduction to Artificial Intelligence · Dr. Muhammad Awais

**Working revision.** All nine workflows have code. Full notebook execution, model selection results and nine revised reports remain unverified. Original graded choices inferred from the existing folders are A1, B3 and C3. The remaining six are bonus candidates. The brief requires one graded task per pool. Up to five bonus marks require all nine complete with nine reports and at least 5/10 on each bonus task. The 30 November 2026 deadline and one-week late window have passed.

## Numerical A, mixed text B and sequence generation C

|Task and folder|Objective|Notebook models|Code|Independent check or status|
|---|---|---|---|---|
|[A1 Breast Cancer Diagnosis](A1_Breast_Cancer_Diagnosis)|Classify Wisconsin nuclei as malignant or benign from 30 measurements. Missed malignancies make recall important.|Logistic, RBF SVM, forest|[Notebook](A1_Breast_Cancer_Diagnosis/A1_Breast_Cancer_Diagnosis.ipynb)|Logistic CV F1 0.9703|
|[A2 Concrete Strength](A2_Concrete_Strength)|Estimate compressive strength in MPa from mix and age using RMSE.|Linear, polynomial Ridge, forest|[Notebook](A2_Concrete_Strength/A2_Concrete_Strength.ipynb)|Linear CV RMSE 10.4483 MPa|
|[A3 Dry Bean Varieties](A3_Dry_Bean_Varieties)|Identify seven varieties from seed geometry using macro F1.|Logistic, RBF SVM, forest|[Notebook](A3_Dry_Bean_Varieties/A3_Dry_Bean_Varieties.ipynb)|Centroid development macro F1 0.9147|
|[B1 Fake Job Postings](B1_Fake_Job_Postings)|Detect rare EMSCAD fraud from ad text and metadata using fraud F1.|Logistic, linear SVM, forest|[Notebook](B1_Fake_Job_Postings/B1_Fake_Job_Postings.ipynb)|NB validation F1 0.4691|
|[B2 Wine Review Scores](B2_Wine_Review_Scores)|Estimate Wine Enthusiast points from tasting notes, price and origin using MAE.|Mean, Ridge, SGD, LightGBM|[Notebook](B2_Wine_Review_Scores/B2_Wine_Review_Scores.ipynb)|Sample mean MAE 2.4443|
|[B3 Clothing Review Ratings](B3_Clothing_Review_Ratings)|Predict stars from review language and metadata using macro F1. Recommended IND comes with the rating and would leak information.|Logistic, linear SVM, forest|[Notebook](B3_Clothing_Review_Ratings/B3_Clothing_Review_Ratings.ipynb)|NB validation macro F1 0.3971|
|[C1 English Urdu Translation](C1_English_Urdu_Translation)|Translate English to Urdu on OPUS-100 using BLEU and chrF.|Attention GRU, MarianMT|[Notebook](C1_English_Urdu_Translation/C1_English_Urdu_Translation.ipynb)|GPU run pending|
|[C2 News Summarisation](C2_News_Summarisation)|Generate a sentence per BBC XSum article using ROUGE F1.|Lead-1, attention GRU, T5-small|[Notebook](C2_News_Summarisation/C2_News_Summarisation.ipynb)|GPU run and fact review pending|
|[C3 Image Captioning](C3_Image_Captioning)|Describe Flickr8k images using BLEU against five references.|ResNet50 and EfficientNet-B0 with LSTM|[Notebook](C3_Image_Captioning/C3_Image_Captioning.ipynb)|GPU run pending|

## What actually ran

All scores below come from separate Python checks. They cannot establish the best model or substitute for the final test tables. The full notebooks have no new saved runs.

- A1 used the [scikit-learn Wisconsin CSV](https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.6.1/sklearn/datasets/data/breast_cancer.csv). Standardised logistic gradient descent on 455 training rows gave malignant F1 0.970295 ± 0.020614 in five folds. The remaining 114 rows were held out.
- A2 used the UCI XLS. Removing 25 duplicates left 1,005 examples. Raw linear regression on 804 training rows yielded five-fold RMSE 10.448288 ± 0.546057 MPa. The remaining 201 rows were held out.
- A3 used the complete UCI ARFF member after verifying its length and CRC. A standardised nearest-centroid check on 9,483 training and 2,030 development beans gave macro F1 0.914700. Run python check_samples.py A3 from the root. Its partition differs from the notebook and must stay separate from final comparisons.
- B1 used the complete CRC-checked archive with 17,880 postings and 866 frauds. After cleaning, 11,025 training and 2,362 validation records were used for equal-prior text Naive Bayes. There were 38 true positives, 68 false negatives, 18 false positives and 2,238 true negatives on validation. Fraud F1 was 0.469136.
- B2 used complete CSV rows from a partial Kaggle download. The first 15,000 wine rows yielded 11,889 training and 3,000 development examples. The training mean of 88.2907 gave MAE 2.4443 and RMSE 2.9809 points. This sample split may overlap later notebook partitions. Exclude these checks from tuning and reporting.
- B3 used the local 23,486-row clothing CSV. Cleaning retained 22,635 reviews. Text-only multinomial Naive Bayes used 15,847 training and 3,394 validation rows and obtained 0.397118 macro F1 and 0.644962 accuracy. Another 3,394 were held out.

## Run locally

Use Python 3.11 and activate an isolated environment. The local diagnostic checks used Python 3.13.9 with xlrd for A2. The full dependency set still needs an installation test.

```sh
python -m pip install -r requirements.txt
python verify.py
python -m jupyter lab
```

For unattended execution use `python execute.py A1 A2 A3 B1 B2 B3 C1 C2 C3` after installation. Choose any subset by ID. Ensure the python3 Jupyter kernel uses the environment above. Each successful run replaces its notebook with executed output. Review locally before committing.

Each linked folder contains one notebook and data/README.md. Run from that folder. Data and weights stay local. Figures are written under figures/ and measured LaTeX table fragments under report/source/. Each notebook exports a task evidence ZIP. Keep separate working directories to avoid mixing outputs. The earlier PDFs in A1, B3 and C3 describe old versions and are unsuitable for the revised workflows.

## Google Colab

Upload one linked notebook to a fresh runtime. Choose a GPU for Pool C. Run all cells in order. Public data downloads start automatically. For Kaggle authentication use private credentials or extract the specified files under data/. Keep checkpoints on persistent storage between sessions. Save the executed notebook with outputs and download the evidence ZIP. Review the 20 C2 article pairs in manual_review.csv by hand. Repeat in a fresh runtime for each task.

## Reproduce the checks

Run `python run_checks.py` to regenerate the six development.txt files after preparing all six datasets. For individual checks, run check_logistic.py inside A1 with breast_cancer.csv under data/, check_linear.py inside A2 with Concrete_Data.xls, and check_nb.py inside B3 with the original CSV. From the root, run `python check_samples.py B1 B2` with the prescribed CSVs. Run `python verify.py --submission` to detect missing artifacts. Manual review remains essential.

See [audit and rubric](VERIFICATION.md) and [AI disclosure](AI_DISCLOSURE.md).
