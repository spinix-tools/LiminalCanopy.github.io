"""Independent exact rational oracle + optional browser smoke test."""
import json, random, re, subprocess, pathlib
from fractions import Fraction as F
P=pathlib.Path(__file__).parent
html=(P/'index.html').read_text()
core=re.search(r'<script id="core">(.*?)</script>',html,re.S).group(1)
rng=random.Random(421)
cases=[['10000000000000000','1','-10000000000000000','0.1','0.2'],['0.1','0.2'],['0.1','0.2','-0.3'],['0.000000000001','0.000000000002','-0.000000000003'],['0.000000000001','-0.000000000001'],['999999999999999999','-999999999999999998'],['0.5','-0.25'],['1']*10000]
for _ in range(250):
    cases.append([str(rng.randrange(-10**17,10**17)) if rng.randrange(3)==0 else f'{rng.randrange(-10000,10000)/10**rng.randrange(1,5):.8f}' for _ in range(rng.randrange(1,40))])
js=core+"\nconst fs=require('fs');const c=JSON.parse(fs.readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>audit(a.join('\\n'),'0.000001'))));"
results=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for a,r in zip(cases,results):
    exact=sum(map(F,a)); xs=list(map(float,a)); parsed=sum(map(F,xs)); assert F(r['exact'])==exact and F(r['parsed'])==parsed and F(r['inputError'])==parsed-exact
    assert [(z['line'],F(z['error'])) for z in r['changed']]==[(i,F(x)-F(s)) for i,(x,s) in enumerate(zip(xs,a),1) if F(x)!=F(s)]
    vals=[]
    for order,t in zip([xs,xs[::-1],sorted(xs,key=abs),sorted(xs,key=abs,reverse=True)],r['totals']):
        v=0.0
        for x in order:v+=x
        v=F(v); vals.append(v); assert F(t['exactBinary'])==v and F(t['additionError'])==v-parsed and F(t['totalError'])==v-exact and t['within']==(abs(v-exact)<=F('0.000001'))
    assert F(r['spread'])==max(vals)-min(vals)
print(f'{len(cases)} datasets; {4*len(cases)} order results verified against fractions.Fraction')
js=core+"\nfor(const [a,b] of [['','0'],['1e2','0'],['1,2','0'],['1','-1'],['1234567890123456789','0'],['0.1234567890123','0'],['1\\n'.repeat(10001),'0']]){let ok=false;try{audit(a,b)}catch(e){ok=true}if(!ok)throw Error('accepted invalid input')}console.log('7 invalid cases rejected');"
print(subprocess.check_output(['node','-e',js],text=True).strip())
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errs=[]; req=[]; page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(html); assert page.locator('#tiles').inner_text().find('1.3')>=0
    assert page.locator('#orders .good').count()==1
    with page.expect_download() as d:page.click('#download')
    assert json.loads(pathlib.Path(d.value.path()).read_text())==results[0]
    page.click('#small'); assert page.locator('#orders .good').count()==4
    page.fill('#tol','0'); assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#orders .bad').count()==4
    page.fill('#values','bad');page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#message').inner_text()
    page.click('#sample');assert page.locator('#orders .good').count()==1
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errs and not req,(errs,req)
    browser.close()
print('Chromium set_content: sample, export, tolerance, invalidation, invalid input, reset, 390px width; no JS errors or HTTP requests')
