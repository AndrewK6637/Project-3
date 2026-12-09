import json, subprocess, sys
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from src.integrated import evaluate
from .independent_finance import calculate
from src.ai_review import EVIDENCE,fingerprint,validate,disposition,call_purdue

def test_finance_bridge_and_direction():
    r=evaluate(scenario='low')
    assert r['valuations']['low']['per_share']<r['valuations']['base']['per_share']<r['valuations']['high']['per_share']
    assert r['signal']['value_usd_share']==pytest.approx(54.05447823962604)
    assert r['nvda_scenario_return']==pytest.approx(54.05447823962604/217.44-1)
    assert r['nvda_sleeve_contribution']==pytest.approx(.02*(54.05447823962604/217.44-1))
    assert r['overlay_minus_no_overlay']==pytest.approx(r['nvda_sleeve_contribution'])
    assert sum(r['overlay_weights'].values())==pytest.approx(1)
    assert r['cedar_decision']['recommendation']=='Reject'

def test_independent_dcf_and_funding_math():
    r=evaluate(scenario='low',funding_asset_scenario_return=.01)
    for name in ('low','base','high'):
        assert calculate(name)['per_share_usd']==pytest.approx(r['valuations'][name]['per_share'],abs=1e-8)
    assert r['nvda_sleeve_contribution']==pytest.approx(-.015028101707171997)
    assert r['displaced_bil_contribution']==pytest.approx(.0002)
    assert r['overlay_minus_no_overlay']==pytest.approx(-.015228101707171997)
    assert all('BLOCKED' in evaluate(scenario=name)['authorization'] for name in ('low','base','high'))

@pytest.mark.parametrize('kwargs',[{'price_override':21744},{'price_date_override':'2026-11-02'},
                                    {'price_override':217.20}])
def test_cross_component_price_contract_blocks(kwargs):
    with pytest.raises(ValueError,match='price|Price'):
        evaluate(**kwargs)

def test_guard_and_disposition(monkeypatch):
    quote='Reduced demand due to export controls has and could in the future lead to excess inventory or cause us to incur related supply charges.'
    good={'fingerprint':fingerprint(),'source_id':'Q27','channel':'inventory_charge','quote':quote,
          'rationale':'This supports review of the existing inventory downside channel; magnitude remains an analyst input.'}
    assert validate(json.dumps(good))==good
    note='The cited demand and inventory language is relevant to the existing modeled low case.'
    assert disposition(good,'accept','test reviewer',review_note=note)['activated_scenario']=='low'
    assert disposition(good,'reject','test reviewer')['activated_scenario'] is None
    assert disposition(good,'correct','test reviewer','no_mapping',note)['activated_scenario'] is None
    gemini=json.loads((Path(__file__).resolve().parents[1]/'evidence/gemini-response-user-provided-2026-12-09.json').read_text(encoding='utf-8'))
    assert validate(gemini)==gemini
    assert gemini['channel']=='human_review'
    assert disposition(gemini,'accept','test reviewer',review_note=note)['activated_scenario'] is None
    for change in [{'quote':'fabricated risk evidence about export controls'}, {'source_id':'UNKNOWN'},
                   {'fingerprint':'wrong'},{'channel':'invented_shock'}]:
        with pytest.raises(ValueError):validate({**good,**change})
    monkeypatch.delenv('GENAI_API_KEY',raising=False)
    monkeypatch.delenv('GENAI_MODEL_ID',raising=False)
    with pytest.raises(RuntimeError):call_purdue()

def test_ai_free_runner_blocks_wrong_scale():
    root=Path(__file__).resolve().parents[1]
    p=root/'tests/engineering_wrong_scale.json'
    out=subprocess.check_output([sys.executable,str(root/'runner.py'),'--input',str(p)],cwd=root,text=True)
    obj=json.loads(out)
    assert obj['status']=='BLOCKED'
    assert 'stress and action blocked' in obj['reason']

def test_readme_baseline_command_runs():
    root=Path(__file__).resolve().parents[1]
    out=subprocess.check_output([sys.executable,str(root/'runner.py')],cwd=root,text=True)
    assert json.loads(out)['signal']['value_usd_share']==pytest.approx(133.97273639515174)

