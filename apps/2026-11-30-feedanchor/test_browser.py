from pathlib import Path
import json
from playwright.sync_api import sync_playwright

BASE=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page( viewport={'width':1200,'height':900}, accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((BASE/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#summary b').all_text_contents()==['0','1','2','2','0','0']
    assert 'new-2 (URL + title+date)' in page.locator('#rows').inner_text()
    page.select_option('#from','new-2');page.select_option('#to','ep-2');page.click('#pair')
    assert 'new-2 → ep-2' in page.locator('#pairs').inner_text()
    page.click('#pair');assert '一対一' in page.locator('#status').inner_text()
    with page.expect_download() as dl:page.click('#download')
    data=json.loads(Path(dl.value.path()).read_text())
    assert data['restore']==[{'from':'new-2','to':'ep-2','confirmation':'manual'}]
    page.click('#reset');assert '復元指示なし' in page.locator('#pairs').inner_text()
    page.fill('#new','invalid');assert page.locator('#result').is_hidden();page.click('#run');assert 'RSS 2.0' in page.locator('#status').inner_text()
    page.click('#sample')
    # Core tests in real DOM; deterministic shuffle/reference multiset checks.
    result=page.evaluate('''()=>{const ok=(x,m)=>{if(!x)throw Error(m)};const item=(guid,title='T',date='D',url='U')=>({guid,title,date,url,i:1});const wrap=s=>'<rss version="2.0"><channel>'+s+'</channel></rss>';let n=0;const test=(f)=>{f();n++};
    test(()=>ok(parse(wrap('<item><guid>A&amp;B</guid></item>'))[0].guid==='A&B','entity'));
    test(()=>ok(parse(wrap('<item><guid> A </guid></item>'))[0].guid===' A ','whitespace'));
    test(()=>ok(audit([item('A')],[item('a')]).missing.length===1,'case'));
    test(()=>ok(audit([item('a')],[item('a'),item('a')]).blocked,'duplicate'));
    test(()=>ok(audit([item('')],[]).blocked,'empty'));
    test(()=>ok(audit([item('a')],[item('a','new')]).rows[0].kind==='metadata','metadata'));
    test(()=>ok(audit([item('a')],[item('b'),item('c')]).rows.find(x=>x.kind==='missing').candidates.length===2,'ambiguity'));
    test(()=>ok(audit([item('a','','','')],[item('b','','','')]).rows.find(x=>x.kind==='missing').candidates.length===0,'empty evidence'));
    test(()=>{let fail=false;try{addPair(audit([item('')],[item('b')]),[],'b','a')}catch{fail=true}ok(fail,'blocked pair')});
    for(const s of ['<!DOCTYPE rss><rss/>','<rss version="2.0"><channel/><channel/></rss>',wrap('<item><guid>A</guid><guid>B</guid></item>'),wrap('<item><guid><x/></guid></item>'),wrap('<item/>'.repeat(301)),'x'.repeat(2000001)])test(()=>{let fail=false;try{parse(s)}catch{fail=true}ok(fail,'invalid input')});
    test(()=>ok(parse(wrap('<item/>'.repeat(300))).length===300,'cap'));
    let seed=123;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};for(let k=0;k<200;k++){const a=Array.from({length:20},(_,i)=>i).filter(()=>rand()<.5).map(i=>item('g'+i));const b=Array.from({length:20},(_,i)=>i).filter(()=>rand()<.5).map(i=>item('g'+i)).reverse();const r=audit(a,b);ok(r.missing.length===a.filter(x=>!b.some(y=>x.guid===y.guid)).length,'missing');ok(r.added.length===b.filter(x=>!a.some(y=>x.guid===y.guid)).length,'added');ok(r.rows.filter(x=>x.kind==='same').length===a.filter(x=>b.some(y=>x.guid===y.guid)).length,'same')};return {fixed:n,generated:200}}''')
    xml='<rss version="2.0"><channel><item><guid>safe</guid><title><![CDATA[<img src="https://example.invalid/x" onerror="alert(1)">]]></title></item></channel></rss>'
    page.set_input_files('#oldfile',{'name':'old.xml','mimeType':'text/xml','buffer':xml.encode()})
    page.set_input_files('#newfile',{'name':'new.xml','mimeType':'text/xml','buffer':xml.encode()})
    page.wait_for_function("!document.getElementById('run').disabled")
    page.click('#run');assert page.locator('#summary b').all_text_contents()==['1','0','0','0','0','0'];assert page.locator('#rows img').count()==0
    page.click('#sample');page.screenshot(path=str(BASE/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(BASE/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    print(result, 'UI, download, two file uploads, inert XML, 390px, zero HTTP and JS errors: PASS')
    browser.close()
