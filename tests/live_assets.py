from urllib.request import urlopen, Request
from pathlib import Path
from hashlib import sha256
from urllib.parse import urlparse
BASE="https://myka-kredit-pro-rc2.pages.dev/"
for file in ["index.html","manifest.json","sw.js","icon-192.png","icon-512.png"]:
    url=BASE+("" if file=="index.html" else file)
    with urlopen(Request(url,headers={"Cache-Control":"no-cache","Accept-Encoding":"identity"}),timeout=25) as response:
        assert response.status==200 and urlparse(response.url).scheme=="https" and urlparse(response.url).hostname=="myka-kredit-pro-rc2.pages.dev",response.url
        actual=response.read()
        if file=="index.html":
            assert b"VERSI UJI RC3" in actual,"RC3 marker missing: deployment not confirmed"
            assert b"myka_kredithp_preview_rc2_data" in actual,"Wrong storage key"
        expected=Path(file).read_bytes()
        assert sha256(actual).digest()==sha256(expected).digest(),f"Deployed {file} differs from tested package"
        print(f"PASS: HTTPS 200 {file} SHA256 {sha256(actual).hexdigest()}",flush=True)