def test_ai_free_runner_comparable_engineering_input():
    root=Path(__file__).resolve().parents[1]
    before=json.loads(subprocess.check_output([sys.executable,str(root/'runner.py')],cwd=root,text=True))
    after=json.loads(subprocess.check_output([sys.executable,str(root/'runner.py'),'--input',
        str(root/'tests/engineering_funding_return.json')],cwd=root,text=True))
    assert before['signal']==after['signal']
    assert after['changed_input']=={'funding_asset_scenario_return':.01}
    assert after['nvda_sleeve_contribution']==pytest.approx(before['nvda_sleeve_contribution'])
    assert after['overlay_minus_no_overlay']==pytest.approx(before['overlay_minus_no_overlay']-.0002)
    assert after['authorization']==before['authorization']

def test_streamlit_ai_scenario_and_fail_closed():
    root=Path(__file__).resolve().parents[1]
    fixture=(root/'tests/engineering_ai_fixture.json').read_text()
    completed=json.loads((root/'evidence/purdue-review-corrected-model-2026-12-09.json').read_text())
    a=AppTest.from_file(str(root/'app.py'),default_timeout=30).run()
    assert not a.exception
    assert [tab.label for tab in a.tabs]==['Overview','Valuation','Portfolio impact','AI review','Sources & methods']
    assert any('Cedar fund universe excludes NVDA' in x.value for x in a.markdown)
    assert any('Use for research' in x.value for x in a.markdown)
    assert any('Defer the NVDA sleeve' in x.value for x in a.markdown)
    assert any('50/25/15/10/5%' in x.value and '$132.19/share' in x.value for x in a.markdown)
    assert not a.error
    assert a.sidebar.selectbox[0].value==completed['provenance']
    assert json.loads(a.sidebar.text_area[0].value)==completed['proposal']
    assert a.sidebar.text_input[2].value==completed['model_and_date']
    assert a.sidebar.selectbox[1].value==completed['disposition']
    assert a.sidebar.text_area[1].value==completed['review_note']
    assert a.sidebar.text_input[3].value==completed['reviewer']
    assert a.metric[1].value=='$54.05/share'
    assert any('ALLOCATION BLOCKED' in x.value for x in a.markdown)
    assert any('previously completed Purdue GenAI Studio' in x.value for x in a.get('caption'))
    a.sidebar.text_area[1].set_value('My edited review note').run()
    assert a.sidebar.text_area[1].value=='My edited review note'
    a.run()
    assert a.sidebar.text_area[1].value=='My edited review note'
    a.sidebar.selectbox[0].set_value('Engineering fixture')
    a.sidebar.text_area[0].set_value(fixture)
    a.sidebar.selectbox[1].set_value('accept')
    a.sidebar.text_area[1].set_value('The cited demand and inventory language is relevant to the existing low case.')
    a.sidebar.text_input[3].set_value('engineering reviewer')
    a.run()
    assert not a.exception
    assert a.metric[1].value=='$54.05/share'
    assert a.metric[2].value=='-1.50%'
    assert any('Engineering fixture only' in x.value for x in a.get('caption'))
    assert any('ALLOCATION BLOCKED' in x.value for x in a.markdown)
    a.sidebar.selectbox[0].set_value('Purdue manual paste').run()
    assert a.metric[1].value=='$133.97/share'
    assert any('Known engineering fixture' in x.value for x in a.markdown)
    a.sidebar.selectbox[0].set_value('Engineering fixture').run()
    a.sidebar.selectbox[1].set_value('reject').run()
    assert a.metric[1].value=='$133.97/share'
    assert any('ALLOCATION BLOCKED' in x.value for x in a.markdown)
    a.sidebar.selectbox[1].set_value('correct').run()
    a.sidebar.selectbox[2].set_value('no_mapping').run()
    assert a.metric[1].value=='$133.97/share'
    a.sidebar.selectbox[2].set_value('export_demand').run()
    assert a.metric[1].value=='$54.05/share'
    assert any('ALLOCATION BLOCKED' in x.value for x in a.markdown)
    a.sidebar.text_area[0].set_value(fixture.replace('Reduced demand','Invented demand')).run()
    assert a.metric[1].value=='$133.97/share'
    assert any('AI REVIEW BLOCKED' in x.value for x in a.markdown)
    assert any('ALLOCATION BLOCKED' in x.value for x in a.markdown)
    a.sidebar.text_area[0].set_value('').run()
    assert a.metric[1].value=='$133.97/share'
    a.sidebar.text_input[0].set_value('21744').run()
    assert len(a.metric)==0
    assert any('INPUT BLOCKED' in x.value for x in a.markdown)
