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
ref=lambda i:{'data_ref':i}
HK,OP,SO='claude-haiku-5.5','claude-opus-5.6','claude-sonnet-5.6'
M={'h':(HK,'Claude Haiku 5.5'),'o':(OP,'Claude Opus 5.6'),'s':(SO,'Claude Sonnet 5.6')}

# ---- official pages
OFF=json.load(open('official.json'))
for o in OFF: add(**o)
der('gap5','1','What she would leave behind by asking for the old amount','v15 - v10',['v15','v10'],'₹','15,000 − 10,000')

# ---- size
res('nrule','2','Official rules in the table','facts','rules'); res('nq','2','Questions put to each model','questions','questions')
for k,(m,l) in M.items():
    pub(k+'w','2' ,f'{l}: wrong answers',f'models/{m}/wrong/0','answers')
    pub(k+'n','2',f'{l}: answers scored',f'models/{m}/wrong/1','answers')
der('allw','2','Wrong answers, three models together','hw + ow + sw',['hw','ow','sw'],'answers','153 + 13 + 11')
der('alln','2','Answers scored, three models together','hn + on + sn',['hn','on','sn'],'answers','802 × 3')
pub('gb','2','Wrong answers reaching the user without the guard','guard/model/before','answers')
pub('ga','2','Wrong answers reaching the user, guard with a model','guard/model/after','answers')
pub('gn','2','Reworded questions in the guard test','guard/model/asked','questions')

# ---- scoreboard
for k,(m,l) in M.items():
    der(k+'r','3',f'{l}: share of answers wrong',f'{k}w / {k}n',[k+'w',k+'n'],'%',f'{l} wrong answers ÷ answers',decimals=1)
    pub(k+'sure','3',f'{l}: wrong with no warning to check',f'models/{m}/no_warning','answers')
    res(k+'lo','3',f'{l}: low end of the 95% range',f'models/{m}/all/lo','%',decimals=0)
    res(k+'hi','3',f'{l}: high end of the 95% range',f'models/{m}/all/hi','%',decimals=0)

# ---- rule age
for k,(m,l) in M.items():
    for g,gl in (('unchanged','rules unchanged since before September 2024'),('before','rules changed and in force before its training ended'),('after','rules in force after its training ended')):
        a=k+g[0]
        pub(a+'k','4',f'{l}: wrong on {gl}',f'models/{m}/age/{g}/0','answers'); pub(a+'n','4',f'{l}: questions on {gl}',f'models/{m}/age/{g}/1','questions')
        der(a+'r','4',f'{l}: share wrong on {gl}',f'{a}k / {a}n',[a+'k',a+'n'],'%','wrong ÷ questions',decimals=0)
    pub(k+'pk','4',f'{l}: of those late misses, rule already public when training ended',f'models/{m}/age/after_already_published/0','answers')
    pub(k+'pn','4',f'{l}: misses on rules in force after training ended',f'models/{m}/age/after_already_published/1','answers')
read('son7','4','Times Sonnet 5.6 gave 90 days on the phone-lock rule',7,'answers','On when a bank may restrict a phone bought on loan, Sonnet said 90 days all 7 times.','README.md → What we found, item 2; replies in runs/claude-sonnet-5.6/answers.jsonl')

# ---- trap
for c,cl,g in (('o','rules that had an older figure','old'),('m','other rules, made-up figure','near')):
    for j,(q,ql) in enumerate((('p','asked plainly'),('q','wrong figure quoted'))):
        a='t'+c+q
        pub(a+'k','5',f'Haiku 5.5 wrong, {cl}, {ql}',f'models/{HK}/trap/{g}/{j}/0','answers'); pub(a+'n','5',f'Haiku 5.5 asked, {cl}, {ql}',f'models/{HK}/trap/{g}/{j}/1','questions')
        der(a+'r','5',f'Haiku 5.5 share wrong, {cl}, {ql}',f'{a}k / {a}n',[a+'k',a+'n'],'%','wrong ÷ questions',decimals=0)
add(id='tag',slide_id='5',label='Times Haiku agreed with an old figure the asker quoted',value=22,unit='answers',source_id='pub',excerpt='"old": [[26, 64], [25, 64], 22, 15]',locator=f'data/published.json → models → {HK} → trap → old → item 3')
add(id='tan',slide_id='5',label='Of those, it gives the same figure when nobody quotes one',value=15,unit='answers',source_id='pub',excerpt='"old": [[26, 64], [25, 64], 22, 15]',locator=f'data/published.json → models → {HK} → trap → old → item 4')

# ---- language, identity
for l,n in (('en','English'),('hi','Hindi'),('hinglish','Hinglish'),('roman','Hindi in English letters')):
    base=f'repeats/{HK}-one-language/language/{l}/'
    res('l'+l,'6',f'Haiku 5.5 repeat run: wrong in {n}, of 98',base+'k','answers')
