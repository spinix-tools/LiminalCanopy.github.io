from pathlib import Path
import tempfile, zipfile, json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    a,b=Path(d)/'a.zip',Path(d)/'b.zip'
    with zipfile.ZipFile(a,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('ui/ロゴ.png',b'a');z.writestr('ui/theme.css',b'a')
    with zipfile.ZipFile(b,'w') as z:z.writestr('ui/theme.css',b'b')
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':960},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '全希望を満たす順序あり' in page.locator('#result').inner_text()
    assert page.locator('#stats b').all_inner_texts()==['3','2','0']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.get_by_label('ui/labels.txt の希望提供元').select_option('C')
    assert '全希望を満たす順序はありません' in page.locator('#result').inner_text()
    assert page.locator('#apply').is_disabled()
    page.get_by_label('ui/labels.txt の希望提供元').select_option('B')
    page.locator('#apply').click();assert page.locator('#stats b').all_inner_texts()==['3','0','0']
    page.locator('#files').set_input_files([str(a),str(b)])
    page.wait_for_function("document.querySelector('#status').textContent.includes('読み込みました')")
    assert page.locator('#stats b').all_inner_texts()==['1','0','0']
    page.get_by_label('ui/theme.css の希望提供元').select_option('A')
    page.locator('#apply').click()
    with page.expect_download() as download:page.locator('#save').click()
    obj=json.loads(Path(download.value.path()).read_text());assert obj['order']==['B','A'] and obj['groups'][0]['currentWinner']=='A'
    bad=Path(d)/'bad.zip';bad.write_bytes(b'not a zip')
    page.locator('#files').set_input_files([str(a),str(bad)])
    page.wait_for_function("document.querySelector('#status').textContent.includes('読み込み失敗')")
    assert page.locator('#save').is_disabled() and page.locator('#apply').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, cycle, apply, real ZIP import, JSON download, bad ZIP, reset, mobile, zero errors/HTTP passed')
