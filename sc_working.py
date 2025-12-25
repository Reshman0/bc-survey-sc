from playwright.sync_api import sync_playwright
import random
import string
import time


URL = "https://querycode-app.web.app/event/BCItUA9ViwzTrljau5Jk"

ENGLISH = [
    "Nova", "Atlas", "Luna", "Orion", "Vega", "Echo", "Zephyr",
    "Astra", "Cosmo", "Neo", "Flux", "Iris", "Helix", "Pulse",
    "Nimbus", "Solar", "Quantum", "Orbit"
]

TURKISH = [
    "Kaya", "Deniz", "Poyraz", "Bulut", "Pars", "Rüzgar",
    "Yaman", "Efe", "Arda", "Alp", "Doruk", "Bora", "Kuzey"
]

TECH = [
    "byte", "kernel", "root", "stack", "cache", "lambda",
    "vector", "pixel", "node", "async", "crypto", "hash"
]

GAMER = [
    "Shadow", "Rogue", "Phantom", "Hunter", "Reaper",
    "Blaze", "Vortex", "Sniper", "Titan", "Ghost"
]

SUFFIX = ["X", "Z", "Pro", "HD", "XR", "AI", "DEV"]

def nickname():
    r = random.randint(1, 8)

    if r == 1:
        return f"{random.choice(ENGLISH)}_{random.randint(100,999)}"

    if r == 2:
        return f"{random.choice(TURKISH)}_{random.randint(100,999)}"

    if r == 3:
        return f"{random.choice(TECH)}_{random.randint(10,999)}"

    if r == 4:
        return f"{random.choice(GAMER)}{random.randint(10,999)}"

    if r == 5:
        return f"{random.choice(ENGLISH)}{random.choice(TURKISH)}{random.randint(1,99)}"

    if r == 6:
        letters = ''.join(random.choices(string.ascii_uppercase, k=2))
        return f"{letters}{random.randint(10,99)}"

    if r == 7:
        return f"{random.choice(ENGLISH)}{random.choice(SUFFIX)}{random.randint(1,99)}"

    # tamamen random (en geniş alan)
    letters = ''.join(random.choices(string.ascii_letters, k=4))
    nums = random.randint(10,999)
    return f"{letters}{nums}"

"""def random_nickname():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))"""

def click(page, x, y, wait=300):
    page.mouse.click(x, y)
    page.wait_for_timeout(wait)

with sync_playwright() as p:
    start_time = time.time()
    for i in range(100):
        TEAM_NAME = nickname()
        print(f"[{i+1}/100] Takma ad: {TEAM_NAME}")

        # 🔁 HER TURDA YENİ TARAYICI
        browser = p.chromium.launch(headless=True)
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
        page.wait_for_timeout(900)

        # 3) Soru 1
        click(page, 616, 283)
        click(page, 664, 649)
        page.wait_for_timeout(900)

        # 4) Soru 2
        click(page, 619, 308)
        click(page, 747, 663)
        page.wait_for_timeout(900)

        # 5) Soru 3
        click(page, 629, 532)
        click(page, 756, 633)

        page.wait_for_timeout(4000)

        # ❌ Sayfa yenilenmiyor
        # ✅ Tarayıcı tamamen kapatılıyor
        context.close()
        browser.close()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Toplam süre: {elapsed_time:.2f} saniye")    
