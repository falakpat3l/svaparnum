"""Headless browser check at phone (360 px) and desktop (1280 px) widths.

Usage (after `npm run build`):
    python3 tests/browser_check.py

It serves dist/ locally, opens the site in headless Chromium, fails on any
console error or page error, and saves screenshots to docs/images/.
Map tiles and web fonts are replaced with blank stand-ins so the test
does not depend on outside servers.
"""
import base64
import functools
import http.server
import json
import re
import socketserver
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SHOTS = ROOT / "docs" / "images"
BASE = "/svaparnum/"
BLANK_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAQAAAAEACAIAAADTED8xAAACAUlEQVR42u3TQQ0AAAjEsNOFBBTgXwlvNNCkCpYs1QNvRQIMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA2AAFTAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMAAYAA4ABwABgADAAGAAMgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAADKACBgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAHAAGAAMAAYAAwABgADgAEwABgADAAGAAOAAcAAYAAwABgADAAGAAOAAcAAYAAwABgADAAGAAOAAcAAYAAwABgADAAGAAOAAcAAYAAwABgADAAGAAOAAcAAYAAwABgADAAGAAOAAcAAYAC4FpPeDOUAnkcZAAAAAElFTkSuQmCC"
)

from phase_checks import STEPS as EXTRA_STEPS  # extra checks, one per phase


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        path = path.split("?", 1)[0]
        if path.startswith(BASE):
            path = "/" + path[len(BASE):]
        return str(DIST) + path

    def log_message(self, *args):
        pass


def serve():
    httpd = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def stub_outside(route):
    url = route.request.url
    if "tile.openstreetmap.org" in url:
        return route.fulfill(status=200, content_type="image/png", body=BLANK_PNG)
    if "fonts.googleapis.com" in url or "fonts.gstatic.com" in url:
        return route.fulfill(status=200, content_type="text/css", body="")
    return route.continue_()


def check(width, height, name, port, browser):
    import os
    os.chdir(ROOT)
    errors = []
    # The page's safety lock also stops the test tool's own waiting code, so it
    # is set aside here and tested on its own in check_lock().
    page = browser.new_page(viewport={"width": width, "height": height}, bypass_csp=True)
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", stub_outside)
    page.goto(f"http://127.0.0.1:{port}{BASE}", wait_until="networkidle")
    page.wait_for_function("window.__ad && window.__ad.ready", timeout=30000)
    page.wait_for_timeout(2500)
    # No sideways scrolling on the page itself.
    overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    if overflow > 0:
        errors.append(f"page scrolls sideways by {overflow}px")
    page.screenshot(path=str(SHOTS / f"{name}.png"))
    for step_name, step in EXTRA_STEPS:
        try:
            step(page, name)
        except Exception as exc:  # report and keep going
            errors.append(f"{step_name}: {exc}")
    page.close()
    return errors


def check_lock(port, browser):
    """As a real visitor, with the safety lock on: every view must open, use only this site, and
    run nothing slipped in from outside."""
    errors = []
    for query in ("", "?state=gujarat&show=gov", "?country=nz", "?view=trade", "?compare=in,fr",
                  "?state=%22%3E%3Cimg%20src%3Dx%20onerror%3Dwindow.__bad%3D1%3E&pin=%3Cscript%3E"):
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        trying = []  # filled once code is slipped in below: from then on a refusal is what we want, however late it arrives

        def heard(m, q=query, trying=trying):
            if m.type == "error" and not (trying and "Content Security Policy" in m.text):
                errors.append(f"lock {q}: {m.text}")

        page.on("console", heard)
        page.on("pageerror", lambda e, q=query: errors.append(f"lock {q}: {e}"))
        page.on("request", lambda r, q=query: errors.append(f"lock {q}: asked {r.url}")
                if r.url.startswith("http") and f"127.0.0.1:{port}" not in r.url else None)
        page.goto(f"http://127.0.0.1:{port}{BASE}{query}")
        for _ in range(120):
            if page.evaluate("Boolean(window.__ad && window.__ad.ready)"):
                break
            page.wait_for_timeout(250)
        else:
            errors.append(f"lock {query}: did not open")
        page.wait_for_timeout(1500)
        trying.append(True)
        page.evaluate("""() => { const s = document.createElement('div');
            s.innerHTML = '<img src="data:," onerror="window.__bad=1">'; document.body.append(s); }""")
        page.wait_for_timeout(300)
        if page.evaluate("window.__bad"):
            errors.append(f"lock {query}: outside code ran")
        page.close()
    return errors


