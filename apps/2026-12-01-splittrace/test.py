from pathlib import Path
import json, subprocess, random, math
from scipy.stats import binomtest
from statsmodels.stats.multitest import multipletests
from playwright.sync_api import sync_playwright
BASE=Path(__file__).resolve().parent
html=(BASE/'index.html').read_text()
core=html.split('<script id="core">')[1].split('</script>')[0]
rng=random.Random(2718)
cases=[[0,1,.5],[1,1,.5],[0,100,.5],[200000,200000,.001],[100000,200000,.5],[580,1000,.5]]
for i in range(600):
    n=rng.randint(1,5000); p=rng.choice([.001,.01,.1,.2,.33,.5,.67,.8,.9,.99,.999]); k=rng.choice([rng.randint(0,n),min(n,max(0,round(n*p+rng.gauss(0,math.sqrt(n*p*(1-p))*5))))]); cases.append([k,n,p])
code=core+'\nconst cases='+json.dumps(cases)+';console.log(JSON.stringify({values:cases.map(c=>SplitTrace.binom(...c)),sample:SplitTrace.audit("Mobile,580,420\\nDesktop,420,580\\nTablet,500,500",.5,.0005),holm:SplitTrace.holm([.001,.05,.02,.001,1].map(Math.log)).map(Math.exp),invalid:["x,0,0","x,-1,2","x,1,2\\nx,2,3","x,200001,0","x,1.2,3"].map(s=>{try{SplitTrace.parse(s);return false}catch{return true}})}));'
result=json.loads(subprocess.check_output(['node','-e',code],text=True)); checked=0
for (k,n,p),lp in zip(cases,result['values']):
    ref=binomtest(k,n,p).pvalue
    if ref>1e-280: assert abs(math.log(ref)-lp)<2e-6,(k,n,p,ref,lp)
    else: assert lp<math.log(1e-280),(k,n,p,lp)
    checked+=1
assert all(abs(a-b)<1e-14 for a,b in zip(result['holm'],multipletests([.001,.05,.02,.001,1],method='holm')[1]))
assert all(result['invalid']); sample=result['sample'];assert sample['hidden'] and sample['cancellation']==1 and sum(r['flag'] for r in sample['rows'])==2
print(f'SciPy {checked}/{len(cases)}; Holm 5/5; invalid 5/5; sample OK')
print(json.dumps(sample,ensure_ascii=False))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1200,'height':850},accept_downloads=True)
    errors=[]; requests=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(html);assert page.locator('#rows tr').count()==4;assert '区分に警告' in page.locator('#status').inner_text();page.screenshot(path=str(BASE/'desktop.png'),full_page=True)
    page.locator('#only').check();assert page.locator('#rows tr').count()==2
    with page.expect_download() as d: page.locator('#save').click()
    saved=json.loads(Path(d.value.path()).read_text());assert saved==sample
    page.locator('#data').fill('bad,0,0');assert page.locator('#result').is_hidden();page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#data').fill('<img src=x onerror=alert(1)>,1,2');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#example').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(BASE/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests);b.close()
print('Chromium: sample/filter/download/invalidation/invalid/HTML literal/390px pass; HTTP=0; page errors=0')
