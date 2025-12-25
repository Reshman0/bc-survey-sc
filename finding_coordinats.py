from playwright.sync_api import sync_playwright

URL = "https://querycode-app.web.app/event/BCItUA9ViwzTrljau5Jk"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        device_scale_factor=1,
    )
    page = context.new_page()

    # Konsoldan gelen logları terminalde gör
    page.on("console", lambda msg: print("[browser]", msg.text))

    page.goto(URL, wait_until="domcontentloaded", timeout=60000)

    # Sayfaya tıklama dinleyicisi ekle: her tıkta koordinatı yaz
    page.evaluate("""
      window.addEventListener('click', (e) => {
        console.log('CLICK x=' + e.clientX + ' y=' + e.clientY);
      }, true);
    """)

    print("Kalibrasyon: hedef yerlere sırayla tıkla. Terminale x,y düşecek.")
    page.pause()  # burada durur; tıkla tıkla, terminale koordinatlar gelsin

    context.close()
    browser.close()
