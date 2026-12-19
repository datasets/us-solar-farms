# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/us-solar-farms.csv')))
y=collections.defaultdict(float); s=collections.defaultdict(float)
for x in r: y[x['year_online']]+=float(x['capacity_ac_mw']); s[x['state']]+=float(x['capacity_ac_mw'])
print(len(r), round(sum(y.values())/1000,1), round(sum(v for k,v in y.items() if k>='2020')/1000,1), round(y['2024']/1000,1), max(y.items(), key=lambda t: t[1]))
print([(k, round(v/1000,1)) for k,v in sorted(s.items(), key=lambda t: -t[1])[:4]])
print([(x['name'], x['state'], x['capacity_ac_mw'], x['year_online']) for x in sorted(r, key=lambda x: -float(x['capacity_ac_mw']))[:3]])
PY
```

Expected: 6,611 facilities; 131.6 GW AC total; 92.8 GW online 2020 or later; 2024 29.6 GW (record year); TX 23.0, CA 22.9, FL 11.6, NC 6.7 GW. Largest: Gemini Solar NV 690 MW (2024), Double Back Diamond IL 592.8 (2024), Topaz CA 585.9 (2014). USPVDB v4.0, 14 April 2026.
