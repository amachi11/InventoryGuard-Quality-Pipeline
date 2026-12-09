import csv, json
from inventory import needs_reorder
with open('inventory.csv') as f:
    rows = list(csv.DictReader(f))
alerts = [r['sku'] for r in rows if needs_reorder(int(r['stock']), int(r['threshold']))]
report = {'total_products': len(rows), 'reorder_count': len(alerts), 'reorder_skus': alerts}
with open('inventory_report.json', 'w') as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2))
