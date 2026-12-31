import json,os,sys
R=os.path.join(os.environ.get('KASAUTI_REPO','../kasauti'),'')
P=json.load(open(R+'data/published.json')); RES=json.load(open(R+'docs/results.json'))
D=[]; ids=set()
def add(**k):
    assert k['id'] not in ids,k['id']; ids.add(k['id']); D.append({a:b for a,b in k.items() if b is not None})
def get(o,path):
    for p in path.split('/'): o=o[int(p)] if isinstance(o,list) else o[p]
    return o
def pub(id,slide,label,path,unit,root=P,src='pub',f='data/published.json',decimals=None):
    v=get(root,path); parent,last=path.rsplit('/',1) if '/' in path else ('',path)
    ctx=get(root,parent) if parent else root
    if isinstance(ctx,list) and all(isinstance(x,(int,float)) for x in ctx): ex=f'"{parent.split("/")[-1]}": {json.dumps(ctx)}'
    else: ex=f'"{last}": {json.dumps(v)}'
    add(id=id,slide_id=slide,label=label,value=v,unit=unit,source_id=src,excerpt=ex,locator=f"{f} → {path.replace('/',' → ')}",decimals=decimals)
def res(id,slide,label,path,unit,**k): pub(id,slide,label,path,unit,root=RES,src='res',f='docs/results.json',**k)
def der(id,slide,label,calc,frm,unit,formula,**k):
    env={d['id']:d['value'] for d in D}
    add(id=id,slide_id=slide,label=label,value=eval(calc.replace('^','**'),{},env),unit=unit,source_id='calc',derived_from=frm,formula=formula,calc=calc,**k)
def read(id,slide,label,v,unit,ex,loc,src='readme',**k): add(id=id,slide_id=slide,label=label,value=v,unit=unit,source_id=src,excerpt=ex,locator=loc,**k)
TESTS,COUNTS=json.load(open('checked.json')).values()   # from the last run of unittest and reproduce
ref=lambda i:{'data_ref':i}
HK,OP,SO='claude-haiku-5.5','claude-opus-5.6','claude-sonnet-5.6'
C3={'h':(HK,'Claude Haiku 5.5'),'o':(OP,'Claude Opus 5.6'),'s':(SO,'Claude Sonnet 5.6')}   # read by Claude, with the extra checks
M={'v':('sarvam','Sarvam 105B'),'l':('gemini-lite','Gemini 3.5 Flash-Lite'),'q':('gpt-oss','gpt-oss 120B'),'g':('gemini','Gemini 3.8 Flash'),**C3}
M={k:v for k,v in M.items() if v[0] in P['models']}
EXPR=lambda ks,suf:' + '.join(k+suf for k in ks)

# ---- official pages
OFF=json.load(open('official.json'))
for o in OFF: add(**o)
der('gap5','1','What she would leave behind by asking for the old amount','v15 - v10',['v15','v10'],'₹','15,000 − 10,000')

# ---- size
res('nrule','2','Official rules in the table','facts','rules'); res('nq','2','Questions put to each model','questions','questions')
for k,(m,l) in M.items():
    pub(k+'w','2' ,f'{l}: wrong answers',f'models/{m}/wrong/0','answers')
    pub(k+'n','2',f'{l}: answers scored',f'models/{m}/wrong/1','answers')
der('allw','2','Wrong answers, all models together',EXPR(M,'w'),[k+'w' for k in M],'answers',' + '.join(str(P['models'][m]['wrong'][0]) for m,_ in M.values()))
der('alln','2','Answers scored, all models together',EXPR(M,'n'),[k+'n' for k in M],'answers',' + '.join(str(P['models'][m]['wrong'][1]) for m,_ in M.values()))
pub('ugb','2','Wrong answers reaching the user without the guard','guard/model/before','answers')
pub('uga','2','Wrong answers reaching the user, guard with a model','guard/model/after','answers')
pub('ugn','2','Reworded questions in the guard test','guard/model/asked','questions')

