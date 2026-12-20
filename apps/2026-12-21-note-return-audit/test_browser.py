from pathlib import Path
from playwright.sync_api import sync_playwright
import json, random

ROOT = Path(__file__).resolve().parent
NS = 'http://www.w3.org/1999/xhtml'
def doc(body): return f'<html xmlns="{NS}"><body>{body}</body></html>'
def bundle(*pairs): return '\n'.join(f'@@ {p}\n{x}' for p,x in pairs)
def ref(i, href): return f'<a id="{i}" role="doc-noteref" href="{href}">n</a>'
def note(i, body=''): return f'<aside id="{i}" role="doc-footnote">{body}</aside>'
def back(href): return f'<a role="doc-backlink" href="{href}">back</a>'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':390,'height':844}, accept_downloads=True)
    errors, http = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((ROOT/'index.html').read_text())
    def check(s): return page.evaluate('s=>audit(s)',s)
    def statuses(s): return [x['status'] for x in check(s)['records']]
    def two(r,n): return bundle(('Text/a.xhtml',doc(r)),('Text/n.xhtml',doc(n)))
    assert page.locator('#stats').inner_text().split() == ['ファイル','2','明示参照','3','脚注・後注','1','往復成立','1','要確認項目','2']
    cases = [
        (two(ref('r','n.xhtml#n'),note('n',back('a.xhtml#r'))),['ROUND_TRIP']),
        (two(ref('r','n.xhtml#n'),note('n')),['NO_RETURN']),
        (two(ref('r','n.xhtml#n'),note('n',back('a.xhtml#x'))),['NO_RETURN','BACK_MISSING_ID']),
        (two(ref('r','n.xhtml#n')+'<span id="x"/>',note('n',back('a.xhtml#x'))),['NO_RETURN','BACK_WRONG_SOURCE']),
        (two(ref('r','n.xhtml#missing'),note('n')),['MISSING_ID','NO_INCOMING']),
        (two(ref('r','unknown.xhtml#n'),note('n')),['FILE_NOT_LOADED','NO_INCOMING']),
        (two(ref('r','n.xhtml#n'),'<p id="n"/>'),['NOT_NOTE']),
        (two(ref('r','n.xhtml#n'),note('n')+note('n')),['DUPLICATE_ID','AMBIGUOUS_TARGET','NOTE_ID_UNUSABLE','NOTE_ID_UNUSABLE']),
        (two('<a role="doc-noteref" href="n.xhtml#n"/>',note('n')),['SOURCE_ID_UNUSABLE']),
        (two(ref('r','n.xhtml#n')+'<b id="r"/>',note('n')),['DUPLICATE_ID','SOURCE_ID_UNUSABLE']),
        (two(ref('r','https://example.com/#n'),note('n')),['EXTERNAL','NO_INCOMING']),
        (two(ref('r','n.xhtml#%E6%B3%A8'),note('注',back('a.xhtml#r'))),['ROUND_TRIP']),
        (two(ref('r','n.xhtml#n'),note('n',note('inner',back('a.xhtml#r')))),['NO_RETURN','NO_INCOMING','BACK_WRONG_SOURCE']),
        (two(ref('r','n.xhtml#n'),note('n','<a href="a.xhtml#r">back</a>')),['ROUND_TRIP']),
        (two(ref('r','n.xhtml#n'),note('n',back('other.xhtml#r'))),['NO_RETURN','BACK_FILE_NOT_LOADED']),
        (bundle(('a.xhtml',doc(ref('r','sub/%E6%B3%A8.xhtml#n'))),('sub/注.xhtml',doc(note('n',back('../a.xhtml#r'))))),['ROUND_TRIP']),
        (bundle(('a.xhtml',doc(ref('r','#n')+note('n',back('#r'))))),['ROUND_TRIP']),
        (two(ref('r','n.xhtml#%ZZ'),note('n')),['UNSUPPORTED_LINK','NO_INCOMING']),
    ]
    for s, expected in cases: assert sorted(statuses(s))==sorted(expected),(statuses(s),expected)
    invalid = ['', 'no delimiter', bundle(('a.xhtml','<bad>')),bundle(('a.xhtml',doc('')),('a.xhtml',doc(''))),bundle(('../a.xhtml',doc(''))),bundle(('a.xhtml','<!DOCTYPE html>'+doc(''))),bundle(('a.xhtml',doc('<base href="/"/>')))]
    for s in invalid:
        assert page.evaluate('s=>{try{audit(s);return false}catch{return true}}',s)
    rng=random.Random(20261221)
    for _ in range(200):
        n=rng.randint(1,20); subset={i for i in range(n) if rng.randrange(2)}
        result=check(two(''.join(ref(f'r{i}','n.xhtml#n') for i in range(n)),note('n',''.join(back(f'a.xhtml#r{i}') for i in sorted(subset)))))
        assert result['roundTrips']==len(subset) and result['issues']==n-len(subset)
        assert {r['at'] for r in result['records'] if r['status']=='ROUND_TRIP'}=={f'Text/a.xhtml#r{i}' for i in subset}
    page.locator('#issues').uncheck();assert page.locator('.item').count()==3
    with page.expect_download() as dl: page.locator('#save').click()
    assert json.loads(Path(dl.value.path()).read_text())['roundTrips']==1
    page.locator('#source').fill('invalid');assert page.locator('#results').is_hidden();page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#clear').click();assert not page.locator('#source').input_value()
    page.locator('#files').set_input_files({'name':'test.xhtml','mimeType':'application/xhtml+xml','buffer':doc(ref('r','#n')+note('n',back('#r'))).encode()})
    page.wait_for_function("document.getElementById('source').value.includes('@@ test.xhtml')")
    page.locator('#run').click();assert page.locator('#stats').inner_text().split()[-1]=='0'
    malicious=bundle(('a.xhtml',doc('<script>window.injected=true</script><img src="https://example.com/pixel"/>'+ref('r','#n')+note('n',back('#r')))))
    page.locator('#source').fill(malicious);page.locator('#run').click();assert not page.evaluate('Boolean(window.injected)')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors;assert not http,http
    print(f'PASS: {len(cases)} fixed cases, {len(invalid)} invalid cases, 200 randomized cases; HTML insertion, filter, download, upload, invalidation, reset, nonexecution, 390px, 0 errors, 0 HTTP requests')
    browser.close()
