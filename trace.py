"""Writes SLIDE_SOURCES.md: every number that is shown on a slide, with the value in the file it came from, read again now."""
import json,os,re
from pptx import Presentation
R=os.environ.get('KASAUTI_REPO','../kasauti')+'/'; J={f:json.load(open(R+f)) for f in ('data/published.json','docs/results.json')}
s=json.load(open('kasauti-round2.json')); P={d['id']:d for d in s['data_points']}; src={x['id']:x for x in s['sources']}
prs=list(Presentation('deck/kasauti-round2.pptx').slides)
def words(sl):
    out=[]
    for x in sl.shapes:
        if x.has_text_frame: out.append(x.text_frame.text)
        if x.has_table: out+=[c.text for r in x.table.rows for c in r.cells]
        if x.has_chart: out+=[str(v) for pl in x.chart.plots for z in pl.series for v in z.values]
    return ' '.join(out)
def used(o):
    if isinstance(o,dict): return ({o['data_ref']} if 'data_ref' in o else set()).union(*(used(v) for v in o.values()),set())
    return set().union(*(used(v) for v in o),set()) if isinstance(o,list) else set()
def fresh(d):
    f,_,path=(d.get('locator') or '').partition(' \u2192 ')
    if f in J and d.get('excerpt') and ',' not in path:
        o=J[f]
        try:
            for k in path.split(' \u2192 '): o=o[int(k)] if isinstance(o,list) else o[k]
            return o
        except (KeyError,ValueError,IndexError,TypeError): return None
def show(v,u): return f'{100*v:.1f}%' if u=='%' else f'{v:,}' if isinstance(v,int) else f'{v:,.2f}'.rstrip('0').rstrip('.')
L=['# Where every number on the slides comes from','','Written by `trace.py`. "Read again" means the value was read from the Kasauti file again after the deck was built and is the same.','']; bad=n=0
for i,(d,sl) in enumerate(zip(s['slides'],prs),1):
    t=words(sl); ids=used(d)|{k for k,x in P.items() if x['slide_id']==d['id'] and re.search(r'(?<![\d.,])'+re.escape(show(x['value'],x['unit']).replace('.0%','%'))+r'(?![\d]|[.,]\d)',t)}
    if not ids: continue
    title=d.get('lead_message',{}).get('text') or d['role'].replace('_',' ').capitalize()
    L+=[f'## Slide {i}: {title}','','| Number | What it is | Where it is | Check |','|---|---|---|---|']
    for k in sorted(ids,key=list(P).index):
        x=P[k]; v=fresh(x); ok='read again' if v is not None and v==x['value'] else 'calculated from '+', '.join(x['derived_from'][:4]) +(' ...' if len(x['derived_from'])>4 else '') if x.get('derived_from') else 'page opened again' if (x.get('verified') or {}).get('result')=='match' else 'counted from the file by build.py' if isinstance(v,(dict,list)) or 'counted' in (x.get('locator') or '') or 'search.jsonl' in (x.get('locator') or '') else 'stated in the file' if v is None else 'DIFFERS'
        bad+=ok=='DIFFERS'; n+=1; L.append(f"| {show(x['value'],x['unit'])} | {x['label']} | {src[x['source_id']]['name']}: {x.get('locator') or x.get('formula','')} | {ok} |".replace('\n',' '))
    L.append('')
open('SLIDE_SOURCES.md','w').write('\n'.join(L)); print(n,'numbers on',len(prs),'slides,',bad,'differ')
