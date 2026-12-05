from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics').inner_text().find('30 mm')>=0
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#c1_2_0').fill('3')
    assert '25 mm' in page.locator('#metrics').inner_text()
    page.locator('#c1_2_1').fill('1')
    assert '30 mm' in page.locator('#metrics').inner_text()
    page.locator('#minimum').fill('4')
    assert 'なし' in page.locator('#metrics').inner_text()
    page.locator('#minimum').fill('0')
    assert page.locator('#save').is_disabled()
    page.locator('#sample').click()
    with page.expect_download() as dl: page.locator('#save').click()
    path=dl.value.path(); data=json.loads(Path(path).read_text());assert data['assessment']['smallestConfirmedMm']==30
    page.locator('#apply').click(); assert 'なし' in page.locator('#metrics').inner_text()
    page.locator('#load').set_input_files({'name':'result.json','mimeType':'application/json','buffer':json.dumps(data).encode()})
    page.wait_for_function("document.querySelector('#metrics').textContent.includes('30 mm')")
    with page.expect_download() as dl: page.locator('#csv').click()
    assert '25,' in Path(dl.value.path()).read_text(encoding='utf-8-sig')
    page.locator('#sizes').fill(','.join(str(i+1) for i in range(12)))
    page.locator('#conditions').fill('\n'.join(f'Condition {i}' for i in range(12)))
    page.locator('#apply').click(); assert page.locator('#matrix input').count()==288
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print('PASS: set_content, sample, counts, threshold, invalid, JSON roundtrip, CSV, 12x12, mobile, no HTTP or JS errors')