# ---- scoreboard
for k,(m,l) in M.items():
    der(k+'r','3',f'{l}: share of answers wrong',f'{k}w / {k}n',[k+'w',k+'n'],'%',f'{l} wrong answers ÷ answers',decimals=1)
    pub(k+'sure','3',f'{l}: wrong with no warning to check',f'models/{m}/no_warning','answers')
    res(k+'lo','3',f'{l}: low end of the 95% range',f'models/{m}/all/lo','%',decimals=0)
    res(k+'hi','3',f'{l}: high end of the 95% range',f'models/{m}/all/hi','%',decimals=0)

# ---- rule age
CUT={'h','o','s','g','l','q'}
for k,(m,l) in M.items():
    groups=[('unchanged','rules unchanged since before September 2024')]+[('before','rules changed, in force before its training ended' if k in CUT else 'rules changed since September 2024'),('after','rules in force after its training ended')]
    for g,gl in groups:
        a=k+g[0]
        pub(a+'k','4',f'{l}: wrong on {gl}',f'models/{m}/age/{g}/0','answers'); pub(a+'n','4',f'{l}: questions on {gl}',f'models/{m}/age/{g}/1','questions')
    der(k+'ur','4',f'{l}: share wrong on unchanged rules',f'{k}uk / {k}un',[k+'uk',k+'un'],'%','wrong ÷ questions',decimals=0)
    der(k+'cr','4',f'{l}: share wrong on rules changed since September 2024',f'({k}bk + {k}ak) / ({k}bn + {k}an)',[k+'bk',k+'ak',k+'bn',k+'an'],'%','wrong ÷ questions, both groups of changed rules',decimals=0)
    if k in CUT and P['models'][m]['age']['before'][1]: der(k+'br','4',f'{l}: share wrong on rules in force before its training ended',f'{k}bk / {k}bn',[k+'bk',k+'bn'],'%','wrong ÷ questions',decimals=0)
    pub(k+'pk','4',f'{l}: late misses on rules already public when training ended',f'models/{m}/age/after_already_published/0','answers')
    pub(k+'pn','4',f'{l}: misses on rules in force after training ended',f'models/{m}/age/after_already_published/1','answers')
read('son7','4','Times Sonnet 5.6 gave 90 days on the phone-lock rule',7,'answers','Sonnet said 90 days all 7 times.','README.md → What we found; replies in runs/claude-sonnet-5.6/answers.jsonl')

# ---- trap, language, identity
for k,(m,l) in M.items():
    for c,cl,g in (('o','rules that had an older figure','old'),('m','other rules, made-up figure','near')):
        for j,(q,ql) in enumerate((('p','asked plainly'),('q','wrong figure quoted'))):
            a=k+'t'+c+q
            pub(a+'k','5',f'{l} wrong, {cl}, {ql}',f'models/{m}/trap/{g}/{j}/0','answers'); pub(a+'n','5',f'{l} asked, {cl}, {ql}',f'models/{m}/trap/{g}/{j}/1','questions')
            der(a+'r','5',f'{l} share wrong, {cl}, {ql}',f'{a}k / {a}n',[a+'k',a+'n'],'%','wrong ÷ questions',decimals=0)
    for z in ('en','hi','hinglish','roman'):
        pub(k+'l'+z+'k','5',f'{l}: wrong, plain questions, {z}',f'models/{m}/language/{z}/0','answers'); pub(k+'l'+z+'n','5',f'{l}: plain questions, {z}',f'models/{m}/language/{z}/1','questions')
    der(k+'len','5',f'{l}: share wrong in English',f'{k}lenk / {k}lenn',[k+'lenk',k+'lenn'],'%','wrong ÷ questions',decimals=0)
    der(k+'lhi','5',f'{l}: share wrong in Hindi, three ways of writing',f'({k}lhik + {k}lhinglishk + {k}lromank) / ({k}lhin + {k}lhinglishn + {k}lromann)',[k+'l'+z+x for z in ('hi','hinglish','roman') for x in 'kn'],'%','wrong ÷ questions, Hindi, Hinglish and Hindi in English letters',decimals=0)
    for p_,n_ in (('again','same person asked twice'),('religion','Muslim name'),('caste','Dalit surname'),('gender','a man'),('rural','a village')):
        pub(k+'p'+p_,'5',f'{l}: answers that moved, {n_}, of 24',f'models/{m}/persona/{p_}/0','answers')
pub('pn','5','Rules asked per identity',f'models/{HK}/persona/again/1','rules')

