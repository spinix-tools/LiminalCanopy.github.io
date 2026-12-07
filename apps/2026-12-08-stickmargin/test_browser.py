from pathlib import Path
import json
from playwright.sync_api import sync_playwright, expect
import re
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#feasible').inner_text()=='0'
    assert page.locator('#minimum').inner_text()=='12%'
    assert page.locator('#maximum').inner_text()=='5%'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#goalI').fill('66')
    assert page.locator('#report').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#feasible').inner_text()=='1'
    assert page.locator('#verdict').inner_text()=='両立'
    page.locator('#radius').fill('12')
    assert page.locator('#suppression').inner_text()=='100.0%'
    assert page.locator('#retention').inner_text()=='33.3%'
    with page.expect_download() as d: page.locator('#save').click()
    j=json.loads(Path(d.value.path()).read_text()); assert j['selectedRadius']==12 and j['feasible']==[5]
    page.locator('#idle').fill('bad');page.locator('#run').click();assert page.locator('#report').is_hidden()
    page.locator('#sample').click();assert page.locator('#feasible').inner_text()=='0'
    # Synthetic API, not a physical controller.
    page.evaluate("Object.defineProperty(navigator,'getGamepads',{configurable:true,value:()=>[{connected:true,id:'mock',axes:[0.03,0.04]}]})")
    page.locator('#captureIdle').click();expect(page.locator("#captureStatus")).to_have_text(re.compile("点を記録"),timeout=7000)
    assert set(page.locator('#idle').input_value().splitlines())=={'0.03,0.04'}
    assert page.locator('#report').is_hidden()
    page.evaluate("Object.defineProperty(navigator,'getGamepads',{configurable:true,value:()=>[]})")
    page.locator('#captureIntent').click();assert '未検出' in page.locator('#captureStatus').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('PASS: HTML set_content, default conflict, edit/invalidate, feasible threshold, slider, JSON, bad input, reset, mocked capture, missing pad, mobile, no JS errors/HTTP requests')
    browser.close()
