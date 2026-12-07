from pathlib import Path
from playwright.sync_api import sync_playwright
import xml.etree.ElementTree as ET
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '両端が円外の危険辺' in page.locator('#stats').inner_text()
    assert page.locator('#stats .metric').all_inner_texts()==['0','1','3','2']
    with page.expect_download() as d: page.click('#save')
    root=ET.parse(d.value.path()).getroot(); ns={'g':'http://www.topografix.com/GPX/1/1'}
    assert [len(s) for s in root.findall('.//g:trkseg',ns)]==[2,3]
    page.fill('#rad','20000'); assert page.locator('#save').is_disabled(); page.click('#run'); assert page.locator('#save').is_disabled()
    page.fill('#src','<!DOCTYPE gpx><gpx/>');page.click('#run');assert 'DOCTYPE' in page.locator('#status').inner_text()
    page.click('#sample');assert not page.locator('#save').is_disabled()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, download, invalidation, all removed, DOCTYPE, reset, mobile, no errors/HTTP passed')