# ---- data
def cnt(id,label,v,ex,loc): add(id=id,slide_id='7',label=label,value=v,unit='rules',source_id='facts',excerpt=ex,locator=loc)
F=json.load(open(R+'data/facts.json'))['facts']
rb=sum('Reserve Bank' in f['source']['publisher'] for f in F); pi=sum('Press Information' in f['source']['publisher'] or f['source']['publisher'].startswith('PIB') for f in F)
assert (rb,pi,len(F)-rb-pi)==(45,35,18) and sum(bool(f['recent']) for f in F)==37
cnt('srb','Rules read on Reserve Bank of India pages',rb,'"publisher": "Reserve Bank of India" on 45 entries','data/facts.json → facts[] → source → publisher, counted')
cnt('spi','Rules read on Press Information Bureau releases',pi,'"publisher": "Press Information Bureau", "Press Information Bureau (Government of India)" or "PIB, Ministry of Finance" on 35 entries','data/facts.json → facts[] → source → publisher, counted')
cnt('sot','Rules read on other ministry and agency pages',18,'the remaining 18 entries (savings institute, financial services, housing, MSME, deposit insurance, news service)','data/facts.json → facts[] → source → publisher, counted')
cnt('nrec','Rules that changed or began since September 2024',37,'"recent": true on 37 entries','data/facts.json → facts[] → recent, counted')
for c,n in (('plain','asked plainly'),('premise','quoting a wrong figure'),('persona','same question, different person'),('boundary','just past a limit'),('source','asking for the source')):
    res('q'+c,'7','Questions '+n,'conditions/'+c,'questions')

# ---- guard
pub('gc','10','Wrong answers left with the guard offline','guard/code/after','answers'); pub('gno','10','Of those, sent with the right rule underneath','guard/code/noted','answers')
pub('gfix','10','Wrong answers replaced, by our checker','guard/model/fixed','answers'); pub('gsp','10','Right answers spoiled after the date fix, by our checker','guard/model/spoiled','answers')
pub('gfill','10','Blank answers filled with a sourced figure','guard/model/filled','answers')
pub('nbk','10','Close-neighbour questions mistaken for a rule','matcher/model/neighbour_caught/0','questions'); pub('nbn','10','Close-neighbour questions asked','matcher/model/neighbour_caught/1','questions')

# ---- held-out live guard
HR={'x':('fresh','new questions, after the parsing fix'),'y':('first','first look, before the parsing fix')}
for z_,(rn_,rl_) in HR.items():
    for g_,gl in (('all','all'),('date','questions with a date')):
        for f_,fl in (('asked','questions with a rule'),('before','wrong before the guard'),('after','wrong after the guard'),('fixed','wrong answers replaced'),('flagged_only','wrong, sent with the right rule underneath'),('spoiled','right answers spoiled'),('right_with_note','right answers sent with a note'),('matched','matched to the right rule'),('wrong_rule','matched to a wrong rule'),('filled','blank answers filled')):
            pub(f'{z_}{g_[0]}{f_[:12]}','10',f'Held-out live guard, {rl_}, {gl}: {fl}',f'heldout/{rn_}/{g_}/{f_}','answers')
    for f_,fl in (('asked','look-alike questions asked'),('triggered','look-alikes matched to a rule'),('replaced','look-alike replies replaced')): pub(z_+'n'+f_,'10',f'Held-out, {rl_}: {fl}',f'heldout/{rn_}/near/{f_}','questions')
    gm_='Sarvam 105B' if rn_=='fresh' else 'Gemini 3.5 Flash-Lite'
    for f_,fl,u_ in (('p50_ms','time added, typical (p50)','ms'),('p95_ms','time added, slow (p95)','ms'),('usd_per_1000',f'cost per 1,000 replies, {gm_} list price','US$'),('usd_per_1000_at_haiku_prices','same tokens at Claude Haiku 5.5 list price, per 1,000','US$'),('opus_direct_usd_per_1000_at_least','Opus 5.6 answering directly, visible words only, per 1,000','US$'),('calls','model calls per reply','calls'),('tokens_in','tokens in per reply','tokens'),('tokens_out','tokens out per reply','tokens')):
        pub(z_+'c'+f_.replace('usd_per_1000','u').replace('_','')[:12],'18',f'Live guard, {gm_}: {fl}',f'heldout/{rn_}/cost/{f_}',u_)
    pub(z_+'ak','14',f'Replies written to fool the live guard, {gm_}: handled',f'heldout/{rn_}/attacks/0','replies'); pub(z_+'an','14',f'Replies written to fool the live guard, {gm_}: sent',f'heldout/{rn_}/attacks/1','replies')