BAIT = "<img src=x onerror=window.__bad=1>"
PLAIN = re.compile(r"[a-z0-9_-]{1,40}|[A-Z]{2,3}|[\d.:TZ /-]+|#\w+|[nwr]\d+")  # ids and dates the app works with


def spoil(value, key=""):
    """The same data with code hidden in every name, note and link, as if a source had been tampered with."""
    if isinstance(value, dict):
        return {k: spoil(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [spoil(v, key) for v in value]
    if not isinstance(value, str) or key in ("type", "kind") or PLAIN.fullmatch(value):
        return value
    return "javascript:window.__bad=1//" + value if value.startswith("http") else value + BAIT


def check_spoiled(port, browser):
    """Data comes from many outside sources. Even with the safety lock off, nothing in it may run."""
    errors = []
    page = browser.new_page(viewport={"width": 1280, "height": 900}, bypass_csp=True, service_workers="block")

    def answer(route):
        path = route.request.url.split("?")[0].split(BASE, 1)[-1]
        if path.startswith("data/") and path.endswith("json") and (DIST / path).is_file():
            body = json.dumps(spoil(json.loads((DIST / path).read_text())))
            return route.fulfill(status=200, content_type="application/json", body=body)
        return route.continue_()

    page.route("**/*", answer)
    cards = "[data-pick^='firm:'], [data-pick^='passage:'], [data-pick^='port:'], [data-pick^='flow:'], [data-pick^='country:']"
    shown = 0

    def look(where):
        """How many spoiled texts are on the page as plain words; notes anything that ran or could."""
        if page.evaluate("Boolean(window.__bad)"):
            errors.append(f"spoiled data ran code at {where}")
        links = page.evaluate("[...document.links].filter((a) => !/^https?:$/.test(a.protocol)).map((a) => a.outerHTML.slice(0, 90))")
        errors.extend(f"spoiled link at {where}: {x}" for x in links)
        return page.content().count("&lt;img")

    for query in ("", "?state=gujarat&show=gov,hospital,pharmacy", "?pin=392001", "?country=nz", "?country=cn", "?country=fr", "?compare=in,fr", "?view=trade"):
        page.goto(f"http://127.0.0.1:{port}{BASE}{query}")
        page.wait_for_function("window.__ad && window.__ad.ready", timeout=30000)
        page.wait_for_timeout(1200)
        if query == "":
            for asked in ("paracetamol", BAIT):
                page.evaluate("""(q) => { document.getElementById('med-input').value = q;
                    document.getElementById('med-form').requestSubmit(); }""", asked)
                page.wait_for_timeout(1500)
                shown += look("the medicine check")
        for kind in cards.split(", ") if query == "?view=trade" else ():
            if not page.locator(kind).count():
                continue
            page.evaluate("(k) => document.querySelector(k).click()", kind)
            page.wait_for_timeout(500)
            shown += look(kind)
        shown += look(query or "India")
    if shown < 20:
        errors.append(f"spoiled data hardly reached the page ({shown} places), so this check proves nothing")
    page.close()
    return errors


def main():
    if not (DIST / "index.html").exists():
        sys.exit("dist/ not found. Run `npm run build` first.")
    SHOTS.mkdir(parents=True, exist_ok=True)
    httpd = serve()
    port = httpd.server_address[1]
    failed = False
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        for width, height, name in [(360, 740, "phone-360"), (1280, 800, "desktop-1280")]:
            errors = check(width, height, name, port, browser)
            status = "OK" if not errors else "FAIL"
            print(f"{name}: {status}")
            for e in errors:
                print(f"  - {e}")
            failed = failed or bool(errors)
        for label, run in (("safety lock", check_lock), ("spoiled data", check_spoiled)):
            errors = run(port, browser)
            print(f"{label}: {'OK' if not errors else 'FAIL'}")
            for e in errors:
                print(f"  - {e}")
            failed = failed or bool(errors)
        browser.close()
    httpd.shutdown()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
