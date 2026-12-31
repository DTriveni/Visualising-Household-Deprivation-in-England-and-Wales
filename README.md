# Visualising Household Deprivation in England and Wales

**How did household deprivation change between the 2011 and 2021 Censuses, and which places moved differently from what their starting point would suggest?**

This project matches two Censuses across 175 local authorities, finds the main patterns behind deprivation, predicts 2021 rates from 2011 conditions with a measure of uncertainty, and presents the results in interactive Tableau dashboards.

*Project for the Visual Analytics module, MSc Data Science and AI, University of Bristol, 2026.*

**Read the [full report (PDF)](Visualising%20Household%20Deprivation%20in%20England%20and%20Wales.pdf)** · [Case study](https://dtriveni.github.io/projects/household-deprivation/) · [Data dictionary](docs/data_dictionary.md)

![Dumbbell chart of deprivation in 2011 and 2021 for the six authorities with the largest falls, led by the City of London and Newham, and the six with the smallest falls, ending with Wokingham](docs/figures/deprivation_change.png)

## Key findings

- **Deprivation fell in every authority.** The average rate fell from 58.7% to 52.4%. Weighting each area by its number of households gives 57.7% to 51.7%.
- **Inner London changed most.** The City of London fell by 14.6 percentage points and Newham by 14.3, compared with 2.0 in Wokingham. Census data cannot show whether residents became better off or the population changed.
- **Deprivation has two main dimensions.** The first combines poor health, unemployment and low qualifications (52.1% of variance). The second mainly reflects homes without central heating (22.5%).
- **Earlier conditions predict later ones well.** A Bayesian regression on 2011 data predicts 2021 rates with R² = 0.928, tested on areas left out of the fit.
- **Nine authorities fall outside the model's 95% interval.** Brighton and Hove was 3.3 points more deprived than predicted. The other eight were less deprived, led by the City of London at 5.6 points.

![Scatter plot of actual against predicted 2021 deprivation for 175 authorities, with nine outliers labelled](docs/figures/actual_vs_predicted.png)

A household counts as deprived here if it is deprived in at least one of the four Census dimensions: employment, education, health and disability, or housing.

## Research questions

1. How is household deprivation spread across England and Wales, and how did it change from 2011 to 2021?
2. Do health, employment, education and housing disadvantages occur together or separately?
3. Can 2011 conditions predict 2021 deprivation, and which areas differ from the prediction?

## Dashboards

Open [`Household Deprivation.twbx`](Tableau%20Workbook/Household%20Deprivation.twbx) in Tableau Desktop, or in the free Tableau Reader, version 2025.3 or later. The data is packaged inside the workbook.

| Dashboard | What it shows |
| --- | --- |
| Overview | How the Census defines and measures deprivation |
| Demographics | Map, breakdown by dimension, and change from 2011 to 2021 |
| Dimensionality Reduction | PCA with loadings, and t-SNE neighbourhoods |
| Predictions | Actual against predicted rates, intervals and ranked residuals |

## Method

| Stage | What was done |
| --- | --- |
| **Match areas** | Merged Bournemouth and Poole, split Cumbria and Northamptonshire into their successor authorities, and aligned names |
| **Match categories** | Aligned health, heating, bedroom, qualification and economic activity groups, then converted counts to percentages |
| **Select features** | Removed long-term sickness (r = 0.96 with poor health) and degree-level qualifications (r = −0.86 with no qualifications), leaving five features |
| **Find structure** | PCA, keeping two components by the Kaiser rule, and t-SNE for local groupings |
| **Estimate rates** | Beta-Binomial empirical Bayes model with 95% credible intervals |
| **Predict 2021** | Bayesian linear regression with closed-form posteriors, compared with a mean baseline and a Random Forest |

### Model comparison

| Model | R² | MAE (points) | RMSE (points) | Tested with |
| --- | ---: | ---: | ---: | --- |
| Mean baseline | −0.013 | 3.934 | 4.913 | 5-fold cross-validation |
| **Bayesian linear regression** | **0.928** | **1.011** | **1.308** | Leave-one-out cross-validation |
| Random Forest | 0.881 | 1.221 | 1.681 | 5-fold cross-validation |

The regression's 95% intervals contain 94.9% of the actual values. The two validation schemes differ, so treat the gap between the regression and the Random Forest as indicative.

## Run it yourself

You need Python 3.10 or later. The Census data is included.

```bash
git clone https://github.com/DTriveni/Visualising-Household-Deprivation-in-England-and-Wales.git
cd Visualising-Household-Deprivation-in-England-and-Wales
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Open `Python Code/01_data_cleaning_models.ipynb` and run all cells. It takes under a minute and writes its results to `outputs/`.

To run everything from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace "Python Code/01_data_cleaning_models.ipynb"
python "Python Code/02_figures.py"
pytest
```

`pytest` checks that the published result files support the figures in this README. A re-run reproduces the published results, apart from very small differences in the Random Forest and a different t-SNE layout, which both depend on the library version.

## Repository guide

```text
├── Original Data/        Census tables for 2011 and 2021
├── Python Code/
│   ├── 00_data_understanding.ipynb      First look at the raw tables and how they differ
│   ├── 01_data_cleaning_models.ipynb    Full pipeline: cleaning, PCA, t-SNE, models, export
│   └── 02_figures.py                    Draws the figures above
├── Data Files/           Published results, used by the Tableau workbook
├── Tableau Workbook/     Interactive dashboards
├── docs/                 Data dictionary and figures
├── tests/                Checks on the published results
└── Visualising Household Deprivation in England and Wales.pdf    Report
```

## Limitations

- **Areas, not households.** Results describe local authorities and cannot be applied to individual households.
- **Unemployment and sickness are not fully comparable.** The 2011 economic activity table covers ages 16 to 74, while the 2021 table covers everyone aged 16 and over. The 2021 Census also took place during the COVID-19 pandemic.
- **Split counties share one 2011 rate.** Each successor to Cumbria and Northamptonshire inherits its county's 2011 percentages, so their measured change is approximate. This includes Westmorland and Furness, one of the nine outliers.
- **The split weights are approximate.** Cumbria was split 66.7 to 33.3 and Northamptonshire 40.2 to 59.8. The 2021 household shares are closer to 55 to 45 and 46 to 54. Using those shares instead leaves the PCA variance and regression performance unchanged at the precision reported here.
- **Income is not in the Census**, and having four or more bedrooms can indicate wealth rather than hardship.
- **The findings are associations, not causes.** t-SNE groupings are exploratory.

## Data and licence

Source: Office for National Statistics, 2011 and 2021 Censuses, downloaded from [Nomis](https://www.nomisweb.co.uk/) in April 2026. Census data is © Crown copyright and used under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). It contains area totals only, with no personal information.

The code and report were produced as university coursework and are shared for academic reference.

## Selected references

- Munzner, T. (2014). *Visualization Analysis and Design*. CRC Press.
- Cleveland, W. S. and McGill, R. (1984). Graphical perception. *Journal of the American Statistical Association*, 79(387), 531–554.
- Shneiderman, B. (1996). The eyes have it. *IEEE Symposium on Visual Languages*, 336–343.
- Townsend, P. (1987). Deprivation. *Journal of Social Policy*, 16(2), 125–146.
- Dorling, D. et al. (2007). *Poverty, Wealth and Place in Britain, 1968 to 2005*. Policy Press.
- van der Maaten, L. and Hinton, G. (2008). Visualizing data using t-SNE. *Journal of Machine Learning Research*, 9, 2579–2605.
- MHCLG (2019). *The English Indices of Deprivation 2019*.

## Author

Triveni Dhamdhere · [Portfolio](https://dtriveni.github.io) · [LinkedIn](https://www.linkedin.com/in/triveni-dhamdhere)
