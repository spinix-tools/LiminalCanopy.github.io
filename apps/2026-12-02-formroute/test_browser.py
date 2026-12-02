from pathlib import Path
import json, random
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    result=page.evaluate('report')
    assert [k['status'] for k in result['diff']['keys']]==['same','changed','lost','same','changed']
    assert result['before']==[['item','sample'],['tag','red'],['tag','blue'],['mode','draft'],['note',''],['intent','save']]
    assert result['after']==[['item','sample'],['tag','blue'],['note',''],['intent','publish']]
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    rng=random.Random(10)
    for i in range(200):
        rows=[[rng.choice(['text','hidden','checkbox','submit']),rng.choice(['a','b','日本語','']),rng.choice(['','a b','+&','雪']),rng.choice([True,False]),rng.choice([True,False])] for _ in range(rng.randint(0,15))]
        choices=[None]+[j+1 for j,r in enumerate(rows) if r[0]=='submit' and not r[3]]
        submit=rng.choice(choices)
        expected=[[name,value] for j,(kind,name,value,disabled,checked) in enumerate(rows) if name and not disabled and (kind!='checkbox' or checked) and (kind!='submit' or j+1==submit)]
        assert page.evaluate('s=>nativeEntries(s)',{'rows':rows,'submit':submit})==expected
    assert page.evaluate('nativeEntries({submit:null,rows:[["radio","r","a",false,true],["radio","r","b",false,true]]})')==[['r','b']]
    assert page.evaluate('compare([["a","1"],["b","2"]],[["b","2"],["a","1"]]).orderChanged')
    assert page.evaluate('compare([["a","1"],["a","2"]],[["a","2"],["a","1"]]).keys[0].status')=='changed'
    assert page.evaluate('nativeEntries({submit:null,rows:[["text","__proto__","x"],["text","a","<script>bad</script>"]]})')==[['__proto__','x'],['a','<script>bad</script>']]
    for bad in [{}, {'submit':1,'rows':[['text','a','b']]},{'submit':1,'rows':[['submit','x','y',True]]},{'submit':None,'rows':[['file','x','y']]},{'submit':None,'rows':[['text','x',3]]}]:
        assert page.evaluate('s=>{try{nativeEntries(s);return false}catch{return true}}',bad)
    page.locator('#before').fill('invalid');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '入力エラー' in page.locator('#out').inner_text()
    page.locator('#sample').click();page.locator('#swap').click();assert page.evaluate('report.before')==result['after'];page.locator('#sample').click()
    with page.expect_download() as d:page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())==result
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close();print('PASS: 200 independent expected-entry cases; sample, radio, order, special keys, 5 invalid cases, swap, JSON download, mobile, no JS errors or HTTP requests')
