from pathlib import Path
import json, random
from playwright.sync_api import sync_playwright
rng = random.Random(271226)
batches=[]
for _ in range(200):
    rows=[]
    for i in range(rng.randint(1,35)):
        family=rng.choice(['margin','padding'])
        edge=rng.choice(['top','right','bottom','left','block-start','block-end','inline-start','inline-end'])
        value=rng.randint(-100 if family=='margin' else 0,100)
        rows.append(f'{family}-{edge}: {value}px'+(' !important' if rng.randrange(3)==0 else '')+';')
    batches.append('\n'.join(rows))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errs=[];net=[]
    page.on('pageerror',lambda e:errs.append(str(e)))
    page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#summary').inner_text()=='6条件 / 48辺 · 物理・論理の競合 8 · 値が異なる競合 7'
    count=page.evaluate('''batches=>{let count=0;for(const lines of batches){const data=audit(lines);for(const c of data.cases){const host=document.createElement('div');document.body.append(host);const sh=host.attachShadow({mode:'open'}),st=document.createElement('style'),p=document.createElement('div');st.textContent='div {writing-mode:'+c.mode+';direction:'+c.dir+';'+lines+'}';sh.append(st,p);const css=getComputedStyle(p);for(const s of c.sides){const v=css.getPropertyValue(s.family+'-'+s.edge);if(v!==(s.winner?s.winner.value:0)+'px')throw Error(JSON.stringify({lines,c,s,v}));count++;}host.remove();}}return count;}''',batches)
    assert count==9600
    assert page.evaluate('''()=>['margin: 1px','padding-left: -1px','margin-top: 1em','margin-top: url(x)','', 'margin-top: 1.5px'].every(s=>{try{audit(s);return false}catch{return true}})''')
    assert page.evaluate('''()=>audit(Array(200).fill('margin-left: 1px').join('\\n')).rows.length''')==200
    assert page.evaluate('''()=>{try{audit(Array(201).fill('margin-left: 1px').join('\\n'));return false}catch{return true}}''')
    assert page.locator('#out article').count()==6
    with page.expect_download() as d:page.locator('#save').click()
    assert len(json.loads(Path(d.value.path()).read_text())['cases'])==6
    page.locator('#only').check();assert page.locator('#out tr.hit').count()==8
    page.locator('#rules').fill('bad');assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#status').inner_text();page.locator('#sample').click();assert page.locator('#out article').count()==6
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs and not net
    print('PASS: 9600 native Chromium computed-value comparisons, 6 invalid inputs, 200/201 boundary, UI/download/filter/reset, 390px, zero JS errors or HTTP requests')
    b.close()
