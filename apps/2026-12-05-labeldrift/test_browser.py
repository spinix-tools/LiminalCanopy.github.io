from pathlib import Path
from playwright.sync_api import sync_playwright
import json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '倍率＋位置' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    for button,tag,count in [('blank','path',5),('proof','path',5),('outline','rect',12)]:
        with page.expect_download() as d: page.click('#'+button)
        svg=ET.parse(d.value.path()).getroot(); assert svg.attrib['width']=='210mm'
        assert len(svg.findall('.//{http://www.w3.org/2000/svg}'+tag))==count
    with page.expect_download() as d: page.click('#report')
    assert json.loads(Path(d.value.path()).read_text())['ok']
    page.fill('#x4','110'); assert page.locator('#proof').is_disabled(); page.click('#run'); assert '保留' in page.locator('#status').inner_text(); assert page.locator('#outline').is_disabled()
    page.click('#sample'); page.fill('#px','1'); assert page.locator('#outline').is_disabled(); page.fill('#px','90'); assert not page.locator('#outline').is_disabled()
    page.select_option('#paper','Letter'); assert page.locator('#report').is_disabled(); page.click('#run'); assert '入力' in page.locator('#status').inner_text(); page.click('#sample')
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium sample, SVG/JSON downloads, residual rejection, invalidation, grid validation, Letter, 390px, no JS errors or HTTP requests')
