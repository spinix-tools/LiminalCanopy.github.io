from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
from io import StringIO
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '順位逆転あり' in page.locator('#rank').inner_text()
    assert page.locator('#ea').inner_text()=='2.7227'
    assert page.locator('#eb').inner_text()=='2.0416'
    assert page.locator('#gt').inner_text()=='60.35%'
    page.locator('#depth').fill('18')
    assert page.locator('#ea').inner_text()=='3.0000'
    assert page.locator('#eb').inner_text()=='4.7500'
    with page.expect_download() as event:page.locator('#save').click()
    rows=list(csv.DictReader(StringIO(Path(event.value.path()).read_text())))
    assert len(rows)==18 and rows[0]['rank']=='tie' and rows[9]['rank']=='B'
    assert abs(sum(float(rows[4][k]) for k in ('p_A_gt','p_equal','p_B_gt'))-1)<1e-12
    page.locator('#a').fill('-1')
    assert page.locator('#result').is_hidden()
    page.locator('#run').click()
    assert page.locator('#error').inner_text()
    page.locator('#equal').click()
    assert '逆転なし' in page.locator('#rank').inner_text()
    page.locator('#a').fill(' '.join(['2']*50));page.locator('#b').fill(' '.join(['2']*50));page.locator('#run').click()
    assert page.locator('#depth').get_attribute('max')=='100'
    page.locator('#depth').fill('100');assert page.locator('#eq').inner_text()=='100.00%'
    page.locator('#sample').click()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.set_viewport_size({'width':1100,'height':900});page.screenshot(path=str(root/'desktop.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium HTML injection, slider, CSV, invalidation, invalid input, equal/max examples, responsive layout, zero JS errors/HTTP requests: PASS')
