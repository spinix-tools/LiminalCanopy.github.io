from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1120,'height':900},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert page.locator('#rows tr').count()>0
    page.screenshot(path=str(Path(__file__).parent/'desktop.png'),full_page=True)
    page.locator('#rows tr').first.click(); assert page.locator('.cell.mark').count()>0
    with page.expect_download() as d: page.locator('#download').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['rows'] and report['a'][0]=='.....'
    with page.expect_download() as d: page.locator('#copy').click()
    assert Path(d.value.path()).read_text().startswith('old\tnew\tclue\n')
    page.locator('#nextGrid .cell').last.click(); assert not page.locator('#download').is_disabled()
    page.locator('#next').fill('bad'); assert page.locator('#download').is_disabled()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#sample').click(); page.locator('#clues').fill('A1 <img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#sample').click();page.locator('#filter').select_option('changed');assert page.locator('#rows tr').count()>0
    page.set_viewport_size({'width':390,'height':844});page.locator('#sample').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(Path(__file__).parent/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    print('Chromium set_content, edit, row highlight, 2 downloads, invalidation, invalid input, escaped HTML, filter, mobile, no errors/network: PASS')
    b.close()
