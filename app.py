"""Cedar committee capstone UI. Run: streamlit run app.py"""
import json
import html
from pathlib import Path
import streamlit as st
import pandas as pd
import altair as alt
from src.integrated import evaluate
from src.ai_review import prompt,call_purdue,validate,disposition,EVIDENCE

REVIEW_DEFAULT=json.loads((Path(__file__).parent/'evidence/purdue-review-corrected-model-2026-12-09.json').read_text(encoding='utf-8'))

st.set_page_config(page_title='Cedar | Investment research',page_icon='◆',layout='wide')
st.session_state.setdefault('raw_ai',json.dumps(REVIEW_DEFAULT['proposal'],indent=2))
st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html,body,[class*="css"],[data-testid="stApp"]{font-family:'DM Sans',sans-serif}
[data-testid="stApp"]{background:radial-gradient(circle at 75% -12%,#253127 0,transparent 35%),#101714;color:#e9efe8}
[data-testid="stSidebar"]{background:#17201b;border-right:1px solid #334138}
[data-testid="stHeader"]{background:rgba(16,23,20,.88)}
.block-container{max-width:1380px;padding-top:2rem;padding-bottom:4rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;letter-spacing:-.035em}
.hero{padding:1.55rem 1.8rem;border:1px solid #3b5040;border-radius:20px;background:linear-gradient(115deg,#1e3023,#15211a 65%,#203327);margin-bottom:1rem}
.hero h1{font-size:clamp(2rem,3.2vw,3.1rem);margin:.1rem 0 .35rem;color:#f4f6ee}
.hero p{margin:0;color:#c3d1c1}
.eyebrow,.sectionlabel{color:#a9c8a5;font-size:.76rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.sectionlabel{margin:1.2rem 0 .6rem}
.status{display:flex;flex-wrap:wrap;gap:.7rem;padding:.85rem 1.1rem;border:1px solid #776a43;border-radius:14px;background:#29291e;margin:.8rem 0 1.3rem}
.status strong{color:#efd49a;letter-spacing:.06em}.status span{color:#e1dfd0}
.case{border:1px solid #3c4b3f;border-radius:13px;padding:.85rem 1rem;background:#1c2820;min-height:105px}
.case.sel{border-color:#a8c677;background:#263723}.case .name{color:#a9b9a7;font-size:.77rem;text-transform:uppercase;letter-spacing:.1em}
.case .value{color:#f3f6e9;font-family:'Space Grotesk';font-size:1.6rem;font-weight:700}.case .sub{color:#adbaac;font-size:.78rem}
.decision{border:1px solid #3c4b3f;border-radius:13px;padding:1rem 1.1rem;background:#1c2820;min-height:135px}
.decision .name{color:#a9c8a5;font-size:.75rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.decision .action{color:#f3f6e9;font-family:'Space Grotesk';font-size:1.25rem;font-weight:700;margin:.35rem 0}
.decision .why{color:#b8c6b8;font-size:.86rem;line-height:1.45}
[data-testid="stMetric"]{background:#1c2820;border:1px solid #3b4c3e;border-radius:15px;padding:1rem 1.1rem}
[data-testid="stMetricLabel"]{color:#bdcbbb}[data-testid="stMetricValue"]{color:#f3f6e9;font-family:'Space Grotesk'}
[data-testid="stExpander"]{border-color:#3b4c3e;background:#18221b}
div.stButton button,div.stDownloadButton button{border-radius:10px;border-color:#78996a;color:#eaf3de}
[data-testid="stElementContainer"]:has([data-testid="stVegaLiteChart"]) [data-testid="stElementToolbar"]{display:none!important}
</style>''',unsafe_allow_html=True)
with st.sidebar:
    st.header('Scenario controls')
    sleeve=st.number_input('Illustrative NVDA sleeve (%)',0.0,5.0,2.0,.5)/100
    bil_return=st.number_input('BIL one-time scenario return (%)',-100.0,100.0,0.0,.5)/100
    bad_price=st.text_input('Price consistency check (USD/share; blank = frozen)','')
    bad_date=st.text_input('Frozen price date (YYYY-MM-DD)','2026-09-01')
    st.caption('A different price or date blocks the historical stress; it does not create a current valuation.')
    st.caption('The 5% control maximum is an engineering bound, not Cedar issuer approval.')
    st.header('Filing-risk review')
    st.caption('Loaded from Andrew Klaich’s previously completed Purdue GenAI Studio manual review (2026-12-08). Editable research record; no new AI response was generated at launch.')
    st.download_button('1. Export exact Purdue prompt',prompt(),'filing-risk-prompt.txt')
    if st.button('2. Call Purdue GenAI Studio'):
        try:st.session_state['raw_ai']=call_purdue()
        except Exception as exc:
            st.session_state['raw_ai']=''
            st.caption(f'Purdue unavailable: {type(exc).__name__}; manual route available. No scenario activated.')
    mode=st.selectbox('Response provenance',['Pending / none','Purdue live','Purdue manual paste','Engineering fixture'],index=2)
    raw=st.text_area('3. Raw model JSON',st.session_state.get('raw_ai',''),height=140)
    provenance=st.text_input('4. Actual model ID and response date',REVIEW_DEFAULT['model_and_date'])
    choice=st.selectbox('5. Your disposition',['pending','accept','correct','reject'],index=1)
    correction=st.selectbox('Corrected channel',['no_mapping','export_demand','inventory_charge','human_review']) if choice=='correct' else None
    note=st.text_area('6. Why this mapping is or is not relevant; what changed',REVIEW_DEFAULT['review_note'],height=90)
    reviewer=st.text_input('7. Reviewer name / initials',REVIEW_DEFAULT['reviewer'])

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
    st.markdown(f'<div class="status"><strong>INPUT BLOCKED</strong><span>{html.escape(str(exc))}</span></div>',unsafe_allow_html=True)
    st.stop()

st.markdown('''<div class="hero"><div class="eyebrow">FIN 439 · Integrated research desk</div>
<h1>Cedar × NVIDIA</h1><p>From corporate value to portfolio consequence — with the decision gate in view.</p></div>''',unsafe_allow_html=True)
st.markdown(f'<div class="status"><strong>ALLOCATION BLOCKED</strong><span>{html.escape(r["authorization"].removeprefix("BLOCKED: "))}. Research use remains available.</span></div>',unsafe_allow_html=True)
st.markdown('<div class="sectionlabel">Explore the analysis</div>',unsafe_allow_html=True)
overview_tab,valuation_tab,portfolio_tab,ai_tab,sources_tab=st.tabs(['Overview','Valuation','Portfolio impact','AI review','Sources & methods'])
with overview_tab:
    st.markdown('<div class="sectionlabel">Committee snapshot · historical scenario</div>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric('NVDA frozen close | 2026-09-01',f"${r['corporate_price']:.2f}/share")
    b.metric(f'{active.title()} DCF | 2026-09-01',f"${r['signal']['value_usd_share']:.2f}/share")
    c.metric('Overlay minus no overlay | one-time',f"{r['overlay_minus_no_overlay']:.2%}")
    st.caption(f"Selected {active.upper()} case · NVIDIA valuation and close: 2026-09-01 · Cedar research: {r['cedar_as_of']}. No live execution price is implied.")
    st.markdown('### Proposed committee direction')
    system_col,allocation_col=st.columns(2)
    system_col.markdown('<div class="decision"><div class="name">System decision</div><div class="action">Use for research · revise for live decisions</div><div class="why">The bridge supports discussion, but dates, approvals, and independent Purdue-session evidence need closure before decision use.</div></div>',unsafe_allow_html=True)
    allocation_col.markdown('<div class="decision"><div class="name">Capital decision</div><div class="action">Defer the NVDA sleeve</div><div class="why">The research valuation does not establish a current margin of safety, and Cedar has not approved NVDA eligibility or the required risk and cost evidence.</div></div>',unsafe_allow_html=True)
    st.caption('Student-stated direction, prepared with Codex assistance; final student review remains pending. Neither card is a trade instruction.')
    st.markdown('**How to use this app:** review the value range → inspect the funded portfolio impact → challenge a real Purdue filing interpretation → review dates and approval gates.')
    with st.expander('What you can change here'):
        st.write('The sidebar changes the hypothetical NVDA sleeve (0–5%) and the one-time BIL funding return. Both recalculate the portfolio impact. A valid, human-reviewed Purdue filing mapping can select the existing LOW DCF case instead of BASE. The price/date fields check the frozen September input and block mismatches. The December growth and beta judgments are displayed separately in Valuation; this screen does not silently mix them with the November Cedar portfolio.')
    st.caption(r['date_limit'])
    with st.expander('Decision logic and reversal conditions'):
        st.write('Use the system for research and committee discussion; defer actual NVDA allocation. A reviewed relevant filing-risk mapping can select the existing low case but never changes issuer eligibility. Reconsider only after a refreshed date-aligned valuation, updated filings and controls, verified holdings and indirect exposure, funding/risk/cost review, and explicit Cedar issuer and committee approvals.')
        st.write('The low DCF assumes lower revenue and margins, slower receivable/inventory conversion, +2 percentage points WACC and $15bn added claims. These are modeled assumptions, not measured losses from the filing.')
with valuation_tab:
    st.markdown('### Corporate valuation')
    st.caption('Frozen September 1, 2026 DCF cases. The separate December provisional research case is documented in the memo; it is not fed into this historical portfolio analysis.')
    st.markdown('<div class="sectionlabel">Valuation range · USD per share</div>',unsafe_allow_html=True)
    for col,name in zip(st.columns(3),('low','base','high')):
        value=r['valuations'][name]['per_share']
        selected=' sel' if name==active else ''
        label='Selected for stress' if name==active else 'Sensitivity · not selected'
        col.markdown(f'<div class="case{selected}"><div class="name">{name} case</div><div class="value">${value:,.2f}</div><div class="sub">{label}</div></div>',unsafe_allow_html=True)
    st.markdown(f"Selected {active.upper()} case implies **{r['nvda_scenario_return']:.2%}** versus the frozen **${r['corporate_price']:.2f}** close. Case values are scenarios, not probabilities.")
    st.caption('The selected September value flows into the Portfolio impact tab. The December provisional valuation below is a separate research vintage.')
    st.divider()
    st.markdown('### September guidance-aligned research sensitivity')
    aligned=json.loads((Path(__file__).parent/'outputs/guidance-aligned-september.json').read_text(encoding='utf-8'))
    st.markdown(f"**${aligned['revised']['per_share']:.2f}/share** at **{aligned['revised']['wacc']:.2%} WACC**, versus the preserved Project 1 BASE **${aligned['original']['per_share']:.2f}/share**. This separate September-as-of calculation uses the August Q4 gross-margin outlook, a consistent 20-year Treasury/ERP pairing, the student-selected pre-cutoff beta 2.00, and a reported diluted-share proxy.")
    st.caption('Q4 operating expense, later annual expense fade, growth, terminal ROIC and bridge haircuts remain analyst estimates. This research sensitivity does not replace the frozen DCF or flow into Cedar stress.')
    st.markdown('[Inputs, sources, and before/after bridge](https://github.com/AndrewK6637/Project-3/blob/main/docs/guidance-aligned-september.md)')
    st.divider()
    st.markdown('### Separate December provisional research')
    provisional=json.loads((Path(__file__).parent/'outputs/provisional-valuation-2026-12-04.json').read_text(encoding='utf-8'))
    preferred=provisional['student_adopted_provisional_beta2']
    prior_beta=provisional['student_adopted_provisional']
    st.markdown(f"**Student-selected research inputs:** FY2028–FY2032 revenue growth **50/25/15/10/5%** and company-specific beta **{preferred['beta']:.2f}**. The resulting provisional value is **${preferred['per_share']:.2f}/share** at **{preferred['wacc']:.2%} WACC**. The same growth path at inherited beta **{prior_beta['beta']:.2f}** gives **${prior_beta['per_share']:.2f}/share**. These rates are analyst judgments, not measured effects of the investigation.")
    with st.expander('Why these growth and beta judgments?'):
        st.write('The student chose 50% FY2028 growth below management’s earlier preliminary 70% expectation. Customer AI capital spending supports demand but is not an NVIDIA revenue commitment. The 25/15/10/5% fade reflects a larger revenue base, a maturing initial buildout, and possible U.S. and China competition. The December reporting and control review reduce forecast confidence; they do not measure the exact growth haircut. The rounded 2.00 beta follows pre-September NVDA/SPY return estimates near 2, while later company-specific news remains a separate risk question.')
        st.markdown('[Management and customer evidence](https://github.com/AndrewK6637/Project-3/blob/main/docs/growth-forecast-evidence-2026-12-06.md) · [December filing and source checks](https://github.com/AndrewK6637/Project-3/blob/main/docs/source-verification-2026-12-06.md)')
    st.table(pd.DataFrame([
        {'December research case':'Low','Value (USD/share)':f"${provisional['low']['per_share']:.2f}"},
        {'December research case':'Original provisional base','Value (USD/share)':f"${provisional['base']['per_share']:.2f}"},
        {'December research case':'High','Value (USD/share)':f"${provisional['high']['per_share']:.2f}"},
        {'December research case':'Chosen growth, beta 1.80','Value (USD/share)':f"${prior_beta['per_share']:.2f}"},
        {'December research case':'Chosen growth, beta 2.00','Value (USD/share)':f"${preferred['per_share']:.2f}"},
    ]))
    st.caption('December 4 reference close $138.81 occurred before the 4:45 p.m. SEC late-filing notice; it is not a post-disclosure execution price. The October 25 balance-sheet and share figures are unaudited proxies. This research value does not feed the frozen September/November portfolio stress or authorize NVDA.')
    st.markdown('[Provisional calculation and assumptions](https://github.com/AndrewK6637/Project-3/blob/main/docs/provisional-valuation-2026-12-04.md) · [Growth evidence and limits](https://github.com/AndrewK6637/Project-3/blob/main/docs/growth-forecast-evidence-2026-12-06.md) · [Beta regression](https://github.com/AndrewK6637/Project-3/blob/main/docs/company-specific-beta-2026-09-01.md)')
with portfolio_tab:
    st.markdown('### Portfolio consequence')
    left,right=st.columns([1.2,1],gap='large')
    with left:
        st.markdown('### Value → portfolio stress')
        st.markdown(f"**{active.title()} DCF ${r['signal']['value_usd_share']:.2f}** versus frozen close **${r['corporate_price']:.2f}** gives an NVDA scenario return of **{r['nvda_scenario_return']:.2%}**.")
        st.markdown(f"At a **{sleeve:.2%}** hypothetical sleeve, direct NVDA contribution is **{r['nvda_sleeve_contribution']:.2%}**. Displaced BIL contributes **{r['displaced_bil_contribution']:.2%}** at the entered **{bil_return:.2%}** one-time return. The overlay change versus keeping BIL is **{r['overlay_minus_no_overlay']:.2%}**.")
        st.caption('Formula: sleeve weight × (NVDA scenario return − BIL scenario return). Other holdings’ scenario returns are unspecified; this is not a total portfolio return.')
    with right:
        st.markdown('### Allocation · research weights')
        weights=pd.DataFrame({'Fund-only':r['cedar_candidate_weights'],'Illustrative overlay':r['overlay_weights']}).fillna(0)
        asset_colors={'BIL':'#8fbb83','IEF':'#9e8cc9','LQD':'#d2a36f','VT':'#70b9c5','NVDA':'#e5c66d'}
        asset_order=[asset for asset in asset_colors if asset in weights.index and (weights.loc[asset]>0).any()]
        allocation_rows=[]
        for portfolio in ('Fund-only','Illustrative overlay'):
            start=0.0
            for asset in asset_order:
                weight=float(weights.loc[asset,portfolio])
                if weight<=0:continue
                allocation_rows.append({'Portfolio':portfolio,'Asset':asset,'Weight':weight,
                                        'Start':start,'End':start+weight,'Center':start+weight/2,
                                        'LabelColor':'#101714' if asset in ('BIL','VT','NVDA') else '#f5f7ef'})
                start+=weight
        allocation_data=pd.DataFrame(allocation_rows)
        allocation_y=alt.Y('Portfolio:N',sort=['Fund-only','Illustrative overlay'],title=None,
                           scale=alt.Scale(paddingInner=.5,paddingOuter=.25),
                           axis=alt.Axis(labelColor='#e9efe8',labelFontSize=12,labelLimit=160,ticks=False,domain=False))
        allocation_x=alt.X('Start:Q',scale=alt.Scale(domain=[0,1],nice=False),
                           axis=alt.Axis(title=None,format='.0%',values=[0,.25,.5,.75,1],
                                         labelColor='#b8c6b8',gridColor='#35443a',tickColor='#64776a',domain=False))
        allocation_color=alt.Color('Asset:N',sort=asset_order,
                                   scale=alt.Scale(domain=asset_order,range=[asset_colors[a] for a in asset_order]),
                                   legend=alt.Legend(orient='top',direction='horizontal',title=None,
                                                     labelColor='#dce8d8',symbolType='square',symbolSize=110))
        allocation_base=alt.Chart(allocation_data).encode(
            x=allocation_x,y=allocation_y,color=allocation_color,
            tooltip=[alt.Tooltip('Portfolio:N'),alt.Tooltip('Asset:N'),
                     alt.Tooltip('Weight:Q',format='.2%',title='Allocation')])
        allocation_bars=allocation_base.mark_bar(size=30).encode(x2='End:Q')
        allocation_labels=alt.Chart(allocation_data).transform_filter(alt.datum.Weight>=.15).mark_text(
            align='center',baseline='middle',fontSize=11,fontWeight='bold'
        ).encode(x=alt.X('Center:Q',scale=alt.Scale(domain=[0,1],nice=False)),y=allocation_y,
                 text=alt.Text('Weight:Q',format='.1%'),
                 color=alt.Color('LabelColor:N',scale=None,legend=None))
        allocation_chart=(allocation_bars+allocation_labels).properties(height=130,padding={'top':2,'bottom':0,'left':0,'right':4}).configure_view(stroke=None)
        st.altair_chart(allocation_chart,width='stretch',theme=None)
        st.table(weights.map(lambda weight:f'{weight:.2%}'))
        st.caption(f"Overlay weights total {sum(r['overlay_weights'].values()):.2%}. The NVDA sleeve is funded from BIL, not added capital.")
with ai_tab:
    st.markdown('### Human-reviewed filing interpretation')
    st.markdown('''1. Export the exact prompt from the sidebar and submit it through Purdue GenAI Studio.
2. Paste the actual JSON response and enter its model ID and date.
3. Check the quote against the filing, write your own challenge, then accept, correct, or reject the mapping.
4. Save the review record and compare the selected valuation and portfolio effect with the starting BASE case.''')
    st.caption('A valid, human accepted or corrected relevant mapping activates the existing LOW case as a severe stress for review. The filing validates the risk channel, not its numerical shock size; the Q3 guidance already excluded China data-center compute sales. Rejection, invalid output, or service failure retains BASE. AI never changes the mandate block or calculates a new shock.')
    st.markdown('### Filing-risk evidence')
    st.caption(f"Source {EVIDENCE['source_id']} · published {EVIDENCE['published']} · {EVIDENCE['url']}")
    with st.expander('Read the exact filed passage before judging the AI response'):
        st.write(EVIDENCE['text'])
    if review_error:st.markdown(f'<div class="status"><strong>AI REVIEW BLOCKED</strong><span>{html.escape(review_error)}</span></div>',unsafe_allow_html=True)
    elif raw:
        st.caption(f"Quote and metadata guard passed · proposed channel: {proposal['channel']}. You still decide whether the interpretation is financially relevant.")
        if review:
            st.json(review)
            if mode!='Engineering fixture':st.download_button('Save actual review record',json.dumps(review,indent=2),'ai-review-record.json')
            else:st.caption('Engineering fixture only. This cannot serve as a live Purdue response or student challenge.')
    else:st.caption('No reviewed AI response yet. BASE remains selected; no trade authorization follows from the model.')
with sources_tab:
    st.markdown('### Dates, sources, and model boundaries')
    st.table(pd.DataFrame([
        {'Interface':'Corporate value and reference close','Value / boundary':'USD per share; September 1, 2026; unadjusted close'},
        {'Interface':'Cedar research decision','Value / boundary':f"November 2, 2026; last fund-price month {r['cedar_price_end']}"},
        {'Interface':'Portfolio weight and stress','Value / boundary':'Weights sum to 100%; one-time percentage-point effect'},
        {'Interface':'AI authority','Value / boundary':'Maps a filing quote to an existing scenario after human review; cannot authorize'},
    ]))
    st.caption(r['date_limit'])
    st.markdown('[Corporate source register](https://github.com/AndrewK6637/Project-3/blob/main/corporate/sources/register.json) · [Financial verification](https://github.com/AndrewK6637/Project-3/blob/main/00_PROJECT3_COMPLETION_CENTER/FINANCIAL_VERIFICATION.md) · [Decision memo](https://github.com/AndrewK6637/Project-3/blob/main/docs/decision-memo.md)')
    with st.expander('Data vintage, calculation detail, and AI disclosure'):
        st.json(r['signal'])
        st.write(f"NVIDIA Q2 FY2027 filing {EVIDENCE['url']} published {EVIDENCE['published']}; excerpt period {EVIDENCE['period']}. September 1 unadjusted close and Treasury yield are in corporate/sources/register.json. The default Cedar result is a frozen aggregate calculation snapshot; monthly Yahoo observations are not distributed in the current tree. CPI provenance remains in data/raw/signals.")
        st.caption('For full Cedar re-optimization, supply a locally obtained adjusted-price CSV and follow README data-route instructions. The public app replays the historical Cedar estimate; it does not re-estimate it from monthly prices.')
        st.write(f"Fund-only annual arithmetic mean estimate {r['cedar_annual_mean_estimate']:.2%}; annual volatility {r['cedar_annual_volatility']:.2%}; last fund-price month {r['cedar_price_end']}. These exclude NVDA and differ from the one-time stress.")
        st.write('OpenAI Codex assisted development. The student reports Purdue GenAI Studio use through the manual route; a signed redacted review is in the repository, while independent Studio-session proof remains pending. The financial analysis and final decisions remain the student’s. Educational research, not investment advice.')
