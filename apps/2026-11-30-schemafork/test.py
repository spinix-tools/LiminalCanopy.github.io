import itertools,json,random,subprocess,pathlib
from jsonschema import Draft202012Validator
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).resolve().parent
js="""const fs=require('fs'),vm=require('vm');const h=fs.readFileSync('index.html','utf8');const c=vm.runInNewContext(h.split('<script id=\"core\">')[1].split('</script>')[0]+'\\nSF');const input=JSON.parse(fs.readFileSync(0,'utf8'));console.log(JSON.stringify(input.map(s=>{try{return c.audit(s)}catch(e){return {error:e.message}}})));"""
def audit(schemas):
    return json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(schemas).encode(),cwd=D))
rng=random.Random(42)
vals=[None,False,True,0,1,0.5,'','a','b',2,1.5,'other']
missing=object()
objs=[{k:v for k,v in zip(['a','b','extra'],vs) if v is not missing} for vs in itertools.product([missing,*vals],repeat=3)]
# extra only needs presence, so reduce reference space
objs=[{k:v for k,v in zip(['a','b','extra'],vs) if v is not missing} for vs in itertools.product([missing,*vals],[missing,*vals],[missing,None])]
ps=[{}, {'type':'integer'},{'type':'number'},{'type':'string'},{'type':'boolean'},{'type':'null'},{'const':0},{'enum':[False,0,'a']},{'const':'b'},{'type':'string','enum':['a',None]}]
def rule():
    return {'properties':{k:rng.choice(ps) for k in 'ab' if rng.random()<.7}, 'required':[k for k in 'ab' if rng.random()<.3], 'additionalProperties':rng.choice([True,False])}
schemas=[dict(rule(),oneOf=[rule() for _ in range(rng.randint(2,4))]) for i in range(250)]
for s,r in zip(schemas,audit(schemas)):
    root=Draft202012Validator({k:v for k,v in s.items() if k!='oneOf'});bs=[Draft202012Validator(b) for b in s['oneOf']]
    expected={tuple(i+1 for i,b in enumerate(bs) if b.is_valid(x)) for x in objs if root.is_valid(x)}
    actual={tuple(p['ids']) for p in r['patterns']}
    assert expected==actual,(s,expected,actual)
    for p in r['patterns']:
        assert root.is_valid(p['witness']) and tuple(i+1 for i,b in enumerate(bs) if b.is_valid(p['witness']))==tuple(p['ids'])
    assert sum(r['counts'].values())+r['excluded']==r['combinations']
print('250/250 independent jsonschema pattern/witness checks passed')
fixed=[{'oneOf':[{'required':['a']},{'required':['b']}]},{'oneOf':[{'properties':{'__proto__':{'const':1}},'required':['__proto__']},{}]},{'oneOf':[{'properties':{'a':{'type':'object'}}},{}]},{'oneOf':[{'$ref':'#'},{}]},{'oneOf':[{'properties':{'a':{'enum':[1,1]}}},{}]},{'oneOf':[{'required':[str(i) for i in range(13)]},{}]},{'oneOf':[{'properties':{str(i):{'type':'string'} for i in range(12)}},{}]},{'additionalProperties':False,'oneOf':[{'required':['a']},{'required':['b']}]},{'oneOf':[{'properties':{'a':{'const':False}}},{'properties':{'a':{'const':0}}}]}]
r=audit(fixed);assert r[0]['counts']=={'zero':1,'one':2,'multi':1};assert any('__proto__' in p['witness'] for p in r[1]['patterns']);assert all('error' in t for t in r[2:7]);assert r[7]['counts']['zero']==1;assert r[8]['counts']['one']==2
print('9/9 fixed checks passed')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True);errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((D/'index.html').read_text());assert '反例あり' in page.locator('#status').inner_text();assert 'card' in page.locator('#patterns').inner_text();page.screenshot(path=str(D/'desktop.png'),full_page=True)
    page.click('#fixed');assert '単独一致' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.click('#download')
    report=json.loads(pathlib.Path(d.value.path()).read_text());assert report['counts']['multi']==0 and report['counts']['zero']==0
    page.fill('#schema','{"oneOf":[{"$ref":"#"},{}]}');assert page.locator('#results').is_hidden();page.click('#run');assert 'unsupported keyword' in page.locator('#status').inner_text()
    page.fill('#schema',json.dumps({'oneOf':[{'title':'<img src=x onerror=alert(1)>'},{}]}));page.click('#run');assert page.locator('#branches img').count()==0
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(D/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests);b.close()
print('Chromium: sample/fix, JSON download, stale-result reset, unsupported keyword, literal HTML, mobile width, zero JS errors/HTTP requests passed')
