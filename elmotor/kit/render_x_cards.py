"""Targetes de X de CONDUCCIÓ.cat (1600x900 PNG) a partir d'un fitxer JSON.
Mateix format que les First Wave d'AVIACIÓ.cat; el nom de la secció va al JSON.

Ús: python3 render_x_cards.py cards.json CARPETA_DE_SORTIDA
Necessita, al costat d'aquest script: x-card.html i fonts/ (els sis woff2 del
sistema de disseny CONDUCCIÓ.cat). Necessita playwright i un Chromium o Chrome.

cards.json = {"section": "Cold Start", "date": "1 de desembre de 2026", "cards": [
  {"theme": "clar"|"fosc", "kicker": "Indústria", "title": "...", "lede": "...",
   "panel": "La línia 1", "rows": [["Models", "Raval i ID. Polo"], ...]}, ...]}
(Sense camp de font: el mitjà és CONDUCCIÓ.cat.)
"""
import html, json, os, re, shutil, sys, asyncio

HERE = os.path.dirname(os.path.abspath(__file__))

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "targeta"

def build(card, date, section):
    tpl = open(os.path.join(HERE, "x-card.html"), encoding="utf-8").read()
    e = lambda s: html.escape(str(s), quote=False)
    rows = "".join(f'<span class="l">{e(l)}</span><span class="v">{e(v)}</span>' for l, v in card["rows"])
    for k, v in {"__THEME__": card.get("theme", "clar"), "__SECTION__": e(section), "__KICKER__": e(card["kicker"]),
                 "__DATE__": e(date), "__TITLE__": e(card["title"]), "__LEDE__": e(card["lede"]),
                 "__PANEL__": e(card["panel"]), "__ROWS__": rows}.items():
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
              const kids = [...m.children]; const rows = [...document.querySelectorAll('.rows span')];
              const panel = document.querySelector('.panel');
              return kids.some(k => k.scrollHeight > m.clientHeight + 1) ||
                document.querySelector('.card').scrollHeight > 900 ||
                rows.some(r => r.getBoundingClientRect().right > panel.getBoundingClientRect().right + 1) }""")
            fonts = await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)")
            await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": 1600, "height": 900})
            report.append({"png": out, "overflow": over, "fonts_loaded": sorted(set(fonts))})
        await b.close()
        return report

def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    section = data.get("section", "Cold Start")
    out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
    fonts_dst = os.path.join(out, "fonts")
    if not os.path.exists(fonts_dst):
        shutil.copytree(os.path.join(HERE, "fonts"), fonts_dst)
    jobs = []
    for i, c in enumerate(data["cards"], 1):
        base = f"{slug(section)}-{i}"
        src = os.path.join(out, base + ".html")
        open(src, "w", encoding="utf-8").write(build(c, data["date"], section))
        jobs.append((src, os.path.join(out, base + ".png")))
    print(json.dumps(asyncio.run(shoot(jobs)), ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
