"""Screenshot JS-Clock in headless Chrome a few times a second, for the demo GIF.

    uv run --with playwright demos/record_js_clock.py <out_dir>
(uses the installed Google Chrome, so no browser download is needed)
"""
import os, sys, time, pathlib
from playwright.sync_api import sync_playwright

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "frames")
os.makedirs(OUT, exist_ok=True)
page_url = (pathlib.Path(__file__).resolve().parent.parent / "JS-Clock" / "index.html").as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 340, "height": 400}, device_scale_factor=2)
    page.goto(page_url)
    page.wait_for_timeout(300)
    for i in range(50):                 # 10 s at 5 fps
        page.screenshot(path=f"{OUT}/{i:05d}.png")
        time.sleep(0.2)
    browser.close()
