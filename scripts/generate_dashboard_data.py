"""Export chart fields from cleaned customer data into a static browser dataset."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
fields = ('category','season','age_group','gender','subscription_status','loyalty_segment','discount_applied','item_purchased')
with (root / 'outputs/customer_clean.csv').open(encoding='utf-8', newline='') as f:
    records = [
        [row[field] for field in fields] + [int(row['purchase_amount']), float(row['review_rating'])]
        for row in csv.DictReader(f)
    ]
destination = root / 'docs/assets/data.js'
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text('const RECORDS='+json.dumps(records,separators=(',',':'))+';\n', encoding='utf-8')
print(f'Exported {len(records):,} anonymized chart rows.')
