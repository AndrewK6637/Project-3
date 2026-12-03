"""Cedar committee capstone UI. Run: streamlit run app.py"""
import json
from pathlib import Path
import streamlit as st
from src.integrated import evaluate
from src.ai_review import prompt,call_purdue,validate,disposition,EVIDENCE

st.set_page_config(page_title='Cedar × NVIDIA | Committee',layout='wide')
st.title('Cedar committee | NVIDIA scenario sleeve')
st.write('OpenAI Codex assisted development; Purdue GenAI Studio filing interpretation awaits a real student call.')
st.write('The finance analysis and final decisions are the student’s. This is educational work, not investment advice.')
st.caption('A dated NVIDIA DCF feeds a hypothetical sleeve funded from Cedar’s modeled BIL allocation. The sleeve is outside Cedar’s documented fund universe.')
with st.sidebar:
    st.header('Scenario controls')
    sleeve=st.number_input('Illustrative NVDA sleeve (%)',0.0,5.0,2.0,.5)/100
    bil_return=st.number_input('BIL one-time scenario return (%)',-100.0,100.0,0.0,.5)/100
    bad_price=st.text_input('Comparison price override (USD/share; blank = frozen)','')
    bad_date=st.text_input('Comparison price date (YYYY-MM-DD)','2026-09-01')
    st.caption('The 5% control maximum is an engineering bound, not Cedar issuer approval.')
    st.header('Filing-risk review')
    st.download_button('1. Export exact Purdue prompt',prompt(),'filing-risk-prompt.txt')
    if st.button('2. Call Purdue GenAI Studio'):
        try:st.session_state['raw_ai']=call_purdue()
        except Exception as exc:
            st.session_state['raw_ai']=''
            st.error(f'Purdue unavailable: {type(exc).__name__}; manual route available. No scenario activated.')
    mode=st.selectbox('Response provenance',['Pending / none','Purdue live','Purdue manual paste','Engineering fixture'])
    raw=st.text_area('3. Raw model JSON',st.session_state.get('raw_ai',''),height=140)
    provenance=st.text_input('4. Actual model ID and response date')
    choice=st.selectbox('5. Your disposition',['pending','accept','correct','reject'])
    correction=st.selectbox('Corrected channel',['no_mapping','export_demand','inventory_charge','human_review']) if choice=='correct' else None
    note=st.text_area('6. Why this mapping is or is not relevant; what changed',height=90)
    reviewer=st.text_input('7. Reviewer name / initials')

review=None;review_error=None
if raw:
    try:
        proposal=validate(raw)
        known_fixture=json.loads((Path(__file__).parent/'tests/engineering_ai_fixture.json').read_text())
        if proposal==known_fixture and mode!='Engineering fixture':
            raise ValueError('Known engineering fixture cannot be labeled live/manual evidence')
        if choice!='pending':
            if mode=='Pending / none':raise ValueError('Response provenance required')
            if mode!='Engineering fixture' and not provenance.strip():raise ValueError('Actual model ID/date required')
            review=disposition(raw,choice,reviewer,correction,note)
            review['provenance']=mode
            review['model_and_date']=provenance if mode!='Engineering fixture' else 'ENGINEERING FIXTURE — NOT LIVE PURDUE EVIDENCE'
    except Exception as exc:review_error=str(exc)
elif choice!='pending':review_error='No raw model response; no scenario activated'

# A low-case preview never becomes the selected evidence-informed stress without review.
active='low' if review and review['activated_scenario']=='low' else 'base'
try:
    override=float(bad_price) if bad_price.strip() else None
    r=evaluate(sleeve_weight=sleeve,scenario=active,price_override=override,
               price_date_override=bad_date,funding_asset_scenario_return=bil_return)
except Exception as exc:
    st.error(f'INTEGRATION BLOCKED: {exc}')
    st.stop()

