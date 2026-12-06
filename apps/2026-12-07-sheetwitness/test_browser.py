from pathlib import Path
from playwright.sync_api import sync_playwright
import json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1100},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert 'アフィン' in page.locator('.choice').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#json').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['selected']=='affine';print('Sample:',report['baseline'],[(x['kind'],x['max']) for x in report['models']])
    for bid in ['base','corrected']:
        with page.expect_download() as d: page.locator('#'+bid).click()
        svg=ET.parse(d.value.path()).getroot();assert svg.attrib['width']=='210mm';assert len(svg.findall('.//{http://www.w3.org/2000/svg}path'))==5
    page.locator('#b4x').fill('9');assert page.locator('#corrected').is_disabled();page.locator('#run').click();assert 'なし' in page.locator('.choice').inner_text();assert page.locator('#corrected').is_disabled();assert page.locator('#json').is_enabled()
    page.locator('#clear').click();page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#json').is_disabled()
    page.locator('#paper').select_option('letter');page.locator('#sample').click();assert page.locator('#corrected').is_enabled()
    with page.expect_download() as d: page.locator('#base').click()
    assert ET.parse(d.value.path()).getroot().attrib['width']=='215.9mm'
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium set_content, UI, downloads, invalidation, refusal, Letter, mobile; no page errors or HTTP requests: PASS')
