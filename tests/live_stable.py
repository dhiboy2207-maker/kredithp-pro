from pathlib import Path
from hashlib import sha256
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
import time
BASE="https://dhiboy2207-maker.github.io/kredithp-pro/"
with sync_playwright() as p:
    browser=p.chromium.launch()
    for attempt in range(24):
        context=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,service_workers="block")
        page=context.new_page()
        try:
            for file in ["index.html","manifest.json","sw.js","icon-192.png","icon-512.png"]:
                url=BASE+("" if file=="index.html" else file)
                response=page.goto(url,wait_until="domcontentloaded",timeout=20000)
                assert response is not None and response.status==200 and urlparse(response.url).scheme=="https" and urlparse(response.url).hostname=="dhiboy2207-maker.github.io",f"Cannot verify {file}"
                actual=response.body()
                if file=="index.html":
                    assert b"V2.0 Stable" in actual and b"VERSI UJI" not in actual and b"kredithp_pro_v1_data" in actual,"Wrong release"
                assert sha256(actual).digest()==sha256(Path(file).read_bytes()).digest(),f"Deployed {file} differs from release"
                print(f"PASS: HTTPS 200 {file} SHA256 {sha256(actual).hexdigest()}",flush=True)
            break
        except Exception as e:
            print(f"Attempt {attempt+1}: {e}",flush=True)
            if attempt==23: raise
            time.sleep(15)
        finally:
            context.close()
    browser.close()
