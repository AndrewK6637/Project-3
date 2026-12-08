"""Independent Python recalculation of the separate September guidance-aligned case."""
import copy
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tests.independent_finance import calculate,data

d=copy.deepcopy(data)
q3_revenue,q4_revenue=108000,120000
q3_gross,q4_gross=.74,.715
q3_opex,q4_opex=9200,10200
revenue=q3_revenue+q4_revenue
d['cases']['base']['margins'][0]=(q3_revenue*q3_gross+q4_revenue*q4_gross)/revenue
rd_weight=d['h1']['rd']/(d['h1']['rd']+d['h1']['sga'])
expense_path=[(q3_opex+q4_opex)/revenue,.09,.095,.10,.10]
d['operating']['rd_ratio_path']=[x*rd_weight for x in expense_path]
d['operating']['sga_ratio_path']=[x*(1-rd_weight) for x in expense_path]
d['capital'].update({'rf':.0527,'beta':2.0,'basic_shares':24190,'existing_awards':95})
independent=calculate('base',d)
stored=json.loads((ROOT/'outputs/guidance-aligned-september.json').read_text(encoding='utf-8'))['revised']
for source,target in [('per_share_usd','per_share'),('wacc','wacc'),('explicit_pv_usd_m','explicit_pv'),('terminal_pv_usd_m','terminal_pv'),('bridge_usd_m','bridge')]:
    assert abs(independent[source]-stored[target])<1e-7,(source,independent[source],stored[target])
print(json.dumps({'independent_usd_share':independent['per_share_usd'],'production_usd_share':stored['per_share'],'status':'MATCH'},indent=2))
