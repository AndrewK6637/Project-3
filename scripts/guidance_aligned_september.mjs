// Separate September 1 research sensitivity. Never overwrites Project 1 inputs or baseline.
import fs from 'node:fs';
import {clone,input,value} from '../corporate/model.mjs';
const d=clone(input);
const q3Revenue=108000,q4Revenue=120000;
const q3Gross=.74,q4Gross=.715; // Both from August 26 management outlook; Q4 midpoint.
const q3Opex=9200,q4Opex=10200; // Q3 guided; Q4 is analyst extrapolation, not guidance.
const h2Revenue=q3Revenue+q4Revenue;
const h2Gross=(q3Revenue*q3Gross+q4Revenue*q4Gross)/h2Revenue;
const h2Opex=(q3Opex+q4Opex)/h2Revenue;
const rdShare=d.h1.rd/(d.h1.rd+d.h1.sga);
const opexPath=[h2Opex,.09,.095,.10,.10]; // FY28-31 fade back to inherited 10%.
d.operating.rd_ratio_path=opexPath.map(x=>x*rdShare);
d.operating.sga_ratio_path=opexPath.map(x=>x*(1-rdShare));
d.cases.base.margins[0]=h2Gross;
d.capital.rf=.0527; // Sep 1 Treasury 20-year; pairs with Kroll's 5% ERP convention.
d.capital.beta=2.00; // Student-selected rounded company-specific pre-cutoff beta.
d.capital.basic_shares=24190; // Q2 weighted-average basic, proxy rather than spot count.
d.capital.existing_awards=95; // Q2 dilutive impact; 24,285m reported diluted total.
const original=value(input,'base');
const revised=value(d,'base');
const roicSensitivity=Object.fromEntries([.15,.20,.30,.40].map(roic=>{
  const copy=clone(d);copy.operating.terminal_roic=roic;
  return [String(roic),value(copy,'base').per_share];
}));
const result={as_of:'2026-09-01',kind:'separate guidance-aligned research sensitivity',units:'USD millions except USD/share',
  original:{per_share:original.per_share,wacc:original.wacc,shares:original.shares},
  revised:{per_share:revised.per_share,wacc:revised.wacc,shares:revised.shares,
    explicit_pv:revised.pv_explicit,terminal_pv:revised.pv_terminal,bridge:revised.bridge,
    terminal_share:revised.terminal_share,fcff:revised.flows.map(x=>x.fcff)},
  terminal_roic_sensitivity_usd_share:roicSensitivity,
  changes:{h2_gross_margin:{old:input.cases.base.margins[0],new:h2Gross,q3:q3Gross,q4:q4Gross},
    h2_opex_ratio:{old:input.operating.rd_ratio+input.operating.sga_ratio,new:h2Opex,q3_guided_usd_m:q3Opex,q4_analyst_usd_m:q4Opex},
    opex_ratio_path:opexPath,risk_free_20y:{old:input.capital.rf,new:d.capital.rf},
    beta:{old:input.capital.beta,new:d.capital.beta},shares:{old:original.shares,new:revised.shares}},
  held_constant:['FY27 Q3/Q4 revenue','FY28-31 revenue growth','FY28-31 gross margins','working capital','capex','tax','terminal growth','terminal ROIC','equity bridge haircuts/claims'],
  limitations:['Q4 operating expense is analyst estimate','later annual expense fade is analyst estimate','FY28-31 revenue growth remains analyst estimate','1% debt spread and bridge haircuts/claims remain inherited judgments']};
const output=new URL('../outputs/guidance-aligned-september.json',import.meta.url);
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({original:result.original,revised:result.revised,changes:result.changes},null,2));
