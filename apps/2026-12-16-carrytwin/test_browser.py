from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#shown').inner_text()=='12'
    assert page.locator('#pool').inner_text()=='360'
    assert page.locator('.problem').count()==24
    first=page.locator('.problem input').first
    first.fill(first.get_attribute('data-answer'))
    page.locator('#check').click(); assert page.locator('#score').inner_text().startswith('1 / 24')
    page.locator('#reveal').click(); assert page.locator('.key').first.is_visible()
    assert page.locator('.problem').nth(1).locator('.hit').count()==3
    with page.expect_download() as d: page.locator('#csv').click()
    with open(d.value.path()) as f: rows=list(csv.DictReader(f))
    assert len(rows)==12 and rows[0]['short_answer']=='7684'
    page.screenshot(path=str(p/'desktop.png'))
    page.locator('#width').select_option('3'); assert page.locator('#csv').is_disabled()
    page.locator('#sign').select_option('-1'); page.locator('#form button[type=submit]').click()
    assert page.locator('.problem').count()==24
    page.locator('#count').fill('60'); page.locator('#form button[type=submit]').click()
    assert page.locator('#shown').inner_text()=='60'
    assert page.locator('#pool').inner_text()=='360'
    page.locator('#width').select_option('4'); page.locator('#long').select_option('1'); page.locator('#form button[type=submit]').click()
    assert page.locator('#csv').is_disabled() and 'Invalid' in page.locator('#message').inner_text()
    page.locator('#long').select_option('3'); page.locator('#count').fill('12'); page.locator('#form button[type=submit]').click()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'))
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser checks passed: generation, scoring, reveal, download, settings invalidation, 60-pair boundary, invalid range, mobile, zero JS errors / HTTP requests.')
