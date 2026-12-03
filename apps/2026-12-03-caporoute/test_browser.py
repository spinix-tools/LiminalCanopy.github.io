from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1100},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.stat strong').all_text_contents()==['12 → 4','3 → 0','0 → 4']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#songs').fill('Song X | A D E | 2\nSong Y | G C D | 0')
    assert page.locator('#output').inner_text()==''
    page.locator('#run').click()
    assert 'カポ 2' in page.locator('.song').nth(0).inner_text() and 'カポ 0' in page.locator('.song').nth(1).inner_text()
    with page.expect_download() as event: page.get_by_role('button',name='JSON保存').click()
    data=json.loads(Path(event.value.path()).read_text()); assert [x['capo'] for x in data['songs']]==[2,0]
    page.locator('#songs').fill('Bad | H');page.locator('#run').click();assert '未対応コード' in page.locator('#error').inner_text()
    page.get_by_role('button',name='サンプルに戻す').click()
    page.locator('#songs').fill('<img src=x onerror=alert(1)> | C');page.locator('#run').click();assert page.locator('.song img').count()==0
    page.get_by_role('button',name='サンプルに戻す').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML content, sample, lock, invalidation, JSON, invalid input, text rendering, mobile width, no JS errors or HTTP requests')
