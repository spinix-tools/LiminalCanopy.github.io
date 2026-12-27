from pathlib import Path
from playwright.sync_api import sync_playwright
import json, itertools, random
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '移動候補 1 件' in page.locator('#summary').inner_text()
    assert page.locator('tr.move').count()==1 and '第三章' in page.locator('tr.move').inner_text()
    assert page.locator('#missing').inner_text()=='/EPUB/text/d.xhtml'
    # Exhaustive reference enumerates all retained subsequences for random sequences.
    rng=random.Random(81); cases=[]
    for _ in range(200):
        seq=[rng.randrange(1,5) for _ in range(rng.randrange(1,10))]
        best=max(len(s) for k in range(len(seq)+1) for s in itertools.combinations(seq,k) if list(s)==sorted(s))
        cases.append([seq,len(seq)-best])
    assert page.evaluate('cases=>cases.every(([seq,want])=>audit("EPUB/package.opf",opSample,navSample.replace(/<ol>.*<\\/ol>/,"<ol>"+seq.map(v=>`<li><a href="text/${"abcd"[v-1]}.xhtml">${v}</a></li>`).join("")+"</ol>")).moveCount===want)',cases)
    assert page.evaluate('''()=>{const r=audit('EPUB/package.opf',opSample,navSample.replace('text/c.xhtml','text/../text/c.xhtml'));return r.rows[0].index===3}''')
    assert page.evaluate('''()=>{const r=audit('EPUB/package.opf',opSample,navSample.replace('text/c.xhtml','https://other.test/c'));return r.rows[0].status==='unsupported'}''')
    assert page.evaluate('''()=>{const r=audit('EPUB/package.opf',opSample,navSample.replace('text/c.xhtml','text/x.xhtml'));return r.rows[0].status==='outside spine'}''')
    assert page.evaluate('''()=>{const r=audit('EPUB/package.opf',opSample.replace('idref="d"','idref="d" linear="no"'),navSample);return r.missing.length===0}''')
    assert page.evaluate('''()=>{try{audit('EPUB/package.opf',opSample, '<!DOCTYPE html SYSTEM "https://other.test/dtd"><html/>');return false}catch(e){return true}}''')
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['moveCount']==1 and len(data['rows'])==4
    page.locator('#nav').fill('<bad>'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert 'XML構文エラー' in page.locator('#status').inner_text()
    page.locator('#sample').click(); assert page.locator('#save').is_enabled()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not network,(errors,network)
    print('PASS: 200 independent subsequence comparisons; sample, path normalization, unsupported/external, outside spine, nonlinear, DTD rejection, JSON export, invalidation, malformed XML, reset, 390px, no exceptions/HTTP requests')
    browser.close()
