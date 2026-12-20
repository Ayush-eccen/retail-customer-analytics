# Retail Customer Analytics | Python, SQL & Power BI

An AI-assisted portfolio adaptation of Amlan Mohanty's [Customer Trends Data Analysis project](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI). The upstream source is MIT-licensed; the original copyright and license are retained. The CSV, reference dashboard, and reference queries are from that repository. The dataset's external provenance is not separately verified.

## Business questions
Which categories drive sales value? Are subscribers spending more per purchase? How does subscription prevalence differ by customer loyalty? How do discounts, age groups, seasons and product performance relate to observed purchase behaviour?

## Reproduce the analysis
Install Python 3.10+ and run:
```bash
python -m pip install -r requirements.txt
python analyze.py
python test_analysis.py
```
This cleans the CSV, imputes missing review ratings using category medians, creates fixed age bands and loyalty segments, loads a local SQLite database, and exports seven SQL reports. No database server or credentials are required.

## Key results
- 3,900 unique customer observations, 18 original fields.
- $233,081 total recorded purchase value; $59.76 average per observation.
- 37 missing ratings filled with category medians.
- Clothing contributed $104,264 (44.73% of total purchase value).
- 27% of observations are subscribers; 43% show an applied discount.
- Subscribers average $59.49 per purchase versus $59.87 for non-subscribers.
- Subscription prevalence is 27.89% among loyal customers (11+ previous purchases), versus 18.07% among new customers (0–1 previous purchases).

## Practical interpretation
Prioritize evaluating clothing assortment and inventory given its revenue share. Investigate why subscription uptake is comparatively low among newer customers; test a targeted onboarding offer. Compare discount groups within categories, but do not infer that discounts caused any differences. The records have no dated transactions or cost/margin data, so the analysis cannot establish year-over-year performance, causal promotion effects, profit, churn, or true customer lifetime value.

## Project contents
- `data/`: source CSV.
- `analyze.py`: new reproducible Python pipeline.
- `sql/business_analysis.sql`: seven new SQLite-compatible reports using aggregates, CASE, CTEs and window functions.
- `outputs/`: clean data, SQLite database, CSV reports and summary metrics.
- `powerbi/`: dashboard construction guide and suggested DAX measures.
- `reference/`: upstream Power BI dashboard and SQL queries (unchanged reference assets; not original work by the portfolio owner).

## Power BI
On Windows, open Power BI Desktop, import `outputs/customer_clean.csv`, and follow `powerbi/dashboard_guide.md` to rebuild the dashboard. The reference PBIX may need its original data connection replaced; it has not been opened or refreshed in this environment.

## Attribution and portfolio use
Based on Amlan Mohanty's open-source tutorial, copyright 2025 Amlan Mohanty. Retain LICENSE. New pipeline, SQL reports and guidance were prepared with AI assistance; review, run, and explain these yourself before presenting them as skills demonstrated in a résumé. Do not claim authorship of the upstream dashboard.
