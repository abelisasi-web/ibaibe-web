"""Eszenak irudi batean marraztu, egiaztatzeko / Dibuja escenas en una imagen para revisarlas.
Erabilera / uso:  python3 tresnak/margot/proba.py [segundua] [id1,id2,...]
Adib. / ej.:      python3 tresnak/margot/proba.py 1.5 jaten,gosaria   -> tresnak/margot/proba_1.5.png
Behar du / requiere: pip install playwright && playwright install chromium
"""
import sys, asyncio, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
import eszenak
from mrig import scene
from playwright.async_api import async_playwright

IMG = (REPO / "src/assets/img").as_uri() + "/"

def html(svgs, cols):
    s = "".join(f'<div><b>{n}</b>{v}</div>' for n, v in svgs)
    s = s.replace("{{ '/assets/img/margot-burua.webp' | u }}", IMG + "margot-burua.webp").replace("{{ '/assets/img/margot-oina.webp' | u }}", IMG + "margot-oina.webp")
    return (f'<html><body style="margin:0;font:12px sans-serif;background:#fff;--bg2:#fff6ea;--ink:#1f1a26">'
            f'<div style="display:grid;grid-template-columns:repeat({cols},300px);gap:10px;padding:10px">{s}</div></body></html>')

async def main(t, ids, cols=6):
    svgs = [(i, scene(eszenak.SC[i][0]("z" + i), "z" + i, "")) for i in ids]
    tmp = AQUI / "_proba.html"; tmp.write_text(html(svgs, cols))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": cols * 310 + 20, "height": 400})
        await pg.goto(tmp.as_uri()); await pg.wait_for_timeout(300)
        await pg.evaluate(f"document.querySelectorAll('svg').forEach(s=>{{s.pauseAnimations();s.setCurrentTime({t})}})")
        out = AQUI / f"proba_{t}.png"; await pg.screenshot(path=str(out), full_page=True); await b.close()
    tmp.unlink(); print(out)

if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 0
    ids = sys.argv[2].split(",") if len(sys.argv) > 2 else list(eszenak.SC)
    asyncio.run(main(t, ids, min(6, len(ids))))
