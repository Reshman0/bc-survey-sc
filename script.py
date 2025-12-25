from playwright.sync_api import sync_playwright

URL = "https://querycode-app.web.app/event/BCItUA9ViwzTrljau5Jk"
TEAM_NAME = "Boot"

def click(page, x, y, wait=300):
    page.mouse.click(x, y)
    page.wait_for_timeout(wait)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        device_scale_factor=1,
    )
    page = context.new_page()

    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)

    # 1) Takma Adı
    click(page, 642, 463)
    page.keyboard.press("Control+A")
    page.keyboard.type(TEAM_NAME, delay=30)

    # 2) Devam Et
    click(page, 632, 542)
    page.wait_for_timeout(1000)

    # 3) Soru 1
    click(page, 616, 283)
    click(page, 664, 649)
    page.wait_for_timeout(1000)

    # 4) Soru 2
    click(page, 619, 308)
    click(page, 747, 663)

    page.wait_for_timeout(1000)
    # 5) Soru 3
    click(page, 629, 532)
    click(page, 756, 633)

    page.wait_for_timeout(5000)
    context.close()
    browser.close()
