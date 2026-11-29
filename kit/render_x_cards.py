"""First Wave · AVIACIÓ.cat — renders X cards (1600x900 PNG) from a JSON file.

Usage: python3 render_x_cards.py cards.json OUT_DIR
Needs, next to this script: x-card.html and fonts/ (the six woff2 files of the
AVIACIÓ.cat design system). Needs playwright + a Chromium/Chrome browser.

cards.json = {"date": "30 de novembre de 2026", "cards": [
  {"theme": "clar"|"fosc", "kicker": "Rutes", "title": "...", "lede": "...",
   "panel": "La ruta", "rows": [["Ruta", "BCN – ERH"], ...], "source": "Vueling"}, ...]}
"""
import html, json, os, shutil, sys, asyncio

HERE = os.path.dirname(os.path.abspath(__file__))

def build(card, date, index):
    tpl = open(os.path.join(HERE, "x-card.html"), encoding="utf-8").read()
    e = lambda s: html.escape(str(s), quote=False)
    rows = "".join(f'<span class="l">{e(l)}</span><span class="v">{e(v)}</span>' for l, v in card["rows"])
    for k, v in {"__THEME__": card.get("theme", "clar"), "__KICKER__": e(card["kicker"]), "__DATE__": e(date),
                 "__INDEX__": e(index), "__TITLE__": e(card["title"]), "__LEDE__": e(card["lede"]),
                 "__PANEL__": e(card["panel"]), "__ROWS__": rows, "__SOURCE__": e(card["source"])}.items():
        tpl = tpl.replace(k, v)
    return tpl

async def shoot(paths):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox", "--allow-file-access-from-files"]}
        for exe in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
            if os.path.exists(exe):
                kw["executable_path"] = exe
                break
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1600, "height": 900})
        report = []
        for src, out in paths:
            await pg.goto("file://" + src)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            over = await pg.evaluate("""() => { const m = document.querySelector('.main');
              const kids = [...m.children]; return kids.some(k => k.scrollHeight > m.clientHeight + 1) ||
              document.querySelector('.card').scrollHeight > 900 }""")
            fonts = await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)")
            await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": 1600, "height": 900})
            report.append({"png": out, "overflow": over, "fonts_loaded": sorted(set(fonts))})
        await b.close()
        return report

def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
    fonts_dst = os.path.join(out, "fonts")
    if not os.path.exists(fonts_dst):
        shutil.copytree(os.path.join(HERE, "fonts"), fonts_dst)
    n = len(data["cards"]); jobs = []
    for i, c in enumerate(data["cards"], 1):
        src = os.path.join(out, f"first-wave-{i}.html")
        open(src, "w", encoding="utf-8").write(build(c, data["date"], f"{i}/{n}"))
        jobs.append((src, os.path.join(out, f"first-wave-{i}.png")))
    print(json.dumps(asyncio.run(shoot(jobs)), ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