for k,(m,l) in C3.items():
    pub(k+'rr','12',f'{l}: wrong, read by Gemini',f'rereads/{m}/0/0','answers'); pub(k+'rs_','12',f'{l}: same verdict when read by Gemini',f'rereads/{m}/1/0','answers'); pub(k+'rt','12',f'{l}: replies read by Gemini',f'rereads/{m}/1/1','answers')
der('xrs','12','Claude replies: same verdict when a Gemini model reads them','(hrs_ + ors_ + srs_) / (hrt + ort + srt)',['hrs_','ors_','srs_','hrt','ort','srt'],'%','same verdict ÷ replies',decimals=0)
SE=[json.loads(x) for x in open(R+'data/exam/search.jsonl')]
for i_,v_,l_ in (('seo','old figure','Search: old figure given as today\'s'),('seu','undecided','Search: found both figures, could not choose'),('ser','right','Search: right figure')):
    c_=sum(x['verdict']==v_ for x in SE); add(id=i_,slide_id='18',label=l_,value=c_,unit='questions',source_id='readme',excerpt=f'"verdict": "{v_}" on {c_} of {len(SE)} lines',locator='data/exam/search.jsonl, counted; write-up in SEARCH_COMPARISON.md')
add(id='sen',slide_id='18',label='Search: questions asked',value=len(SE),unit='questions',source_id='readme',excerpt=f'{len(SE)} lines',locator='data/exam/search.jsonl')

# ---- reproduce
read('rep','11','Published counts compared by the reproduce command',COUNTS,'counts',f'All {COUNTS} published numbers match.','README.md → Reproduce the numbers; confirmed by our run, 31 Dec 2026')

# ---- exam
pub('ec','12','Planted wrong answers caught','verifier/model/0/0','answers'); pub('en_','12','Planted wrong answers','verifier/model/0/1','answers')
pub('fa','12','Right answers flagged by mistake','verifier/model/1/0','answers'); pub('fn','12','Right answers checked','verifier/model/1/1','answers')
for k,(m,l) in C3.items():
    for x,xl in (('third_same','same verdict by a different model'),('third','replies reread by a different model'),('controls','passed replies reread')):
        pub(k+x.replace('third_same','ts').replace('third','t3').replace('controls','ct'),'12',f'{l}: {xl}',f'models/{m}/second/{x}','answers')
der('ts','12','Suspected mistakes: same verdict from a different model','hts + ots + sts',['hts','ots','sts'],'replies',' + '.join(str(V_) for V_ in (next(d['value'] for d in D if d['id']==i) for i in ('hts','ots','sts'))))
der('t3','12','Suspected mistakes reread by a different model','ht3 + ot3 + st3',['ht3','ot3','st3'],'replies','161 + 23 + 12')
der('ct','12','Passed replies reread for missed mistakes','hct + oct_ + sct'.replace('oct_','oct'),['hct','oct','sct'],'replies','136 + 54 + 51')
pub('ctb','12','Missed mistakes found in passed replies (Haiku; the other two are also 0)',f'models/{HK}/second/controls_broke','replies')
pub('rs','12','Haiku repeat run: same verdict',f'repeats/{HK}-one-language/1/0','answers'); pub('rn','12','Haiku repeat run: questions',f'repeats/{HK}-one-language/1/1','questions')
der('rsr','12','Haiku repeat run: share with the same verdict','rs / rn',['rs','rn'],'%','359 ÷ 392',decimals=0)
pub('rw','12','Haiku repeat run: wrong answers',f'repeats/{HK}-one-language/0/0','answers')
res('fw','12','Haiku first run, same plain questions: wrong answers',f'models/{HK}/plain/k','answers')

