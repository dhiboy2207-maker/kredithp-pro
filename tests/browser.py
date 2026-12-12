"""Browser acceptance checks; synthetic data only. No WhatsApp message sent."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

URL = "http://127.0.0.1:8765/"
KEY = "myka_kredithp_preview_rc2_data"
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,accept_downloads=True)
    page=ctx.new_page()
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("dialog",lambda d:d.accept())
    page.goto(URL)
    page.evaluate("localStorage.setItem('kredithp_pro_v1_data','PRODUCTION_SENTINEL')")
    page.reload()
    expect(page.get_by_role("status")).to_contain_text("VERSI UJI RC3")
    page.locator("#inPokok").fill("5000000")
    expect(page.locator("#detTotalMasuk")).to_have_text("Rp 5.700.000")
    expect(page.locator("#resAngsuran")).to_have_text("Rp 1.533.000")
    expect(page.locator("#resAngsuranSub")).to_contain_text("1.534.000")
    for mode,total in [("bulanan6","5.800.000"),("mingguan","5.700.000"),("mingguan24","5.800.000"),("bulanan","5.700.000")]:
        page.locator("#tenorChoices [data-tenor='"+mode+"']").click()
        expect(page.locator("#detTotalMasuk")).to_contain_text(total)
    page.locator("#inStartDate").fill("2026-01-31")
    expect(page.locator("#scheduleBody")).to_contain_text("28 Feb 2026")
    page.locator("#inMargin").fill("18")
    page.locator("#tenorChoices [data-tenor='bulanan6']").click()
    page.locator("#tenorChoices [data-tenor='bulanan']").click()
    expect(page.locator("#inMargin")).to_have_value("18")
    page.locator("#inMargin").fill("15")
    page.locator("#inScheduleMode").select_option("semi")
    page.locator("#inFirstDue").fill("2026-02-05")
    expect(page.locator("#scheduleBody")).to_contain_text("5 Mar 2026")
    page.locator("#inScheduleMode").select_option("manual")
    page.locator("#manualDueFields input").nth(1).fill("2026-02-05")
    expect(page.locator("#scheduleError")).to_contain_text("berurutan")
    expect(page.locator("#btnOpenSaveModal")).to_be_disabled()
    page.locator("#manualDueFields input").nth(1).fill("2026-03-10")
    page.locator("#manualDueFields input").nth(2).fill("2026-04-15")
    expect(page.locator("#scheduleBody")).to_contain_text("10 Mar 2026")
    expect(page.locator("#detTotalMasuk")).to_have_text("Rp 5.700.000")
    page.locator("#btnOpenSaveModal").click()
    page.locator("#mBuyerName").fill("PELANGGAN UJI <b>aman</b>")
    page.locator("#mDeviceName").fill("HP Uji")
    page.locator("#btnConfirmSaveContract").click()
    expect(page.locator("#contractsList")).to_contain_text("PELANGGAN UJI <b>aman</b>")
    expect(page.locator("#kpiPiutang")).to_contain_text("4.600.000")
    page.locator(".inst-pill").first.click()
    expect(page.locator("#mPayPenalty")).to_have_value("0")
    page.locator("#btnConfirmPay").click()
    expect(page.locator("#kpiPiutang")).to_contain_text("3.067.000")
    before=page.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).contracts[0]",KEY)
    page.locator("[data-action='schedule']").click()
    expect(page.locator("#editScheduleFields input").first).to_be_disabled()
    page.locator("#editScheduleFields input").nth(1).fill("2026-03-20")
    page.locator("#editScheduleReason").fill("Kesepakatan uji")
    page.locator("#saveScheduleEdit").click()
    expect(page.locator("#contractsList")).to_contain_text("20 Mar 2026")
    after=page.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).contracts[0]",KEY)
    assert before["installments"][0]==after["installments"][0]
    assert [i["amount"] for i in before["installments"]]==[i["amount"] for i in after["installments"]]
    assert after["scheduleHistory"][0]["changes"][0]["after"]=="2026-03-20"
    expect(page.locator("#kpiPiutang")).to_contain_text("3.067.000")
    page.locator("#v2ReportDate").fill("2026-03-01")
    with page.expect_download() as due:
        page.locator("#v3DueCsv").click()
    assert "2026-03-20" in Path(due.value.path()).read_text()
    page.evaluate("window.print=()=>{}")
    page.locator("[data-action='print-schedule']").click()
    expect(page.locator("#printArea")).to_contain_text("20 Mar 2026")
    page.locator("#v2ReportDate").fill("2026-01-31")
    with page.expect_download() as d:
        page.locator("#v2ReportCsv").click()
    assert "MYKA_ArusKas" in d.value.suggested_filename
    page.evaluate("window.print=()=>{window.testPrint=true}")
    page.locator("#v2ReportPdf").click()
    assert page.evaluate("window.testPrint")
    expect(page.locator("#printArea")).to_contain_text("Laporan arus kas MYKA")
    page.locator(".nav-m-btn[data-tab='catalog']").click()
    for k,v in {"Name":"HP Uji","Brand":"Merek Uji","Model":"T1","Spec":"128 GB","Cost":"4000000","Price":"5000000","Stock":"2"}.items():
        page.locator("#v2Prod"+k).fill(v)
    page.locator("#v2SaveProduct").click()
    expect(page.locator("#v2Products")).to_contain_text("HP Uji")
    page.locator("#v2Products").get_by_role("button",name="Simulasi").click()
    expect(page.locator("#inCashPrice")).to_have_value("5.000.000")
    page.locator("#buyerModeToggle").click()
    expect(page.locator("#inPokok")).not_to_be_visible()
    expect(page.locator("#resUntung")).not_to_be_visible()
    expect(page.locator(".nav-m-btn[data-tab='book']")).not_to_be_visible()
    page.locator("#buyerModeToggle").click()
    page.locator(".nav-m-btn[data-tab='settings']").click()
    page.locator("#v2Dark").check()
    assert page.locator("body").evaluate("(e)=>e.classList.contains('dark')")
    with page.expect_download() as d:
        page.locator("#btnExportJson").click()
    backup=json.loads(Path(d.value.path()).read_text())
    assert len(backup["contracts"])==1 and len(backup["products"])==1
    assert backup["contracts"][0]["scheduleHistory"][0]["reason"]=="Kesepakatan uji"
    # Import the same valid backup; reject malformed duplicate without replacing it.
    page.locator("#inImportJson").set_input_files({"name":"restore.json","mimeType":"application/json","buffer":json.dumps(backup).encode()})
    expect(page.locator("#toast")).to_contain_text("dipulihkan")
    bad=dict(backup,contracts=backup["contracts"]*2)
    page.locator("#inImportJson").set_input_files({"name":"invalid.json","mimeType":"application/json","buffer":json.dumps(bad).encode()})
    expect(page.locator("#toast")).to_contain_text("tidak valid")
    assert len(page.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).contracts",KEY))==1
    page.evaluate("navigator.serviceWorker.ready")
    page.wait_for_function("navigator.serviceWorker.controller !== null")
    ctx.set_offline(True)
    page.reload()
    expect(page.locator("#detTotalMasuk")).to_contain_text("4.580.000")
    page.locator(".nav-m-btn[data-tab='book']").click()
    expect(page.locator("#contractsList")).to_contain_text("HP Uji")
    expect(page.locator("#contractsList")).to_contain_text("20 Mar 2026")
    assert page.evaluate("localStorage.getItem('kredithp_pro_v1_data')")=="PRODUCTION_SENTINEL"
    assert not errors,errors
    ctx.close()
    # Migration from a real v1-shaped fixture with exact historical amounts.
    ctx=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    page=ctx.new_page()
    legacy={"settings":{"storeName":"MYKA UJI","modalAwal":10000000,"penaltyRate":0},"catalogPrices":[1000000],"contracts":backup["contracts"]}
    for contract in legacy["contracts"]:
        contract.pop("scheduleMode",None)
        contract.pop("scheduleHistory",None)
    page.add_init_script("localStorage.setItem("+json.dumps(KEY)+","+json.dumps(json.dumps(legacy))+");")
    page.goto(URL)
    old=page.evaluate("(k)=>JSON.parse(localStorage.getItem(k+'_pre_v2'))",KEY)
    assert old==legacy
    page.locator(".nav-m-btn[data-tab='book']").click()
    expect(page.locator("#contractsList")).to_contain_text("HP Uji")
    ctx.close()
    # Local PIN and simultaneous tabs, with isolated synthetic data.
    ctx=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    page=ctx.new_page()
    page.on("dialog",lambda d:d.accept())
    page.goto(URL)
    page.locator(".nav-m-btn[data-tab='settings']").click()
    page.locator("#btnSetupPin").click()
    page.locator("#mPinNew").fill("246810")
    page.locator("#mPinConfirm").fill("246810")
    page.locator("#mPinRecHint").fill("TEST")
    page.locator("#mPinRecAnswer").fill("test-local")
    page.locator("#btnSavePinSetup").click()
    expect(page.locator("#pinStatusBadge")).to_contain_text("AKTIF")
    page.locator("#btnLockNowSettings").click()
    expect(page.locator("#pinLockOverlay")).to_be_visible()
    for digit in "246810":
        page.locator("#pinNumpad [data-k='"+digit+"']").click()
    expect(page.locator("#pinLockOverlay")).not_to_be_visible()
    page.locator(".nav-m-btn[data-tab='settings']").click()
    page.locator("#btnDisablePin").click()
    for digit in "246810":
        page.locator("#pinNumpad [data-k='"+digit+"']").click()
    expect(page.locator("#pinStatusBadge")).to_have_text("NONAKTIF")
    other=ctx.new_page()
    other.on("dialog",lambda d:d.accept())
    other.goto(URL)
    other.locator(".nav-m-btn[data-tab='settings']").click()
    page.locator("#setStoreName").fill("TAB TERBARU")
    page.locator("#btnSaveSettings").click()
    other.locator("#setStoreName").fill("TAB LAMA")
    other.locator("#btnSaveSettings").click()
    assert other.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).settings.storeName",KEY)=="TAB TERBARU"
    for width in [320,390,430]:
        page.set_viewport_size({"width":width,"height":844})
        page.locator(".nav-m-btn[data-tab='calc']").click()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"), width
    ctx.close()
    browser.close()
print("PASS: RC3 semi/manual schedule, invalid date rejection, paid lock, revision history, due CSV, PDF preview, persistence; Chromium mobile viewport calculator, tenor, ledger, payment, export, catalog, buyer view, dark mode, backup/restore, offline and legacy migration.")
