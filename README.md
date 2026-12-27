# AI-101 · Machine Learning Across Three Data Modalities

**Fiza Nadeem** · 70174636 · Section C

Department of Intelligent Systems · The University of Lahore

Fall 2026 · Dr. Muhammad Awais

The assignment covers numerical prediction, classification and regression with text, and sequence generation. My graded tasks are **A1, B3 and C3**. The other six are bonus tasks.

## Assignment index

| Task | Selection | Notebook | Report |
|---|---|---|---|
| [A1 · Breast Cancer Diagnosis](A1_Breast_Cancer_Diagnosis) | Graded | [Open](A1_Breast_Cancer_Diagnosis/A1_notebook.ipynb) | [PDF](A1_Breast_Cancer_Diagnosis/report/70174636_A1_Report.pdf) |
| [A2 · Concrete Strength](A2_Concrete_Strength) | Bonus | [Open](A2_Concrete_Strength/A2_notebook.ipynb) | [PDF](A2_Concrete_Strength/report/70174636_A2_Report.pdf) |
| [A3 · Dry Bean Varieties](A3_Dry_Bean_Varieties) | Bonus | [Open](A3_Dry_Bean_Varieties/A3_notebook.ipynb) | [PDF](A3_Dry_Bean_Varieties/report/70174636_A3_Report.pdf) |
| [B1 · Fake Job Postings](B1_Fake_Job_Postings) | Bonus | [Open](B1_Fake_Job_Postings/B1_notebook.ipynb) | [PDF](B1_Fake_Job_Postings/report/70174636_B1_Report.pdf) |
| [B2 · Wine Review Scores](B2_Wine_Review_Scores) | Bonus | [Open](B2_Wine_Review_Scores/B2_notebook.ipynb) | [PDF](B2_Wine_Review_Scores/report/70174636_B2_Report.pdf) |
| [B3 · Clothing Review Ratings](B3_Clothing_Review_Ratings) | Graded | [Open](B3_Clothing_Review_Ratings/B3_notebook.ipynb) | [PDF](B3_Clothing_Review_Ratings/report/70174636_B3_Report.pdf) |
| [C1 · English to Urdu Translation](C1_English_Urdu_Translation) | Bonus | [Open](C1_English_Urdu_Translation/C1_notebook.ipynb) | [PDF](C1_English_Urdu_Translation/report/70174636_C1_Report.pdf) |
| [C2 · News Summarisation](C2_News_Summarisation) | Bonus | [Open](C2_News_Summarisation/C2_notebook.ipynb) | [PDF](C2_News_Summarisation/report/70174636_C2_Report.pdf) |
| [C3 · Image Captioning](C3_Image_Captioning) | Graded | [Open](C3_Image_Captioning/C3_notebook.ipynb) | [PDF](C3_Image_Captioning/report/70174636_C3_Report.pdf) |

## Results

Experiments used Python 3.11 on GitHub Actions. Pools A and B show test scores for models selected on validation. Pool C shows the highest observed test result for the listed metric in each task. The task links below open the full comparison tables.

| Task | Model | Test metric | Score |
|---|---|---|---|
| [A1](A1_Breast_Cancer_Diagnosis/report/source/comparison.csv) | Logistic regression | Malignant F1 | 0.9250 |
| [A2](A2_Concrete_Strength/report/source/comparison.csv) | Random forest with engineered features | RMSE (MPa) | 4.3589 |
| [A3](A3_Dry_Bean_Varieties/report/source/comparison.csv) | SVM | Macro F1 | 0.9341 |
| [B1](B1_Fake_Job_Postings/report/source/comparison.csv) | Balanced linear SVM | Fraud F1 | 0.8350 |
| [B2](B2_Wine_Review_Scores/report/source/comparison.csv) | Ridge | MAE (points) | 1.1476 |
| [B3](B3_Clothing_Review_Ratings/report/source/comparison.csv) | Balanced logistic regression | Macro F1 | 0.4823 |
| [C1](C1_English_Urdu_Translation/report/source/comparison.csv) | MarianMT | sacreBLEU | 26.0194 |
| [C2](C2_News_Summarisation/report/source/comparison.csv) | T5-small | ROUGE-L F1 | 0.1577 |
| [C3](C3_Image_Captioning/report/source/comparison.csv) | ResNet-50 + LSTM, beam 3 | Corpus BLEU-4 | 0.2044 |

A1 met the 95% recall target on out-of-fold predictions. Test recall was 88.10%. Reports include an AI disclosure and require student review.

All nine notebooks include saved outputs. C2 uses a frozen T5 encoder and tunes the last decoder block and final layer norm on 20,000 articles. The [20-summary review](C2_News_Summarisation/FACT_CHECK.md) records the article IDs and evidence behind the preliminary factuality count.

## How to run

Use Python 3.11 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m jupyter lab
```

Open a task folder and follow its `data/README.md`. Run the notebook from the first cell. For Pool C, use a GPU runtime in Google Colab. Each notebook writes plots to `figures/` and comparison tables to `report/source/`.

[Experiment notes](RUNS.md) · [Verification checklist](VERIFICATION.md) · [AI use disclosure](AI_DISCLOSURE.md) · [Dependencies](requirements.txt)