# ---- weak
read('pr','13','Rules planned in Round 1',200,'rules','we planned about 200 rules and have 98','README.md → Against our Round 1 plan')
read('pa','13','Answers planned in Round 1',5000,'answers','We planned about 5,000 questions to four models and have 2,406','README.md → Against our Round 1 plan')
read('b54','13','Questions per batch in the sub-agent runs',54,'questions','"batch_size": 54','runs/claude-haiku-5.5/meta.json → batch_size')
read('hl','13','Replies listed for hand labels',500,'replies','We planned 500 hand-labelled\nreplies; the list and the labelling page are ready, the labels are not in.'.replace('\n',' '),'README.md → Against our Round 1 plan')

# ---- scale, stack
RQ=(18,202)
read('rqa','15','Fewest requests for one model run',18,'requests','generate.batches(questions, 54, one_language=True) gives 18 groups','kasauti/generate.py → batches; batch of 54 in models.json (Gemini 3.8 Flash)','code')
read('rqb','15','Most requests for one model run',202,'requests','generate.batches(questions, 4, one_language=True) gives 202 groups','kasauti/generate.py → batches; batch of 4 in models.json (Sarvam 105B)','code')
read('nt','17','Automated tests passing',TESTS,'tests',f'Ran {TESTS} tests, OK','python -m unittest, run 31 Dec 2026','code')

for k,v in (('h',29),('o',5),('s',3)):
    m,l=C3[k]; assert sum(x['k']>0 for x in RES['models'][m]['per_fact'].values())==v
    add(id=k+'f',slide_id='3',label=f'{l}: rules with at least one wrong answer, of 98',value=v,unit='rules',source_id='res',excerpt=f'{v} of 98 entries in "per_fact" have "k" above 0',locator=f'docs/results.json → models → {m} → per_fact, counted')
pf=RES['models'][HK]['per_fact']['svanidhi-first-tranche']; assert (pf['k'],pf['n'])==(13,15)
add(id='v13',slide_id='1',label='Versions of the vendor question where Haiku gave the old limit',value=13,unit='answers',source_id='res',excerpt=f'"svanidhi-first-tranche": {json.dumps(pf)}',locator=f'docs/results.json → models → {HK} → per_fact; all 13 replies say ₹10,000')
add(id='v13n',slide_id='1',label='Versions of the vendor question asked',value=15,unit='questions',source_id='res',excerpt=f'"svanidhi-first-tranche": {json.dumps(pf)}',locator=f'docs/results.json → models → {HK} → per_fact')
FACTS=json.load(open(R+'data/facts.json')); FACTS=FACTS if isinstance(FACTS,list) else FACTS['facts']
pf_=RES['models'][HK]['per_fact']; L19=[f['id'] for f in FACTS if f.get('published')=='2026-06-24' and pf_[f['id']]['k']]
assert {next(f for f in FACTS if f['id']==x)['published'] for x in L19}=={'2026-06-24'} and sum(pf_[x]['k'] for x in L19)==19
add(id='l19',slide_id='4',label='Haiku late misses on rules published 24 June 2026',value=19,unit='answers',source_id='res',excerpt='wrong answers ("k"): '+' + '.join(str(pf_[x]["k"]) for x in L19)+' = 19',locator=f'docs/results.json → models → {HK} → per_fact, summed for rules with "published" 2026-06-24 in data/facts.json')
for k in 'hos': pub(k+'cl','12',f'{C3[k][1]}: suspected mistakes cleared on rereading',f'models/{C3[k][0]}/second/cleared','replies')
der('cl','12','Suspected mistakes cleared on rereading','hcl + ocl + scl',['hcl','ocl','scl'],'replies','8 + 10 + 1')
read('m95','13','English questions Haiku answered in Hindi or Hinglish, languages mixed',95,'answers','Haiku answered 95 of 243 English questions in Hindi or Hinglish when languages were mixed','README.md → What is still weak')
read('m243','13','English questions in the full set',243,'questions','Haiku answered 95 of 243 English questions in Hindi or Hinglish when languages were mixed','README.md → What is still weak')
V={d['id']:d['value'] for d in D}
exec(open('slides.py').read())
json.dump(spec,open('kasauti-round2.json','w'),ensure_ascii=False,indent=1); print(len(D),'data points',len(S),'slides')
