# Telco Activation Executive Dashboard

End-to-end analytics project on SIM-card activations for a telco distribution network in East Java
(6 regions, 9 distributors, 96 retailers, Mar 2019 – Feb 2021): data cleaning, exploratory analysis,
campaign-effectiveness modelling, a predictive early-warning layer, and an executive dashboard in Tableau.

![Dashboard](screenshots/dashboard.png)

> The data is simulated. The goal of the project is the method, not the business numbers.

## Business questions
1. How do valid activations grow quarter over quarter?
2. Which distributors and retailer segments drive (or drag) performance?
3. Which campaigns deliver the best cost per incremental activation?
4. How did each region absorb the Q2 2020 shock?

## Repository
| Path | What it is |
|---|---|
| `notebooks/telco_activation_analysis.ipynb` | Full analysis: cleaning, EDA, regression, budget simulation, prediction, export |
| `tableau/Telco_Activation_Executive_Dashboard.twbx` | Tableau workbook (15 sheets, 1 dashboard, extracts only, Tableau Public ready) |
| `dashboard/telco_activation_dashboard.html` | Single-file web version of the dashboard, opens in any browser |
| `src/build_dashboard.py`, `src/template.html` | Code that builds the HTML dashboard from the cleaned data |
| `screenshots/` | Dashboard preview |

## Dashboard at a glance
| KPI | Value |
|---|---|
| Valid activations | 89,412 |
| Active retailers | 96 |
| Rejection rate | 4.2% |
| SIM to activation | 87.6% |
| Campaign spend | Rp384.3 million |

Views: valid activations by quarter (QoQ %), achievement vs target (12K per quarter), SIM-to-valid funnel,
retailer type by tier, high-risk retailers by distributor, distributor productivity, campaign uplift with
95% confidence intervals, valid activations by region, and Q2 2020 drop vs Q3 recovery by region.
The Tableau version also has Region and Dist. ID filters.

## Key findings
1. **Growth follows shocks, not a straight line.** Valid activations fell 21% QoQ in 2020-Q2 and rebounded 46% in Q3;
   growth came mostly from existing outlets becoming more productive.
2. **Volume hides productivity.** Dist-MLG-01 leads with about 1,200 valid activations per retailer; Dist-BLT-01 and
   Dist-BTU-01 sit at roughly half or less.
3. **Campaigns (regression with retailer fixed effects):** Promo Kuota Kampus has the highest uplift (~28%).
   Bundling Paket Data is the most cost-efficient (~Rp44.5k per incremental activation). Referral Retailer returns the least
   (~Rp142k, and its confidence interval nearly touches zero).
4. **Budget reallocation:** moving the Referral Retailer budget (Rp29.4M) to Bundling is projected to add about 450 net
   incremental valid activations (range roughly 190 to 730), assuming constant returns.
5. **Concentration is moderate:** the top third of retailers deliver about half of valid activations. Counter HP and
   Minimarket dominate tier A; Kampus/Sekolah points mostly sit in the long tail.
6. **Regional resilience differed:** Malang Kabupaten had the deepest Q2 2020 drop (-28.5%) and the slowest recovery; Batu fell least.
7. **Prediction adds little over simple rules.** A 3-month average (WAPE ~19.3%) forecasts as well as a Random Forest (~19.4%).
   The Random Forest ranks at-risk retailers about 1.5x better than random, so use it to order field visits, not to decide alone.

**Limitations:** simulated data; campaigns were not randomised, so the regression shows association, not causation;
the prediction models were back-tested on only 6 months.

## Run it yourself
**Notebook** (built for Google Colab): upload `telco_activations.csv` and `retailer_master.csv`, point the paths in the second
code cell to them, and run all cells. Sections 7b and 9 export `telco_activations_clean.csv`, `retailer_risk_scores.csv` and
`campaign_effectiveness.csv`, which feed the dashboards.

**Rebuild the HTML dashboard:**
```bash
pip install pandas openpyxl
mkdir data   # put the three exported files here (not committed, see .gitignore)
python src/build_dashboard.py --data data --out dashboard/telco_activation_dashboard.html
```

**Tableau:** open the `.twbx` in Tableau Desktop or Tableau Public. All data sources are extracts bundled in the file.

## Tools
Python (pandas, NumPy, statsmodels, scikit-learn, matplotlib), Tableau, HTML/CSS/JavaScript.

Tableau Public: _[Telco Activation Executive Dashboard](https://public.tableau.com/app/profile/hadi.baskoro/viz/TelcoActivationExecutiveDashboard/TelcoActivationExecutiveDashboard)_
