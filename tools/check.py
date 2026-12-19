#!/usr/bin/env python3
"""Click every tab, sub-tab, and item on index.html in a headless browser. Exit 1 on any page error.

Run from the repo root:  python3 tools/check.py
Needs Playwright (pip install playwright --break-system-packages) and Chrome or Chromium.
"""
import pathlib
import shutil
import sys

from playwright.sync_api import sync_playwright

page_file = pathlib.Path(__file__).resolve().parent.parent / "index.html"
chrome = next((p for p in ("/usr/bin/google-chrome", shutil.which("google-chrome") or "", shutil.which("chromium") or "",
                           shutil.which("chromium-browser") or "") if p and pathlib.Path(p).exists()), None)
errors, clicked, empty = [], 0, 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    pg.on("console", lambda m: errors.append("console.error: " + m.text) if m.type == "error" and "xp-log.json" not in m.text else None)
    pg.goto(page_file.as_uri())
    pg.wait_for_timeout(300)
    for t in range(pg.locator("#tabs button[data-tab]").count()):
        pg.locator("#tabs button[data-tab]").nth(t).click()
        for s in range(pg.locator("#subs button[data-sub]").count()):
            pg.locator("#subs button[data-sub]").nth(s).click()
            for i in range(pg.locator("#list .item[data-id]").count()):
                pg.locator("#list .item[data-id]").nth(i).click()
                clicked += 1
                if len(pg.locator("#detail").inner_text().strip()) < 5:
                    empty += 1
    b.close()
print(f"clicked {clicked}, empty details {empty}, errors {len(errors)}")
for e in errors[:20]:
    print(" ", e)
sys.exit(1 if errors else 0)
