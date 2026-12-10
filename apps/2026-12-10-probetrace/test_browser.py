from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':920},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    # Load locally; if file navigation is blocked, inline the exact core for testing.
    html=(root/'index.html').read_text().replace('<script src="core.js"></script>','<script>'+(root/'core.js').read_text()+'</script>')
    page.set_content(html)
    assert page.locator('#chosen').inner_text()=='4'
    assert page.locator('#detect').inner_text()=='5/7'
    assert page.locator('#matches').inner_text().startswith('適合候補 8 件')
    values=page.evaluate('ProbeTrace.solve(ProbeTrace.sample).selected.map(t=>String(ProbeTrace.solve(ProbeTrace.sample).signatures[0][t]))')
    for i,v in enumerate(values): page.locator('#tests select').nth(i).select_option(v)
    assert page.locator('#matches').inner_text().startswith('適合候補 3 件')
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['candidates']==[0,4,7]
    page.locator('#cols').fill('1'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '範囲外' in page.locator('#error').inner_text()
    page.locator('#sample').click(); assert page.locator('#result').is_visible()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium rendered HTML + inline core; sample, filtering, JSON, stale result, invalid input, mobile width; no page errors or HTTP requests')
