from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#body tr').count()==4
    assert page.locator('#body tr').nth(1).inner_text().count('要修正')==1
    assert '要修正' in page.locator('#body tr').nth(2).inner_text()
    assert '未計測' in page.locator('#body tr').nth(3).inner_text()
    for ident in ['json','tsv']:
        with page.expect_download() as d: page.locator('#'+ident).click()
        path=d.value.path()
        if ident=='json': assert json.loads(path.read_text())['panels'][1]['error']==100
        else: assert path.read_text().splitlines()[1].startswith('A\t')
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#rows').fill('invalid');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '9列' in page.locator('#error').inner_text()
    page.locator('#sample').click();assert page.locator('#body tr').count()==4
    page.locator('#rows').fill('\n'.join(f'P{i}\t100\t100\t1\t1\t100\t100\t10\t10' for i in range(100)))
    page.locator('#run').click();assert page.locator('#body tr').count()==100
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    print('Chromium: sample, downloads, invalidation, validation, 100 rows, mobile, 0 JS errors / external HTTP requests passed')
    b.close()
