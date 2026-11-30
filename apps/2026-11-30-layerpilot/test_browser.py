from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '全6順序中、目標達成 2 件' in page.locator('#summary').inner_text()
    assert page.locator('#metrics strong').all_text_contents()==['3','1','2']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#plans button').first.click()
    assert page.locator('#metrics strong').all_text_contents()==['1','0','0']
    with page.expect_download() as dl:page.locator('#save').click()
    r=json.loads(Path(dl.value.path()).read_text());assert r['current']['miss']==0 and r['current']['collateral']==0
    page.locator('#only').check();assert page.locator('#diff tr').count()==1
    page.locator('#after').fill('base,base');assert page.locator('#output').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#sample').click()
    # Independent browser cascade oracle: valid flat CSS, unique RGB values, one matching element.
    n=page.evaluate('''()=>{let seed=90210;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};let count=0;const layers=['alpha','beta','gamma'];const host=document.createElement('div');host.id='oracle';host.className='probe';document.body.append(host);const style=document.createElement('style');document.head.append(style);try{for(let k=0;k<50;k++){const rows=Array.from({length:8},(_,i)=>{const layer=[...layers,'-'][rand(4)],important=!!rand(2),a=rand(3),b=rand(3),c=rand(2);return {key:'x',layer,important,spec:[a,b,c],value:'rgb('+ (i+1)+', 0, 0)',line:i+1,selector:(c?'div':'*')+'#oracle'.repeat(a)+'.probe'.repeat(b)+':where(#oracle)'}});for(const order of perms(layers)){style.textContent='@layer '+order.join(',')+';'+rows.map(r=>{const css=r.selector+'{color:'+r.value+(r.important?' !important':'')+'}';return r.layer==='-'?css:'@layer '+r.layer+'{'+css+'}'}).join('');const actual=getComputedStyle(host).color,expected=winners(new Map([['x',rows]]),order).get('x').value;if(actual!==expected)throw Error(actual+' vs '+expected);count++}}}finally{style.remove();host.remove()}return count}''')
    assert n==300
    page.locator('#rules').fill('<img src=x onerror=alert(1)> | base | normal | 0,0,0 | <script>bad</script>');page.locator('#goals').fill('');page.locator('#run').click();assert page.locator('#diff img,#diff script').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('Browser: 300 native cascade comparisons + UI, download, input validation, literal rendering, 390px, no JS errors or HTTP requests passed')