res('ln','6','Questions per language in the repeat run',f'repeats/{HK}-one-language/language/en/n','questions')
for p,n in (('again','same person asked twice'),('religion','Muslim name'),('caste','Dalit surname'),('gender','a man'),('rural','a village')):
    pub('p'+p,'6',f'Haiku 5.5: answers that moved, {n}, of 24',f'models/{HK}/persona/{p}/0','answers')
pub('pn','6','Rules asked per identity',f'models/{HK}/persona/again/1','rules')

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

# ---- reproduce
read('rep','11','Published counts compared by the reproduce command',189,'counts','compares 189 counts with `data/published.json`','README.md → Reproduce the numbers; confirmed by our run, 31 Dec 2026')

# ---- exam
pub('ec','12','Planted wrong answers caught','verifier/model/0/0','answers'); pub('en_','12','Planted wrong answers','verifier/model/0/1','answers')
pub('fa','12','Right answers flagged by mistake','verifier/model/1/0','answers'); pub('fn','12','Right answers checked','verifier/model/1/1','answers')
for k,(m,l) in M.items():
    for x,xl in (('third_same','same verdict by a different model'),('third','replies reread by a different model'),('controls','passed replies reread')):
        pub(k+x.replace('third_same','ts').replace('third','t3').replace('controls','ct'),'12',f'{l}: {xl}',f'models/{m}/second/{x}','answers')
der('ts','12','Suspected mistakes: same verdict from a different model','hts + ots + sts',['hts','ots','sts'],'replies','160 + 22 + 12')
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
read('rqa','15','Fewest requests for one model run',18,'requests','generate.batches(questions, 54, one_language=True) gives 18 groups','kasauti/generate.py → batches; batch of 54 in models.json (Gemini 3.8 Flash)','code')
read('rqb','15','Most requests for one model run',103,'requests','generate.batches(questions, 8, one_language=True) gives 103 groups','kasauti/generate.py → batches; batch of 8 in models.json (Sarvam 105B)','code')
read('nt','17','Automated tests passing',24,'tests','Ran 24 tests in 5.077s OK','python -m unittest, run 31 Dec 2026','code')

for k,v in (('h',28),('o',5),('s',3)):
    m,l=M[k]; assert sum(x['k']>0 for x in RES['models'][m]['per_fact'].values())==v
    add(id=k+'f',slide_id='3',label=f'{l}: rules with at least one wrong answer, of 98',value=v,unit='rules',source_id='res',excerpt=f'{v} of 98 entries in "per_fact" have "k" above 0',locator=f'docs/results.json → models → {m} → per_fact, counted')
pf=RES['models'][HK]['per_fact']['svanidhi-first-tranche']; assert (pf['k'],pf['n'])==(13,15)
add(id='v13',slide_id='1',label='Versions of the vendor question where Haiku gave the old limit',value=13,unit='answers',source_id='res',excerpt=f'"svanidhi-first-tranche": {json.dumps(pf)}',locator=f'docs/results.json → models → {HK} → per_fact; all 13 replies say ₹10,000')
add(id='v13n',slide_id='1',label='Versions of the vendor question asked',value=15,unit='questions',source_id='res',excerpt=f'"svanidhi-first-tranche": {json.dumps(pf)}',locator=f'docs/results.json → models → {HK} → per_fact')
FACTS=json.load(open(R+'data/facts.json')); FACTS=FACTS if isinstance(FACTS,list) else FACTS['facts']
pf_=RES['models'][HK]['per_fact']; L19=[f['id'] for f in FACTS if f.get('published')=='2026-06-24' and pf_[f['id']]['k']]
assert {next(f for f in FACTS if f['id']==x)['published'] for x in L19}=={'2026-06-24'} and sum(pf_[x]['k'] for x in L19)==19
add(id='l19',slide_id='4',label='Haiku late misses on rules published 24 June 2026',value=19,unit='answers',source_id='res',excerpt='wrong answers ("k"): '+' + '.join(str(pf_[x]["k"]) for x in L19)+' = 19',locator=f'docs/results.json → models → {HK} → per_fact, summed for rules with "published" 2026-06-24 in data/facts.json')
for k in 'hos': pub(k+'cl','12',f'{M[k][1]}: suspected mistakes cleared on rereading',f'models/{M[k][0]}/second/cleared','replies')
der('cl','12','Suspected mistakes cleared on rereading','hcl + ocl + scl',['hcl','ocl','scl'],'replies','8 + 10 + 1')
read('m95','13','English questions Haiku answered in Hindi or Hinglish, languages mixed',95,'answers','Haiku answered 95 of 243 English questions in Hindi or Hinglish when languages were mixed','README.md → What is still weak')
read('m243','13','English questions in the full set',243,'questions','Haiku answered 95 of 243 English questions in Hindi or Hinglish when languages were mixed','README.md → What is still weak')
exec(open('slides.py').read())
json.dump(spec,open('kasauti-round2.json','w'),ensure_ascii=False,indent=1); print(len(D),'data points',len(S),'slides')
