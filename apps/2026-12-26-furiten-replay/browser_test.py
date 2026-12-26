from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).with_name('index.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[]; requests=[]; page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url));page.set_content(p.read_text());
 expected=[[False,True],[False,False,True],[False,False,True],[False,True],[False,False,True],[True,False,True]]; n=0
 for i,seq in enumerate(expected):
  page.select_option('#scenario',str(i))
  for j,v in enumerate(seq):
   page.click('[data-answer='+('yes' if v else 'no')+']'); assert page.locator('#feedback').inner_text().startswith('正解');n+=1
   assert page.locator('#reason').inner_text();assert page.locator('[data-answer=yes]').is_disabled()
   if j<len(seq)-1: page.click('#next')
 assert page.locator('#score').inner_text().startswith(f'{n} / {n}');page.click('#prev');assert page.locator('#feedback').inner_text().startswith('正解');page.click('#reset');assert page.locator('#feedback').inner_text()=='';assert page.locator('#score').inner_text().startswith('13 / 13');page.click('[data-answer=no]');assert page.locator('#feedback').inner_text().startswith('不正解');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors;assert not requests; print(f'Chromium: {n} decisions, back/reset/incorrect, 390px, no page errors or network requests');b.close()
