# AI-101 · Machine Learning Across Three Data Modalities

**Fiza Nadeem** · 70174636 · Section C

Department of Intelligent Systems · The University of Lahore

Fall 2026 · Dr. Muhammad Awais

The assignment covers numerical prediction, classification and regression with text, and sequence generation. My graded tasks are **A1, B3 and C3**. The other six are bonus tasks.

## Assignment index

| Task | Selection | Notebook | Report |
|---|---|---|---|
| [A1 · Breast Cancer Diagnosis](A1_Breast_Cancer_Diagnosis) | Graded | [Open](A1_Breast_Cancer_Diagnosis/A1_notebook.ipynb) | [Original PDF](A1_Breast_Cancer_Diagnosis/report/70174636_A1_original.pdf) |
| [A2 · Concrete Strength](A2_Concrete_Strength) | Bonus | [Open](A2_Concrete_Strength/A2_notebook.ipynb) | Pending |
| [A3 · Dry Bean Varieties](A3_Dry_Bean_Varieties) | Bonus | [Open](A3_Dry_Bean_Varieties/A3_notebook.ipynb) | Pending |
| [B1 · Fake Job Postings](B1_Fake_Job_Postings) | Bonus | [Open](B1_Fake_Job_Postings/B1_notebook.ipynb) | Pending |
| [B2 · Wine Review Scores](B2_Wine_Review_Scores) | Bonus | [Open](B2_Wine_Review_Scores/B2_notebook.ipynb) | Pending |
| [B3 · Clothing Review Ratings](B3_Clothing_Review_Ratings) | Graded | [Open](B3_Clothing_Review_Ratings/B3_notebook.ipynb) | [Original PDF](B3_Clothing_Review_Ratings/report/70174636_B3_original.pdf) |
| [C1 · English to Urdu Translation](C1_English_Urdu_Translation) | Bonus | [Open](C1_English_Urdu_Translation/C1_notebook.ipynb) | Pending |
| [C2 · News Summarisation](C2_News_Summarisation) | Bonus | [Open](C2_News_Summarisation/C2_notebook.ipynb) | Pending |
| [C3 · Image Captioning](C3_Image_Captioning) | Graded | [Open](C3_Image_Captioning/C3_notebook.ipynb) | [Original PDF](C3_Image_Captioning/report/70174636_C3_original.pdf) |

## Results

The three linked PDFs cover earlier notebook versions. Revised reports and full test comparisons are pending. [Experiment notes](RUNS.md) give the sample sizes, preliminary results for Pools A and B, and details of the remaining runs.

## How to run

Use Python 3.11 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m jupyter lab
```

Open a task folder and follow its `data/README.md`. Run the notebook from the first cell. For Pool C, use a GPU runtime in Google Colab. Each notebook writes plots to `figures/` and comparison tables to `report/source/`.

[Verification checklist](VERIFICATION.md) · [AI use disclosure](AI_DISCLOSURE.md) · [Dependencies](requirements.txt)