st.header('Committee screen | authorization blocked')
st.error(r['authorization'])
st.warning(r['date_limit'])
st.write('**Student action:** [student decision and conditions pending]. **System use:** [student approve / revise / defer / reject judgment pending].')
st.info(f"Selected calculation: **{active.upper()}**. "+('Low case activated after recorded human review.' if active=='low' else 'Base case remains selected; low case is only an illustrative preview pending a relevant reviewed mapping.'))
a,b,c=st.columns(3)
a.metric('NVDA frozen close | 2026-09-01',f"${r['corporate_price']:.2f}/share")
b.metric(f'{active.title()} DCF | 2026-09-01',f"${r['signal']['value_usd_share']:.2f}/share")
c.metric('Overlay minus no overlay | one-time',f"{r['overlay_minus_no_overlay']:.2%}")
st.write('**DCF range:** '+', '.join(f"{name} ${r['valuations'][name]['per_share']:.2f}" for name in ('low','base','high'))+' per share. These are scenario values, not probabilities.')
st.write(f"**Selected NVDA stock scenario return:** {r['nvda_scenario_return']:.2%}. **Direct NVDA sleeve contribution:** {r['nvda_sleeve_contribution']:.2%} = {sleeve:.2%} × stock return. **Displaced BIL contribution:** {r['displaced_bil_contribution']:.2%} = {sleeve:.2%} × BIL scenario return {bil_return:.2%}. **Overlay change versus keeping BIL:** {r['overlay_minus_no_overlay']:.2%} = NVDA contribution − displaced BIL contribution. Returns of VT/other holdings are not specified, so total portfolio scenario return is not claimed.")
st.write('**Fund-only Cedar research weights:** '+', '.join(f'{k} {v:.2%}' for k,v in r['cedar_candidate_weights'].items()))
st.write('**Illustrative overlay weights:** '+', '.join(f'{k} {v:.2%}' for k,v in r['overlay_weights'].items()))
st.caption(f"Weights sum to {sum(r['overlay_weights'].values()):.2%}. Cedar research date {r['cedar_as_of']}; last fund-price month {r['cedar_price_end']}. Fund-only annual arithmetic mean estimate {r['cedar_annual_mean_estimate']:.2%}; annual volatility {r['cedar_annual_volatility']:.2%}. The one-time scenario above is separate from these annual statistics.")
with st.expander('What changed, why, and authority to act'):
    st.write('The low DCF assumes lower revenue and margins, slower receivable/inventory conversion, +2 percentage points WACC and $15bn added claims. A reviewed export-demand or inventory mapping selects that existing low case; correction to no mapping or rejection returns to base. BIL return changes the relative overlay result, not the NVDA contribution. None of these inputs changes Cedar’s fund universe or missing approvals. Reconsider eligibility with explicit issuer/universe authorization; reconsider funding after current aligned price/filings, holdings look-through, reserve/risk/cost evidence and committee approval.')
with st.expander('Typed interface and source dates'):
    st.json(r['signal'])
    st.write(f"NVIDIA Q2 FY2027 filing {EVIDENCE['url']} published {EVIDENCE['published']}; excerpt period {EVIDENCE['period']}. September 1 unadjusted close and Treasury yield are in corporate/sources/register.json. Cedar adjusted prices/CPI retain original vintages in data/raw.")
st.header('Filing-risk AI evidence')
st.write(f"Source {EVIDENCE['source_id']} published {EVIDENCE['published']}: {EVIDENCE['url']}")
st.text_area('Exact source excerpt',EVIDENCE['text'],height=125,disabled=True)
if review_error:st.error(f'AI REVIEW BLOCKED: {review_error}')
elif raw:
    st.success(f"Guard passed: proposed {proposal['channel']}. Exact quotation and metadata match; semantic relevance is a human judgment.")
    if review:
        st.json(review)
        if mode!='Engineering fixture':st.download_button('Save actual review record',json.dumps(review,indent=2),'ai-review-record.json')
        else:st.warning('Engineering fixture only. This cannot serve as a live Purdue response or student challenge.')
else:st.info('No response or human disposition. Base scenario remains selected; Purdue/manual review pending.')
