"""AI-free, single-input deterministic runner. Never use for the graded prediction before freezing it."""
import argparse, json, math, tempfile
from pathlib import Path
from src.integrated import evaluate
from src.data import ROOT
p=argparse.ArgumentParser()
p.add_argument('--input',help='Path to a JSON with exactly one approved changed input',default=None)
p.add_argument('--output',help='Output JSON path',default=None)
a=p.parse_args()
change=json.loads(Path(a.input).read_text()) if a.input else {}
allowed={'sleeve_weight','price_override','price_date_override','funding_asset_scenario_return'}
def calculate():
    if not isinstance(change,dict):raise ValueError('Input must be one JSON object')
    if not change and a.input is None:return evaluate()
    if set(change)=={'path','old','new'}:
        keys=change['path'].split('.')
        if len(keys)<2 or keys[0] not in ('operating','capital','cases') or any(not k.isidentifier() for k in keys):
            raise ValueError('Corporate input path outside editable scenario fields')
        data=json.loads((ROOT/'corporate/inputs.json').read_text())
        target=data
        for key in keys[:-1]:target=target[key]
        old=target[keys[-1]];new=change['new']
        if not isinstance(old,(int,float)) or isinstance(old,bool) or not isinstance(new,(int,float)) or isinstance(new,bool) or not math.isfinite(new):
            raise ValueError('One numeric corporate input required')
        if old!=change['old']:raise ValueError('Old value differs from frozen baseline')
        target[keys[-1]]=new
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'single_change.json';path.write_text(json.dumps(data))
            return evaluate(inputs=path)
    if len(change)!=1 or set(change)-allowed:raise ValueError('One recognized input only')
    return evaluate(**change)
try:result=calculate()
except Exception as exc:result={'status':'BLOCKED','reason':str(exc),'changed_input':change}
if a.input and result.get('status')!='BLOCKED':result['changed_input']=change
print(json.dumps(result,indent=2))
if a.output:Path(a.output).write_text(json.dumps(result,indent=2),encoding='utf-8')
