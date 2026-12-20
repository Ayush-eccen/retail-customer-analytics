# Retail Customer Behaviour Analysis

[Download Power BI report (.pbix)](https://github.com/Ayush-eccen/retail-customer-analytics/raw/refs/heads/main/Retail_Customer_Analytics.pbix) · [Preview](#dashboard) · [SQL queries](sql/business_analysis.sql)

**Tools:** Python (Pandas), SQLite, SQL, Power BI

## Overview

This project examines 3,900 retail customer records to understand purchasing habits, product performance, and customer loyalty. The aim is to identify which categories contribute most to purchase value and whether subscription status is associated with spending behaviour.

## Dashboard

![Retail customer analytics overview](docs/assets/dashboard-preview.png)

*Overview generated from the cleaned dataset. The downloadable Power BI report is a separate visual report.*

| Metric | Value |
| --- | ---: |
| Customers | 3,900 |
| Total purchase value | $233,081 |
| Average purchase | $59.76 |
| Subscriber rate | 27% |

Open the PBIX in Power BI Desktop. For the interactive web version, open `docs/index.html` locally or use [GitHub Pages](https://ayush-eccen.github.io/retail-customer-analytics/) once deployment is enabled.

## Findings

- Clothing accounts for $104,264, or 44.7% of the total purchase value.
- Average spending is similar for subscribers ($59.49) and non-subscribers ($59.87).
- Subscription rates are higher among loyal customers (27.9%) than new customers (18.1%).
- Discounts were applied to 43% of the purchases.

These are descriptive findings; the dataset does not contain transaction dates or profit margins, so it cannot establish revenue growth, profitability, or causal effects.

## Project structure

```text
data/           Raw customer dataset
scripts/        Data cleaning, reporting and validation
sql/            Business analysis queries
outputs/        Cleaned data, SQL results and SQLite database
docs/           Web dashboard and Power BI guide
Retail_Customer_Analytics.pbix
requirements.txt
LICENSE
```

## Run locally

```bash
pip install -r requirements.txt
python scripts/analyze.py
python scripts/test_analysis.py
python scripts/generate_dashboard_data.py
```

The Python pipeline fills 37 missing ratings, creates customer segments and exports seven SQL reports. Results are saved in `outputs/`. The [Power BI guide](docs/powerbi-guide.md) explains how to rebuild the report with the cleaned CSV. The saved PBIX contains the source report's embedded model; its refresh connection has not been verified.

## Source and license

Portfolio adaptation maintained by Ayush Choudhary. The dataset and Power BI report are based on [Amlan Mohanty's MIT-licensed project](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI). The reproducible analysis, SQL reports and web dashboard were extended with AI assistance. See [LICENSE](LICENSE).
