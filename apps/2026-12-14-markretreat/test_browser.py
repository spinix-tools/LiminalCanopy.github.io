from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4 / 10' in page.locator('#summary').inner_text()
    assert '最少案 2 通り' in page.locator('#detail').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#next');assert '取り消し位置：3' in page.locator('#detail').inner_text()
    page.click('#apply');assert '最少取り消し 0 個' in page.locator('#detail').inner_text()
    page.click('#undo');assert '4 / 10' in page.locator('#summary').inner_text()
    page.get_by_role('button',name='行 3',exact=True).click();assert '取り消し位置：3' in page.locator('#detail').inner_text()
    assert page.locator('.must').count()==1
    page.click('#apply');assert '2 / 10' in page.locator('#summary').inner_text()
    page.get_by_role('button',name='3行3列 未確定',exact=True).click();assert '2 / 10' in page.locator('#summary').inner_text()
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['board'][2][2]==1 and len(data['results'])==10
    page.fill('#rh','30\n1');page.click('#load');assert '不正' in page.locator('#error').inner_text() or '20' in page.locator('#error').inner_text()
    page.fill('#rh','0\n0');page.fill('#ch','0\n0');page.click('#load');assert '0 / 4' in page.locator('#summary').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: UI/sample/candidate/apply/undo/cell/JSON/invalid/new grid/mobile; JS errors=0, HTTP requests=0')
    b.close()
