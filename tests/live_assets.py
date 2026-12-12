from pathlib import Path
from hashlib import sha256
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
BASE="https://myka-kredit-pro-rc2.pages.dev/"
with sync_playwright() as p:
    browser=p.chromium.launch()
    context=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,service_workers="block")
    page=context.new_page()
    for file in ["index.html","manifest.json","sw.js","icon-192.png","icon-512.png"]:
        url=BASE+("" if file=="index.html" else file)
        # Navigate with the ordinary browser, not a challenge bypass.
        response=page.goto(url,wait_until="domcontentloaded",timeout=30000)
        assert response is not None,f"No response for {file}"
        print(f"HTTP {response.status}: {response.url}",flush=True)
        assert response.status==200 and urlparse(response.url).scheme=="https" and urlparse(response.url).hostname=="myka-kredit-pro-rc2.pages.dev",f"Cannot verify {file}: HTTP {response.status}"
        actual=response.body()
        if file=="index.html":
            assert b"VERSI UJI RC3" in actual,"RC3 marker missing: deployment not confirmed"
            assert b"myka_kredithp_preview_rc2_data" in actual,"Wrong storage key"
        assert sha256(actual).digest()==sha256(Path(file).read_bytes()).digest(),f"Deployed {file} differs from tested package"
        print(f"PASS: HTTPS 200 {file} SHA256 {sha256(actual).hexdigest()}",flush=True)
    context.close()
    browser.close()
