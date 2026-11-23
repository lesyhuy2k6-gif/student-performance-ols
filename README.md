# Beyond Grades: Exploring Factors Associated with Student Academic Performance

Data Visualisation final individual project (Research Through Data Visualisation), National Economics University.

## Research question
How are factors related to students’ study habits, family background, and social environment associated with their academic performance?

The analysis uses `Exam_Score` as the measure of academic performance.

## Data
Kaggle, "Student Performance Factors" (lainguyn123):
https://www.kaggle.com/datasets/lainguyn123/student-performance-factors
The notebook reads `data/StudentPerformanceFactors.csv`. If you need a copy, download the CSV from Kaggle and place it there. Verify the source documentation and licence before redistributing the dataset. The sampling process and official score range are unverified.

## Method
Multiple linear regression (OLS), fitted block-wise (hierarchical regression): controls -> + study habits -> + family background -> + social & school environment.
The notebook reports sequential and drop-one-block changes in R², raw and standardised coefficients with HC3 95% confidence intervals, diagnostic plots, VIF, Breusch–Pagan and Cook's distance. Sensitivity checks cover missing data and the candidate score range. Five-fold cross-validation is a supplementary fit check.

## How to reproduce
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook analysis.ipynb
```

Run these commands from the repository root and choose **Kernel → Restart Kernel and Run All Cells**. The notebook was tested on Windows with Python 3.14.5. Figures are written to `figures/` (PDF and PNG) and tables to `tables/` (CSV). The cross-validation seed is 42.

## Power BI

Open [Beyond Grades.pbip](powerbi/Beyond%20Grades.pbip) in Power BI Desktop. The three pages show attendance and exam scores, adjusted associations with a confidence-interval table, and the change in fit when each predictor block is omitted. Use **Home → Refresh** on first open if the local model cache is empty. The model embeds the defence tables, so the project folders can be moved together.

After rerunning the notebook, regenerate the Power BI project from the repository root with `.\.venv\Scripts\python.exe build_powerbi.py`, then reopen and refresh it in Power BI Desktop. The notebook also exports PNG and PDF versions of the defence figures under `figures/defence_*`.

For manual Power BI imports, use **Get Data → Text/CSV** and set coefficient and interval columns to decimal numbers. Use the English (United States) locale if needed.

| CSV in `tables/` | Use in Power BI |
| --- | --- |
| `analysis_sample.csv` | Display score distributions and unadjusted relationships. |
| `table3_block_contribution.csv` | Compare sequential and drop-one-block changes in R². |
| `table4_full_model_raw_coefficients.csv` | Show adjusted associations in original units using `coef`, `ci_low` and `ci_high`. |
| `table5_standardised_coefficients.csv` | Compare standardised coefficients and their intervals using `beta`, `lo` and `hi`. |
| `defence_attendance.csv`, `defence_contrasts.csv`, `defence_blocks.csv` | Data used in the three report pages. |

## Paper draft and diagnostic follow-up

`paper_draft.tex` contains the Methods and Results in IEEE conference format and uses PDF exports in `figures/`. The notebook records the 20 largest absolute residuals in `tables/largest_residuals.csv` and compares a refit omitting the largest 1% with the primary model in `tables/residual_summary.csv` and `tables/residual_sensitivity.csv`.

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
figures/         figures used in the paper
tables/          tables used in the paper
requirements.txt
README.md
```

## Generative AI use
ChatGPT assisted with reviewing and revising the notebook, adding residual diagnostics, preparing the Power BI project, and drafting Methods and Results. Review this disclosure before submission to reflect your actual use throughout the project.
