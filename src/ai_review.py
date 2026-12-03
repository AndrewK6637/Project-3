"""Bounded filing interpretation; numerical finance and approval remain deterministic."""
import hashlib, json, os
from pathlib import Path
import requests
from .data import ROOT

EVIDENCE=json.loads((ROOT/'corporate/filing_excerpt.json').read_text(encoding='utf-8'))
CHANNELS={'export_demand':'low','inventory_charge':'low','no_mapping':None,'human_review':None}

def fingerprint():
    return hashlib.sha256(json.dumps(EVIDENCE,sort_keys=True).encode()).hexdigest()

def prompt():
    return ('Assess whether this filed risk supports activating an EXISTING low-case stress for analyst review. '
            'Return JSON only with exactly fingerprint, source_id, channel, quote, rationale. '
            'channel must be export_demand, inventory_charge, no_mapping, or human_review. '
            'Use an exact quote from the excerpt; do not set financial shock sizes or authorize a trade. '
            f'Fingerprint: {fingerprint()}\nEvidence: {json.dumps(EVIDENCE,ensure_ascii=False)}')

def validate(raw):
    try: obj=json.loads(raw) if isinstance(raw,str) else raw
    except (ValueError,TypeError) as e:raise ValueError('AI JSON parse failed') from e
    if not isinstance(obj,dict) or set(obj)!={'fingerprint','source_id','channel','quote','rationale'}:
        raise ValueError('AI schema invalid')
    if obj['fingerprint']!=fingerprint() or obj['source_id']!=EVIDENCE['source_id']:
        raise ValueError('AI source/fingerprint mismatch')
    if EVIDENCE['period']>EVIDENCE['published'] or EVIDENCE['published']>'2026-09-01':
        raise ValueError('Filing release exceeds corporate valuation cutoff')
    if obj['channel'] not in CHANNELS:raise ValueError('AI channel invalid')
    if not isinstance(obj['quote'],str) or len(obj['quote'])<25 or obj['quote'] not in EVIDENCE['text']:
        raise ValueError('AI quote unsupported')
    if not isinstance(obj['rationale'],str) or not 20<=len(obj['rationale'])<=600:
        raise ValueError('AI rationale invalid')
    return obj

def call_purdue():
    key=os.getenv('GENAI_API_KEY');model=os.getenv('GENAI_MODEL_ID')
    if not key or not model:raise RuntimeError('Purdue credentials/model unavailable; use manual review')
    response=requests.post('https://genai.rcac.purdue.edu/api/chat/completions',
        headers={'Authorization':f'Bearer {key}','Content-Type':'application/json'},
        json={'model':model,'messages':[{'role':'user','content':prompt()}],'stream':False},timeout=30)
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content']

def disposition(proposal, choice, reviewer, corrected_channel=None, review_note=''):
    obj=validate(proposal)
    if choice not in ('accept','correct','reject') or not reviewer.strip():
        raise ValueError('Human disposition and reviewer required')
    if choice=='correct' and (corrected_channel not in CHANNELS or len(review_note.strip())<20):
        raise ValueError('Correction requires allowed channel and substantive review note')
    if choice=='accept' and len(review_note.strip())<20:
        raise ValueError('Acceptance requires semantic relevance note')
    selected=corrected_channel if choice=='correct' else obj['channel']
    return {'proposal':obj,'disposition':choice,'reviewer':reviewer,
            'corrected_channel':corrected_channel if choice=='correct' else None,
            'review_note':review_note,'selected_channel':selected if choice!='reject' else None,
            'activated_scenario':CHANNELS[selected] if choice in ('accept','correct') else None,
            'status':'REVIEWED' if choice in ('accept','correct') else 'REJECTED'}
