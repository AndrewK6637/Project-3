"""Independent cash-flow arithmetic audit, not production DCF or a graded changed input."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'corporate/inputs.json').read_text())

def calculate(case, d=None):
    d=data if d is None else d
    o=d['opening']; a=d['operating']; c=d['capital']; s=d['cases'][case]
    market_equity=d['price']*c['basic_shares']
    debt_fraction=o['debt']/(market_equity+o['debt'])
    cost_equity=c['rf']+c['beta']*c['erp']
    cost_debt=c['rf']+c['spread']
    wacc=cost_equity*(1-debt_fraction)+cost_debt*(1-c['tax'])*debt_fraction+s['wacc_add']
    annual=d['h1']['revenue']+a['q3_revenue']*s['q3_factor']+a['q4_revenue']*s['q4_factor']
    ar=o['ar'];inventory=o['inventory'];ap=o['ap'];prepaid=o['prepaid'];accrued=o['accrued']
    ppe=o['ppe'];intangibles=o['intangible'];cashflows=[];last_ebit=None
    for year in range(5):
        if year:annual*=1+s['growth'][year-1]
        sales=annual-d['h1']['revenue'] if year==0 else annual
        cogs=sales*(1-s['margins'][year])
        rd_ratio=a.get('rd_ratio_path',[a['rd_ratio']]*5)[year]
        sga_ratio=a.get('sga_ratio_path',[a['sga_ratio']]*5)[year]
        ebit=sales-cogs-sales*rd_ratio-sales*sga_ratio
        depreciation=ppe*a['dep_rate']*(189/365 if year==0 else 1)
        amortization=min(intangibles,a['amort_schedule'][year])
        capital_spending=sales*a['capex_ratio']
        new_ar=annual*(a['ar_days']+s['ar_add'])/365
        new_inventory=annual*(1-s['margins'][year])*(a['inventory_days']+s['inventory_add'])/365
        new_ap=annual*(1-s['margins'][year])*a['ap_days']/365
        new_prepaid=annual*a['prepaid_ratio'];new_accrued=annual*a['accrued_ratio']
        old_nwc=ar+inventory+prepaid-ap-accrued
        new_nwc=new_ar+new_inventory+new_prepaid-new_ap-new_accrued
        fcff=ebit*(1-c['tax'])+depreciation+amortization-capital_spending-(new_nwc-old_nwc)
        cashflows.append(fcff)
        ar,inventory,ap,prepaid,accrued=new_ar,new_inventory,new_ap,new_prepaid,new_accrued
        ppe+=capital_spending-depreciation;intangibles-=amortization;last_ebit=ebit
    explicit=sum((flow*(152/189 if i==0 else 1))/(1+wacc)**(152/365+i)
                 for i,flow in enumerate(cashflows))
    g=a['terminal_growth'];terminal_nopat=last_ebit*(1+g)*(1-c['tax'])
    terminal_fcff=terminal_nopat*(1-g/a['terminal_roic'])
    terminal_pv=(terminal_fcff/(wacc-g))/(1+wacc)**(152/365+4)
    bridge=(o['cash']-c['cash_floor']+o['debt_securities']+
            (o['equity_securities']+d['nonoperating']['public_equity_in_other_assets'])*(1-c['public_haircut'])+
            o['private_investments']*(1-c['private_haircut'])-o['debt']-c['other_claims']-s['claim'])
    per_share=(explicit+terminal_pv+bridge)/(c['basic_shares']+c['existing_awards'])
    return {'case':case,'wacc':wacc,'explicit_pv_usd_m':explicit,'terminal_pv_usd_m':terminal_pv,
            'bridge_usd_m':bridge,'per_share_usd':per_share,'fcff_usd_m':cashflows}

if __name__=='__main__':
    print(json.dumps({name:calculate(name) for name in ('low','base','high')},indent=2))
