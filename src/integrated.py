"""Typed bridge from the inherited NVIDIA DCF to Cedar's scenario stress."""
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
import json, math, os, subprocess
from .data import ROOT
from .workflow import run, load_config

DCF_DATE='2026-09-01'
PRICE_SOURCE='PX'
FILINGS=('K26','Q27','GUIDE')

@dataclass(frozen=True)
class ValuationSignal:
    ticker:str
    scenario:str
    value_usd_share:float
    comparison_price_usd_share:float
    valuation_date:str
    price_date:str
    units:str
    source_ids:tuple[str,...]
    version:str
    valid:bool

def dcf(inputs, scenario):
    p=subprocess.run(['node',str(ROOT/'corporate/bridge.mjs'),str(inputs),scenario],
                     capture_output=True,text=True,timeout=15,check=True)
    return json.loads(p.stdout)

def evaluate(inputs=None, sleeve_weight=0.02, scenario='base', price_override=None, price_date_override=None,
             funding_asset_scenario_return=0.0):
    """Historical 9/1 DCF plus later 11/2 Cedar research; no forward-looking backtest claim."""
    inputs=Path(inputs or ROOT/'corporate/inputs.json')
    raw=json.loads(inputs.read_text(encoding='utf-8'))
    cfg=load_config()
    if raw['valuation_date']!=DCF_DATE or cfg['decision_date']<'2026-09-01':
        raise ValueError('Corporate/Cedar date boundary invalid')
    register={item['id']:item for item in json.loads((ROOT/'corporate/sources/register.json').read_text())}
    if any(register[id]['as_of']>DCF_DATE for id in FILINGS+(PRICE_SOURCE,'RF')) or register[PRICE_SOURCE]['period']!=DCF_DATE:
        raise ValueError('Corporate source release/date exceeds valuation cutoff')
    if (date.fromisoformat(cfg['decision_date'])-date.fromisoformat(DCF_DATE)).days>cfg['max_price_age_days']:
        raise ValueError('Corporate price exceeds Cedar analyst age limit')
    if scenario not in ('low','base','high'):raise ValueError('Unknown DCF scenario')
    price=float(raw['price'] if price_override is None else price_override)
    pdate=price_date_override or DCF_DATE
    if pdate!=DCF_DATE or not math.isfinite(price) or price<=0 or not 50<=price<=500:
        raise ValueError('NVDA comparison price date/scale invalid; stress and action blocked')
    if not 0<=sleeve_weight<=0.05 or not math.isfinite(sleeve_weight):
        raise ValueError('Illustrative sleeve must be 0 to 5%')
    if not math.isfinite(funding_asset_scenario_return) or not -1<=funding_asset_scenario_return<=1:
        raise ValueError('Invalid BIL scenario return')
    if price!=raw['price']:
        raise ValueError('Comparison price does not match frozen DCF market price')
    valuations={name:dcf(inputs,name) for name in ('low','base','high')}
    v=valuations[scenario]
    signal=ValuationSignal('NVDA',scenario,v['per_share'],price,DCF_DATE,pdate,'USD/share',FILINGS+(PRICE_SOURCE,),
                           'Project1 model.mjs @ 9156ffa, bridge v1',True)
    # Published mode uses only previously calculated aggregate research results.
    # A local analyst with rights to the underlying prices can recompute the full workflow.
    if os.getenv('FIN439_RECOMPUTE_CEDAR')=='1':
        cedar=run()
        if cedar['as_of']!='2026-11-02':raise ValueError('Cedar baseline date changed')
        candidate=cedar['portfolios'].get('Constrained')
        if candidate is None:raise ValueError('Cedar constrained candidate unavailable')
        no_overlay=candidate['weights']
        price_end=cedar['price_end']
        mean=candidate['expected_return'];vol=candidate['volatility']
        decision=cedar['decision'];warnings=cedar['warnings']
    else:
        snap=json.loads((ROOT/'data/processed/cedar_research_snapshot.json').read_text(encoding='utf-8'))
        if snap['cedar_as_of']!='2026-11-02':raise ValueError('Cedar snapshot date changed')
        no_overlay=[snap['cedar_candidate_weights'][fund] for fund in cfg['funds']]
        price_end=snap['cedar_price_end']
        mean=snap['cedar_annual_mean_estimate'];vol=snap['cedar_annual_volatility']
        decision=snap['cedar_decision'];warnings=snap['cedar_warnings']
    # The candidate is a modeled mix. Funding from BIL is an illustrative proposal.
    bil=no_overlay[0]
    if sleeve_weight>bil:raise ValueError('Insufficient BIL funding weight')
    downside=signal.value_usd_share/price-1
    overlay=[bil-sleeve_weight,*no_overlay[1:],sleeve_weight]
    # BIL scenario return is held at zero: scenario-only comparison, not an annual mean.
    contribution=sleeve_weight*downside
    funding_displaced=sleeve_weight*funding_asset_scenario_return
    difference=contribution-funding_displaced
    if abs(sum(overlay)-1)>1e-9:raise ValueError('Overlay weights do not sum to one')
    return {'signal':asdict(signal),'valuations':valuations,'corporate_price':price,
            'cedar_as_of':cfg['decision_date'],'cedar_price_end':price_end,
            'cedar_candidate_weights':dict(zip(cfg['funds'],no_overlay)),
            'overlay_weights':dict(zip(cfg['funds']+['NVDA'],overlay)),
            'sleeve_weight':sleeve_weight,'funding_asset':'BIL','funding_asset_scenario_return':funding_asset_scenario_return,
            'nvda_scenario_return':downside,'nvda_sleeve_contribution':contribution,
            'displaced_bil_contribution':funding_displaced,'overlay_minus_no_overlay':difference,
            'cedar_annual_mean_estimate':mean,
            'cedar_annual_volatility':vol,
            'cedar_decision':decision,'cedar_warnings':warnings,
            'mechanical_status':'Research stress only; no authorization',
            'authorization':'BLOCKED: Cedar fund universe excludes NVDA; issuer, holdings, reserve, signal, benchmark, risk and cost approvals unresolved',
            'date_limit':'9/1 NVDA valuation/price is historical relative to 11/2 Cedar research. Reprice and refresh both before any live action.'}
