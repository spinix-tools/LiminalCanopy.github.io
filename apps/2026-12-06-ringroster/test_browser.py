from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    html=(root/'index.html').read_text().replace('<script src="core.js"></script>','<script>\n'+(root/'core.js').read_text()+'</script>')
    assert html==(root/'standalone.html').read_text() if (root/'standalone.html').exists() else True
    page.set_content(html)
    assert page.locator('.stat b').all_text_contents()==['3/3','2/3','3']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['count']==3 and data['plan'][0]['filter']=='F2'
    page.locator('#rings').fill('52,67\n58,62\n62,72');assert page.locator('#save').is_disabled()
    page.locator('#calc').click();assert page.locator('.stat b').first.inner_text()=='2/3'
    page.locator('#rings').fill('77,52');page.locator('#calc').click();assert '小径' in page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();assert page.locator('.stat b').first.inner_text()=='3/3'
    page.locator('#cams').fill('<img src=x onerror=alert(1)>,52,ND8,1');page.locator('#calc').click();assert page.locator('#result img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: Chromium inline HTML, sample, download JSON, edit/invalidate, insufficient stock, invalid input, reset, HTML escaping, 390px, no page errors or HTTP requests')
