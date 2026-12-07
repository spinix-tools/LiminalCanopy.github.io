from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1150,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1 / 5' in page.locator('#summary').inner_text()
    assert page.locator('tr.chosen').inner_text().startswith('下')
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#clear').click();assert '2 / 5' in page.locator('#summary').inner_text()
    page.locator('#cue').fill('0 0');assert page.locator('#export').is_disabled();assert page.locator('#rows tr').count()==0
    page.locator('#reset').click();assert '1 / 5' in page.locator('#summary').inner_text()
    page.locator('#rows tr').first.locator('button').click();assert '余裕不足' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['selected']=='直接' and len(report['routes'])==5
    page.locator('#reset').click()
    # SVG placement uses screen transforms and a real click.
    page.locator("#board").scroll_into_view_if_needed()
    point=page.locator('#board').evaluate("s=>{const p=s.createSVGPoint();p.x=300;p.y=800;const q=p.matrixTransform(s.getScreenCTM());return [q.x,q.y]}")
    page.mouse.click(*point);assert all(abs(float(a)-b)<4 for a,b in zip(page.locator('#cue').input_value().split(),[300,800]))
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not external,external
    browser.close()
    print('Chromium: inline HTML, sample, clear/reset, invalidation, route, JSON download, real SVG click, 390px width; 0 JS exceptions, 0 HTTP requests')
