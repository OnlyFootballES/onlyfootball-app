"""Prueba del botón «Cargar plantillas» en un partido de Captación sin plantillas."""
import asyncio, json, os, re
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)) + "/"
SITE = os.path.join(D, "..", "..", "site") + "/"
SEED = {
    "captacion_partidos": {"p1": {"fecha": "2026-12-12", "local": "Arandina", "visitante": "Palencia CF", "captador": "josemi",
        "besoccerUrl": "https://es.besoccer.com/partido/arandina/recreativo-atco-palencia-1929-senior/202787866"}},
    "miembros": {"josemi": {"nombre": "Josemi", "userId": "uid-josemi", "activo": True}},
}

def page_html():
    s = open(SITE + "index.html", encoding="utf-8").read()
    s = re.sub(r'<script src="https://cdn.jsdelivr.net/npm/@supabase[^"]+"></script>',
               '<script>window.SEED=' + json.dumps(SEED) + '</script><script src="sbmock.js"></script>', s)
    return s

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1100, "height": 900})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        async def route(r):
            f = r.request.url.split("http://w.test/")[1].split("?")[0]
            if f == "index.html":
                return await r.fulfill(body=page_html(), content_type="text/html; charset=utf-8")
            src = D + f if f == "sbmock.js" else SITE + f
            if os.path.exists(src):
                return await r.fulfill(body=open(src, "rb").read(), content_type="application/javascript")
            await r.fulfill(status=404, body="")
        await pg.route("http://w.test/**", route)
        await pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(body="", content_type="text/css"))
        await pg.route("**/functions/v1/api**", lambda r: r.fulfill(body=json.dumps({"ok": True}), content_type="application/json"))
        await pg.goto("http://w.test/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate('()=>{go("partidos","p1","partido")}'); await pg.wait_for_timeout(400)
        panel = pg.locator("section.panel", has_text="Plantillas").first
        print("antes:", (await panel.inner_text())[:300].replace("\n", " | "))
        await pg.screenshot(path=D + "s_plantillas_antes.png")
        await pg.click('button[data-act="cargarPl"]'); await pg.wait_for_timeout(600)
        print("toast:", await pg.inner_text("#toast"))
        print("despues:", (await panel.inner_text())[:300].replace("\n", " | "))
        await pg.screenshot(path=D + "s_plantillas_despues.png")
        await pg.set_viewport_size({"width": 390, "height": 900}); await pg.wait_for_timeout(300)
        await pg.screenshot(path=D + "s_plantillas_movil.png", full_page=True)
        print("errores:", errs)
        await b.close()

asyncio.run(main())
