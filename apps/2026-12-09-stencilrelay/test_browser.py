from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '100.0%' in page.locator('#status').inner_text()
    assert page.locator('#stats strong').all_text_contents()==['62','59','3','0']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#saveJSON').click()
    j=json.loads(Path(d.value.path()).read_text()); assert j['patch']==3 and j['missing']==0
    for id in ['saveA','saveB']:
        with page.expect_download() as d: page.locator('#'+id).click()
        assert 'width="66mm"' in Path(d.value.path()).read_text()
    page.locator('#targetView').click(position={'x':40,'y':40}); assert page.locator('#saveJSON').is_disabled()
    page.locator('#calc').click(); assert page.locator('#saveJSON').is_enabled()
    page.locator('#target').fill('bad'); page.locator('#calc').click(); assert page.locator('#error').inner_text() and page.locator('#saveJSON').is_disabled()
    page.locator('#reset').click(); assert not page.locator('#error').inner_text()
    page.locator('#first').fill('\n'.join('.'*23 for _ in range(11))); page.locator('#calc').click(); assert page.locator('#stats strong').all_text_contents()==['62','0','59','3']
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, SVG/JSON downloads, click edit, invalid/reset/manual, 390px, no external HTTP/JS errors')
