from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path="/usr/bin/chromium",args=["--no-sandbox"])
    page=browser.new_page(viewport={"width":1100,"height":850},accept_downloads=True)
    errors=[]; requests=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("request",lambda r:requests.append(r.url) if r.url.startswith(("http:","https:")) else None)
    page.set_content((p/"index.html").read_text(),wait_until="load")
    assert page.locator("#report article").count()==4
    assert "L:1234 (A, B)" in page.locator("#report").inner_text()
    assert page.locator(".bits .flip").count()==3
    page.screenshot(path=str(p/"desktop.png"),full_page=True)
    with page.expect_download() as d:
        page.click("#save")
    out=json.loads(Path(d.value.path()).read_text())
    assert [r["status"] for r in out["rows"]]==["match","match","mismatch","pending"]
    page.fill("#data","A,3,192,128,6,L,127")
    assert page.locator("#save").is_disabled() and page.locator("#report").is_hidden()
    page.click("#run")
    assert "128" in page.locator("#message").inner_text()
    page.fill("#data","A,3,192,128,6,L,1234,3,196,210,38")
    page.click("#run")
    assert page.locator("#report article").count()==1
    assert "全4値一致" in page.locator("#report").inner_text()
    page.click("#sample")
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(p/"mobile.png"),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print("Chromium: sample, bit markers, download, stale result invalidation, invalid input, reset, 390px layout; 0 JS errors / 0 HTTP requests")
