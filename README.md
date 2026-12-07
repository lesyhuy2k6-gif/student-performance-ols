# Beyond Grades: Exploring Factors Associated with Student Academic Performance

Data Visualisation final individual project, National Economics University. The study uses multiple linear regression to describe how student factors are associated with final exam scores after adjustment.

[Research paper (PDF)](https://github.com/lesyhuy2k6-gif/student-performance-ols/blob/main/paper_draft.pdf) · [Defence slides (PDF)](https://github.com/lesyhuy2k6-gif/student-performance-ols/blob/main/slides/defence.pdf)

## Research question
How are factors related to students’ study habits, family background, and social environment associated with their academic performance?

The analysis uses `Exam_Score` as the measure of academic performance.

## Data
Kaggle, "Student Performance Factors" (lainguyn123):
https://www.kaggle.com/datasets/lainguyn123/student-performance-factors
The notebook reads `data/StudentPerformanceFactors.csv`. Kaggle metadata lists CC0 and defines `Exam_Score` as the final exam score. It documents study hours per week, attendance as a percentage, sleep hours per night, tutoring sessions per month, and physical activity hours per week. Sampling, collection or generation procedures, and the official score range remain unverified.

A fresh download of Kaggle version 9 matched the bundled CSV after normalizing CRLF line endings to LF. SHA-256 hashes the exact bytes, so the two line-ending forms have different hashes:

- LF: `355c3cc1c45c0f9fa1c0cf4d3d6ace13297df96dbbf1155e1b1d329bf1d38afb`
- CRLF (downloaded CSV): `e8df8c4148ef83fb295ca1c092f2c6ee15272c0a8e3018b769a788ab50e96e97`

To verify a copy independently of its line endings, replace CRLF with LF before computing SHA-256 and compare with the LF hash. See the [supporting Kaggle metadata](https://www.kaggle.com/api/v1/datasets/view/lainguyn123/student-performance-factors).

## Method
Multiple linear regression (OLS), fitted block-wise (hierarchical regression): controls -> + study habits -> + family background -> + social & school environment.
The notebook reports sequential and drop-one-block changes in R², raw and standardised coefficients with HC3 95% confidence intervals, diagnostic plots, VIF, Breusch–Pagan and Cook's distance. Sensitivity checks cover missing data and the candidate score range. Five-fold cross-validation is a supplementary fit check.

## Findings and limits

- On 6,607 records, the full model has in-sample R² of 0.727. Omitting study habits reduces R² by 58.2 percentage points, compared with 8.3 for family background and 3.2 for the social and school environment. [Block comparison](tables/slide_blocks.csv)
- A 10-percentage-point difference in attendance is associated with a 1.99-point difference in score after adjustment (95% HC3 CI 1.95–2.03). [Adjusted contrasts](tables/slide_contrasts.csv)
- A long positive residual tail and held-out R² between 0.589 and 0.897 limit confidence in generalisation. Residual trimming describes a selected subset, and ordinal scores impose equal adjacent steps. The design does not identify causal effects. [Residual summary](tables/residual_summary.csv) · [Validation folds](tables/table10_cross_validation.csv)

## How to reproduce
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook analysis.ipynb
```

Run these commands from the repository root and choose **Kernel → Restart Kernel and Run All Cells**. The notebook was tested on Windows with Python 3.14.5. Figures are written to `figures/` (PDF and PNG) and tables to `tables/` (CSV). The cross-validation seed is 42.

For a headless run, use `.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute analysis.ipynb --output analysis.executed.ipynb`. Requirements specify an official pure-Python FontTools wheel for Matplotlib's PDF export.

Build the paper and slides from the repository root after the notebook completes. Tectonic retrieves the required LaTeX packages on its first run.

```powershell
tectonic paper_draft.tex
tectonic --outdir slides slides/defence.tex
```

The eLearning package supplies the two compiled documents separately from the reproducible source ZIP. The ZIP contains both LaTeX sources and their figure assets.

## Figures and tables

The cell IDs below identify the code cells in `analysis.ipynb`. Publication PDFs and result CSVs are tracked. The notebook also regenerates local PNG previews.

| Notebook section and cell ID | Files |
| --- | --- |
| 1. Load and audit · `6cd62419` | `tables/analysis_sample.csv`, `tables/sample_flow.csv` |
| 4. Descriptives · `b640c04f` | `tables/table1_numeric_descriptives.csv`, `tables/table1_categorical_descriptives.csv` |
| 4. Exploratory plots · `0693c10e` | `figures/fig2_eda.{pdf,png}` |
| 5. Nested models · `1435a5dc` | `tables/table2_nested_models.csv` |
| 5. Variable dictionary · `variable-dictionary` | `tables/variable_dictionary.csv` |
| 5. Block contribution · `d1e33ba1` | `tables/table3_block_contribution.csv`, `figures/fig3_delta_r2.{pdf,png}` |
| 6. Coefficients · `005846b4` | `tables/table4_full_model_raw_coefficients.csv`, `tables/table5_standardised_coefficients.csv`, `figures/fig4_forest.{pdf,png}` |
| 7. Diagnostics · `ecae0196` | `tables/table6_vif.csv`, `tables/diagnostic_checks.csv`, `figures/fig5_diagnostics.{pdf,png}` |
| 7. Robust SE, sensitivity refits and cross-validation · `7ab0da12` | `tables/table7_robust_se.csv`, `tables/table8_sensitivity_complete_case.csv`, `tables/table9_sensitivity_score_range.csv`, `tables/sensitivity_fit_summary.csv`, `tables/table10_cross_validation.csv` |
| 10. Residual follow-up · `residual-followup` | `tables/largest_residuals.csv`, `tables/residual_sensitivity.csv`, `tables/residual_summary.csv` |
| 10. Slide charts · `slide-charts` | `tables/slide_attendance.csv`, `tables/slide_contrasts.csv`, `tables/slide_blocks.csv`, `figures/slide_1_attendance.{pdf,png}`, `figures/slide_2_adjusted_associations.{pdf,png}`, `figures/slide_3_block_comparison.{pdf,png}` |

The variable dictionary lists fitted predictor terms, including derived missingness indicators. It uses model names such as `Gender_Male` and `School_Public`. The outcome `Exam_Score` is documented separately.

## Paper and diagnostic follow-up

`paper_draft.tex` contains the IEEE conference paper and uses PDF exports in `figures/`. The notebook records the 20 largest absolute residuals in `tables/largest_residuals.csv` and compares a refit omitting the largest 1% with the primary model in `tables/residual_summary.csv` and `tables/residual_sensitivity.csv`.

## Key assumptions
- Exact duplicate rows and rows with missing exam scores are excluded. The analysis sample size is recorded in `tables/sample_flow.csv`.
- The score of 101 is retained in the main analysis. A sensitivity refit applies a candidate 0–100 range.
- Missing ordinal predictors are filled with the median code rounded to the nearest level, with a missingness indicator. A complete-case refit checks sensitivity to this choice.
- Ordinal variables are coded 0/1/2 (equal spacing assumed).
- Results are associations, not causal effects.

## Repository structure
```
data/            dataset (or download instructions)
analysis.ipynb   analysis notebook
figures/         publication figures and LaTeX assets
tables/          result tables and variable dictionary
paper_draft.tex  IEEE paper source
paper_draft.pdf  compiled paper
slides/          Beamer source and compiled slides
requirements.txt
README.md
```

The paper bibliography includes the dataset, [attendance meta-analysis](https://journals.sagepub.com/doi/full/10.3102/0034654310362998), [parental involvement meta-analysis](https://link.springer.com/article/10.1023/A:1009048817385), [peer-effects working paper](https://www.nber.org/papers/w9501), and [HC3 covariance reference](https://www.sciencedirect.com/science/article/pii/0304407685901587). The attendance citation uses the author spelling in the [publisher erratum](https://journals.sagepub.com/doi/10.3102/0034654311429546).

## Generative AI use
ChatGPT and Claude provided occasional support with code review, visual design, and editing.
