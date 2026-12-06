"""Bangun dashboard HTML (satu file, tanpa dependensi eksternal) dari data mentah.

Pemakaian:
    pip install pandas openpyxl
    python src/build_dashboard.py --data data --out dashboard/telco_activation_dashboard.html

Folder data harus berisi (.csv hasil ekspor notebook; versi .xlsx juga diterima):
    telco_activations_clean
    retailer_risk_scores
    campaign_effectiveness
(Folder data tidak ikut di-commit, lihat .gitignore.)
"""
import argparse, json
from pathlib import Path
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument('--data', default='data')
ap.add_argument('--out', default='dashboard/telco_activation_dashboard.html')
ap.add_argument('--template', default=str(Path(__file__).with_name('template.html')))
a = ap.parse_args()
d = Path(a.data)

def load(name):
    for ext, fn in (('.csv', pd.read_csv), ('.xlsx', pd.read_excel)):
        if (d / (name + ext)).exists():
            return fn(d / (name + ext))
    raise FileNotFoundError(f'{name}.csv / {name}.xlsx tidak ditemukan di {d}')

df = load('telco_activations_clean')
rk = load('retailer_risk_scores')
ce = load('campaign_effectiveness')

rows = df[['quarter', 'region', 'distributor_id', 'retailer_id', 'retailer_type',
           'retailer_tier', 'campaign_cost_idr', 'sim_card_sold', 'activations_clean',
           'rejected_activations', 'valid_clean']].values.tolist()
risk = rk[['distributor_id', 'flag']].values.tolist()
camp = ce[['campaign_type', 'reg_uplift_pct', 'reg_ci_low_pct', 'reg_ci_high_pct',
           'reg_cost_per_incremental_idr']].values.tolist()

data = json.dumps({'rows': rows, 'risk': risk, 'camp': camp}, separators=(',', ':'))
html = Path(a.template).read_text(encoding='utf-8').replace('/*DATA*/null', data)
out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'OK -> {out} ({len(html)/1024:.0f} KB, {len(rows)} baris)')
