# Data dictionary

## Source tables: `Original Data/`

Twelve Census tables, one per topic and year, at county and unitary authority level. In each file the figures are on the sheet named `Data`. The 2011 files have a longer title block than the 2021 files, so their column headers start one row lower.

| Topic | 2011 file | 2021 file |
| --- | --- | --- |
| Deprivation | `Households by deprivation dimensions_2011.xlsx` | `Households by deprivation dimensions_2021.xlsx` |
| Health | `General health_2011.xlsx` | `General health_2021.xlsx` |
| Economic activity | `Economic activity_2011.xlsx` | `Economic activity_2021.xlsx` |
| Qualifications | `Highest Qualification Total 2011_Nomis.xlsx` | `Highest level of qualification_2021.xlsx` |
| Central heating | `Central heating_2011.xlsx` | `Central heating_2021.xlsx` |
| Bedrooms | `Number of bedrooms_2011.xlsx` | `Number of bedrooms_2021.xlsx` |

`cleaned_uk_census_2011_all_columns.xlsx` and `cleaned_uk_census_2021_all_columns.xlsx` are earlier cleaned versions kept for reference. The final pipeline does not read them. The 2011 version has 171 areas because it predates the final boundary matching.

## Result files: `Data Files/`

| File | Rows | Contents |
| --- | --- | --- |
| `Main.xlsx` | 350 | Every indicator, component score and estimate, by area and year. The main Tableau source |
| `master_combined_pca.xlsx` | 350 | The same indicators under their original column names, with PCA and t-SNE scores |
| `Bayesian.xlsx` | 350 | Empirical Bayes estimate and 95% interval, by area and year |
| `bayesian_change.xlsx` | 175 | Estimated change from 2011 to 2021 |
| `ML Predictions.xlsx` | 175 | Actual and predicted 2021 rates, intervals and residuals |
| `bayesian_coefficients.xlsx` | 7 | Regression coefficients with 95% intervals |
| `Importance.xlsx` | 6 | Random Forest feature importance |
| `Loadings.xlsx` | 5 | PCA loadings for each feature |

## Indicators in `Main.xlsx`

| Column | Meaning | Share of |
| --- | --- | --- |
| `LA`, `year` | Local authority and Census year | |
| `Total Households` | Number of households | |
| `Not Deprived %` | Deprived in none of the four Census dimensions | Households |
| `Deprived 1 Dimension %` to `Deprived 4 Dimensions %` | Deprived in exactly that many dimensions | Households |
| `Deprivation Score` | 100 − `Not Deprived %`: deprived in at least one dimension | Households |
| `Poor Health %` | "Bad" or "very bad" general health | Residents |
| `Unemployed %` | Economically active and unemployed | Residents aged 16 and over (16 to 74 in 2011) |
| `Long-term Sick %` | Economically inactive through long-term sickness or disability | As above |
| `No Qualifications %` | No qualifications | Residents aged 16 and over |
| `Level 4+ Qualifications %` | Degree level or above | Residents aged 16 and over |
| `No Central Heating %` | No central heating | Households |
| `4+ Bedrooms %` | Four or more bedrooms | Households |

The four Census dimensions are employment, education, health and disability, and housing.

## Model columns in `Main.xlsx`

| Column | Meaning |
| --- | --- |
| `PC1` to `PC3` | Principal component scores |
| `tSNE1`, `tSNE2` | t-SNE coordinates. Only closeness between points is meaningful |
| `Naive Rate %` | Rate before shrinkage |
| `Posterior Mean %` | Empirical Bayes estimate of the rate |
| `CI Lower 95%`, `CI Upper 95%`, `CI Width` | 95% credible interval, in percent and percentage points |
| `Shrinkage (pp)` | Posterior mean minus naive rate |
| `National Rate %` | Household-weighted rate across all 175 areas |
| `Kappa` | Strength of the prior. Higher means more pull toward the national rate |
| `Log Households` | Base-10 logarithm of `Total Households` |
| `Change (pp)` | Posterior mean in 2021 minus 2011 |
| `Direction` | "Meaningfully improved" for a fall of 8 points or more, "Marginally improved" for a smaller fall |
