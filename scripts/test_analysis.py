from pathlib import Path
import csv, json, sqlite3
base = Path(__file__).resolve().parents[1] / 'outputs'
m = json.loads((base/'metrics.json').read_text())
with sqlite3.connect(base/'retail.sqlite') as conn:
    n, unique, value = conn.execute('select count(*), count(distinct customer_id), sum(purchase_amount) from customer').fetchone()
    assert n == unique == m['rows'] == 3900
    assert value == m['revenue_usd'] == 233081
    assert conn.execute('select count(*) from customer where review_rating is null').fetchone()[0] == 0
with (base/'category_performance.csv').open() as f:
    assert sum(int(r['revenue_usd']) for r in csv.DictReader(f)) == value
for report in ['loyalty_subscription','discount_comparison','seasonal_category','product_rank','age_segments','subscriptions']:
    assert (base/f'{report}.csv').stat().st_size > 0
print('All reconciliation checks passed.')
