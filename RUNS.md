# Experiments and reproducibility

## Full runs

[Pool A and B execution](https://github.com/70174636/AI101--ML-Assignment-70174636/actions/runs/52089292985) used separate Python 3.11 kernels. The six comparison tables use full datasets after cleaning. Notebook outputs include fold and validation scores, model settings, errors and test results.

[OPUS-100 and Flickr8k](https://github.com/70174636/AI101--ML-Assignment-70174636/actions/runs/52089453605) completed in individual jobs. The overall run shows cancellation because the first XSum job reached its time limit. C1 evaluated 2,000 official test pairs. C3 compared six decoding configurations against all five references for 1,091 images.

[Successful XSum rerun](https://github.com/70174636/AI101--ML-Assignment-70174636/actions/runs/52130848821) used the prescribed 20,000/1,000/1,000 samples. The GRU read up to 400 words. To fit the CPU budget, T5 cached frozen encoder states for 128-subword inputs and trained 4,196,352 parameters in its last decoder block and final layer norm for two epochs. The [sample audit](C2_News_Summarisation/FACT_CHECK.md) distinguishes unsupported claims from unclear wording.

Sequence runs used a CPU build of PyTorch 2.7.1, torchvision 0.22.1 and transformers 4.55.4. Reruns on other hardware may differ slightly. The repository deliberately excludes weights, raw datasets and full source articles. Archives titled original.pdf refer to earlier submissions.

## Preliminary diagnostics



All scores below come from separate Python checks. They cannot establish the best model or substitute for the final test tables. The full runs supersede these diagnostic checks.

- A1 used the [scikit-learn Wisconsin CSV](https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.6.1/sklearn/datasets/data/breast_cancer.csv). Standardised logistic gradient descent on 455 training rows gave malignant F1 0.970295 ± 0.020614 in five folds. The remaining 114 rows were held out.
- A2 used the UCI XLS. Removing 25 duplicates left 1,005 examples. Raw linear regression on 804 training rows yielded five-fold RMSE 10.448288 ± 0.546057 MPa. The remaining 201 rows were held out.
- A3 used the complete UCI ARFF member after verifying its length and CRC. A standardised nearest-centroid check on 9,483 training and 2,030 development beans gave macro F1 0.914700. Run python check_samples.py A3 from the root. Its partition differs from the notebook and must stay separate from final comparisons.
- B1 used the complete CRC-checked archive with 17,880 postings and 866 frauds. After cleaning, 11,025 training and 2,362 validation records were used for equal-prior text Naive Bayes. There were 38 true positives, 68 false negatives, 18 false positives and 2,238 true negatives on validation. Fraud F1 was 0.469136.
- B2 used complete CSV rows from a partial Kaggle download. The first 15,000 wine rows yielded 11,889 training and 3,000 development examples. The training mean of 88.2907 gave MAE 2.4443 and RMSE 2.9809 points. This sample split may overlap later notebook partitions. Exclude these checks from tuning and reporting.
- B3 used the local 23,486-row clothing CSV. Cleaning retained 22,635 reviews. Text-only multinomial Naive Bayes used 15,847 training and 3,394 validation rows and obtained 0.397118 macro F1 and 0.644962 accuracy. Another 3,394 were held out.

## Run locally

Use Python 3.11 and activate an isolated environment. The local diagnostic checks used Python 3.13.9 with xlrd for A2. The recorded runs installed the requirements for each pool separately. A single combined environment has not been tested locally.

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

Run `python run_checks.py` to regenerate the six development.txt files after preparing all six datasets. For individual checks, run check_logistic.py inside A1 with breast_cancer.csv under data/, check_linear.py inside A2 with Concrete_Data.xls, and check_nb.py inside B3 with the original CSV. From the root, run `python check_samples.py B1 B2` with the prescribed CSVs. Run `python verify.py --submission` for completeness and `python check_results.py` for execution order, figures and numerical tables. Manual review remains essential.

See [audit and rubric](VERIFICATION.md) and [AI disclosure](AI_DISCLOSURE.md).
