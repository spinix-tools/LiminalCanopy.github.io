from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    html=Path(__file__).with_name('index.html').read_text()
    page.set_content(html)
    assert page.locator('.metric b').all_text_contents()==['8件','3件','1件']
    assert page.locator('.pending').inner_text().find('5（実測ではない）')>=0
    page.get_by_label('品目4 発送',exact=True).fill('5')
    assert page.locator('.metric b').all_text_contents()==['9件','3件','0件']
    page.get_by_label('品目1 予定搬入',exact=True).fill('-1')
    assert page.locator('#save').is_disabled() and page.locator('#results').inner_text()==''
    page.get_by_label('品目1 予定搬入',exact=True).fill('50')
    with page.expect_download() as d: page.locator('#save').click()
    payload=json.loads(Path(d.value.path()).read_text())
    assert payload['rows'][3]['ship']==5 and payload['audit'][0]['checks'][0]['delta']==2
    page.locator('#add').click(); assert page.locator('.item').count()==5
    page.locator('.item').last.get_by_text('削除').click(); assert page.locator('.item').count()==4
    page.locator('#sample').click()
    page.locator('#file').set_input_files({'name':'saved.json','mimeType':'application/json','buffer':json.dumps(payload).encode()})
    assert page.get_by_label('品目4 発送',exact=True).input_value()=='5'
    page.get_by_label('品目1 品目名',exact=True).fill('<img src=x onerror=alert(1)>')
    assert page.locator('#results img').count()==0
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, unknown, validation, download/import, add/delete, safe text, 390px, no JS errors / HTTP requests PASS')
