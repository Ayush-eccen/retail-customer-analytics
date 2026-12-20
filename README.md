# Retail Customer Analytics

**Portfolio project | Ayush Choudhary** · [GitHub](https://github.com/Ayush-eccen)

**Python · Pandas · SQL · SQLite · Power BI**

An end-to-end retail analytics portfolio project focused on customer purchasing patterns, loyalty, subscriptions, and category performance. The workflow transforms raw customer records into a structured dataset, a reproducible SQL analysis, and business intelligence insights.

| Customer observations | Recorded purchase value | Average purchase | SQL reports |
|---:|---:|---:|---:|
| 3,900 | $233,081 | $59.76 | 7 |

## Interactive dashboard

![Retail customer analytics static dashboard overview](docs/assets/dashboard-preview.png)

**[Open interactive dashboard](https://ayush-eccen.github.io/retail-customer-analytics/)** — available once GitHub Pages deploys the `main` branch's `/docs` folder.

Explore the records using category, season, age, gender and subscription filters. The totals, product rankings, loyalty analysis and observations update with your selection. The dashboard runs in the browser with no server or login and uses only analytical fields from the cleaned dataset.

To view the dashboard locally, open `docs/index.html` in your browser. To regenerate the browser data after rerunning the analysis, execute `python generate_dashboard_data.py`.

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
- `analyze.py`: reproducible Python pipeline.
- `sql/business_analysis.sql`: seven SQLite-compatible reports using aggregates, CASE, CTEs and window functions.
- `outputs/`: clean data, SQLite database, CSV reports and summary metrics.
- `powerbi/`: saved Power BI report, dashboard construction guide and suggested DAX measures.
- `docs/`: original interactive browser dashboard and static preview.
- `reference/`: upstream Power BI dashboard and SQL queries (unchanged reference assets; not original work by the portfolio owner).

## Power BI

- **[Download the saved Power BI report (.pbix)](https://github.com/Ayush-eccen/retail-customer-analytics/raw/refs/heads/main/powerbi/Retail_Customer_Analytics.pbix)** — open in Power BI Desktop.
- [Download the reference Power BI dashboard (.pbix)](https://github.com/Ayush-eccen/retail-customer-analytics/raw/refs/heads/main/reference/upstream_dashboard.pbix)
- [Download the cleaned data (.csv)](https://github.com/Ayush-eccen/retail-customer-analytics/raw/refs/heads/main/outputs/customer_clean.csv)
- [Dashboard guide and DAX measures](powerbi/dashboard_guide.md)

The saved report is an adaptation of the upstream Power BI report, opened and saved in Power BI Desktop by the portfolio maintainer. Its embedded data model matches the upstream model. The saved PBIX has passed archive integrity checks; source connection refresh has not been verified. To rebuild the dashboard on Windows, import `outputs/customer_clean.csv` and follow `powerbi/dashboard_guide.md`.

## Project credits and license
Maintained by Ayush Choudhary. This portfolio adaptation uses the dataset and reference assets from Amlan Mohanty's [MIT-licensed customer analysis tutorial](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI). The Python pipeline, seven SQL reports, interactive browser dashboard, static preview and companion dashboard guide are AI-assisted additions. The source dataset's external provenance is not independently verified. See [LICENSE](LICENSE) for copyright and license terms.
