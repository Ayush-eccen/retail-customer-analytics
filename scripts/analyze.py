"""Reproducible retail analysis; no server or credentials required."""
from pathlib import Path
import json
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / 'data/customer_shopping_behavior.csv')
original_rows = len(df)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
assert df.customer_id.is_unique, 'Expected one observation per customer'
assert df.purchase_amount.ge(0).all(), 'Negative purchase amount'
missing_ratings = int(df.review_rating.isna().sum())
df['review_rating'] = df.review_rating.fillna(df.groupby('category').review_rating.transform('median'))
assert df.notna().all().all(), 'Unexpected missing data'
df['age_group'] = pd.cut(df.age, [17, 24, 39, 54, 120], labels=['18–24','25–39','40–54','55+']).astype(str)
df['purchase_frequency_days'] = df.frequency_of_purchases.map({'Weekly':7,'Fortnightly':14,'Bi-Weekly':14,'Monthly':30,'Quarterly':90,'Every 3 Months':90,'Annually':365})
assert df.purchase_frequency_days.notna().all()
df['loyalty_segment'] = pd.cut(df.previous_purchases, [-1, 1, 10, float('inf')], labels=['New','Returning','Loyal']).astype(str)
df.to_csv(OUT/'customer_clean.csv', index=False)
with sqlite3.connect(OUT/'retail.sqlite') as conn:
    df.to_sql('customer', conn, if_exists='replace', index=False)
    sql = (ROOT/'sql/business_analysis.sql').read_text(encoding='utf-8')
    for section in sql.split('-- report: ')[1:]:
        name, query = section.split('\n',1)
        result = pd.read_sql_query(query, conn)
        result.to_csv(OUT/f'{name.strip()}.csv', index=False)
metrics = {'rows':original_rows,'source_fields':18,'unique_customers':int(df.customer_id.nunique()),'missing_ratings_imputed':missing_ratings,'revenue_usd':int(df.purchase_amount.sum()),'average_purchase_usd':round(float(df.purchase_amount.mean()),2),'subscriber_pct':round(float(df.subscription_status.eq('Yes').mean()*100),2),'discount_pct':round(float(df.discount_applied.eq('Yes').mean()*100),2)}
(OUT/'metrics.json').write_text(json.dumps(metrics, indent=2)+'\n')
print(json.dumps(metrics,indent=2))
