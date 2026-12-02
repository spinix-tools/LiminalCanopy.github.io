from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#period').inner_text()=='10.4'
    assert page.locator('.item').count()==4
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    r=json.loads(Path(d.value.path()).read_text()); assert r['ok'] and len(r['rows'])==4
    with page.expect_download() as d: page.click('#svg')
    from xml.etree import ElementTree as ET
    root=ET.parse(d.value.path()).getroot(); assert len(root.findall('.//{http://www.w3.org/2000/svg}circle'))==8
    page.fill('#paths','<img src=x onerror=alert(1)>,120'); assert page.locator('#out').is_hidden()
    page.click('#run'); assert page.locator('.item').count()==1 and page.locator('.item img').count()==0
    page.fill('#paths','a,0');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#out').is_hidden()
    page.click('#sample');page.fill('#limit','0');page.click('#run');assert '超過' in page.locator('#verdict').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS Chromium: sample, JSON/SVG downloads, invalidation, invalid input, escaped labels, tolerance, 390px, 0 JS errors/HTTP requests')
