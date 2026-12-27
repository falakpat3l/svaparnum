"""Makes public/share.png (the picture shown when the site's link is shared) and
the app icons, from the built site: npm run build, then python3 scripts/share_image.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from browser_check import BASE, serve  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

MARK = (ROOT / "public" / "logo.svg").read_text()
OVER = """
#panel, #top, .top, #board, #hud .corner, .controls, .credits, #tools, .search, #fold, .fold, #credit, #lens { display: none !important; }
#scope { display: none !important; }
.sheet svg, .sheet svg * { stroke: none; }
.sheet svg path[stroke] { stroke: #0e0d0c; fill: none; }
.sheet { position: fixed; inset: 0; z-index: 50; pointer-events: none; background: linear-gradient(90deg, rgba(6,5,6,0.96) 0%, rgba(6,5,6,0.86) 34%, rgba(6,5,6,0) 60%); font-family: 'JetBrains Mono', monospace; color: #f0ece3; }
.sheet svg { position: absolute; left: 62px; top: 64px; width: 92px; height: 92px; }
.sheet h1 { position: absolute; left: 60px; top: 196px; margin: 0; font-size: 74px; font-weight: 700; letter-spacing: 0.06em; color: #e3b341; }
.sheet p { position: absolute; left: 64px; top: 306px; width: 560px; margin: 0; font: 400 31px/1.42 system-ui, 'Segoe UI', Roboto, 'Noto Sans', sans-serif; }
.sheet small { position: absolute; left: 64px; bottom: 60px; font-size: 19px; color: #aba393; letter-spacing: 0.02em; }
.sheet::after { content: ''; position: absolute; inset: 26px; opacity: .8; background:
  linear-gradient(#e3b341,#e3b341) 0 0/22px 2px, linear-gradient(#e3b341,#e3b341) 0 0/2px 22px, linear-gradient(#e3b341,#e3b341) 100% 0/22px 2px, linear-gradient(#e3b341,#e3b341) 100% 0/2px 22px,
  linear-gradient(#e3b341,#e3b341) 0 100%/22px 2px, linear-gradient(#e3b341,#e3b341) 0 100%/2px 22px, linear-gradient(#e3b341,#e3b341) 100% 100%/22px 2px, linear-gradient(#e3b341,#e3b341) 100% 100%/2px 22px; background-repeat: no-repeat; }
"""


def main():
    port = serve().server_address[1]
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        page = b.new_page(viewport={"width": 1200, "height": 627}, device_scale_factor=1)
        page.goto(f"http://127.0.0.1:{port}{BASE}?view=trade")
        page.wait_for_function("window.__ad && window.__ad.ready", timeout=60000)
        page.add_style_tag(content=OVER)
        page.evaluate("""(mark) => {
          const s = document.createElement('div');
          s.className = 'sheet';
          s.innerHTML = mark + "<h1>SVAPARNUM</h1><p>Where the world's medicine goes, and where it doesn't reach.</p><small>Open data / falakpatel.com/svaparnum</small>";
          document.body.append(s);
          const m = window.__ad.map;
          for (const l of ['t-pass-name', 't-names', 't-firm-name', 't-firms']) if (m.getLayer(l)) m.setLayoutProperty(l, 'visibility', 'none');
          m.jumpTo({ center: [40, 26], zoom: 1.75, padding: { left: 560, top: 10, right: 0, bottom: 10 } });
        }""", MARK)
        page.wait_for_timeout(3500)
        page.screenshot(path=str(ROOT / "public" / "share.png"))
        for size in (192, 512):
            page = b.new_page(viewport={"width": size, "height": size})
            page.set_content(f"<style>*{{margin:0}}svg{{display:block;width:{size}px;height:{size}px}}</style>{MARK.replace('rx=\"7\"', 'rx=\"0\"')}")
            page.screenshot(path=str(ROOT / "public" / f"icon-{size}.png"))
        b.close()


if __name__ == "__main__":
    main()
