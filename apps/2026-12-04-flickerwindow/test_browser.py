import json
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1050},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0 / 1801' in page.locator('#metrics').inner_text()
    assert '270.0°' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.fill('#threshold','10'); assert page.locator('#output').is_hidden()
    page.click('#run'); assert '許容内：' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.click('#save')
    result=json.loads(Path(d.value.path()).read_text()); assert result['best']['pass'] and len(result['rows'])==1801
    page.fill('#sources','pwm,240,50,0'); page.click('#run'); assert '許容内：' in page.locator('#summary').inner_text()
    page.fill('#sources','pwm,240,0,0'); page.click('#run'); assert page.locator('#output').is_hidden() and '範囲外' in page.locator('#message').inner_text()
    page.click('#reset'); assert '0 / 1801' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    b.close()
print('Chromium: sample, threshold, PWM, invalid input, stale invalidation, actual JSON download, reset, 390px; 0 JS errors / external HTTP requests')
