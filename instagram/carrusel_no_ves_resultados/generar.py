"""Carrusel "¿Por qué no ves resultados si entrenas?" (es y en), 1080x1350 (4:5).

    python generar.py            -> html/<lang>/NN.html y png/<lang>/NN.png

Mismo estilo que carrusel_presentar_fio: fondo #07080D con halo azul #1F94EA,
Plus Jakarta Sans, íconos 3D de arcilla y capturas reales de la app.

Cifras: la tortilla sale de Fio (3 tortillas de maíz = 195 kcal, 65 c/u). El
resto son valores aproximados de referencia (USDA / etiqueta): aceite 1 cda
120 kcal; crema 2 cdas ~90 (sour cream ~60); refresco 600 ml ~250 (20 oz ~240).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A = (ROOT / "assets").as_uri()
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
W, H = 1080, 1350
AZUL = "#1F94EA"

COPY = {
    "es": {
        "swipe": "Desliza",
        "nota": "Valores aproximados.",
        "slides": [
            {"tipo": "portada", "h": "¿Por qué no ves resultados si entrenas?",
             "p": "Puede ser lo que no anotas."},
            {"tipo": "intro", "k": "El problema", "h": "Anotas los tacos. Lo demás se te olvida.",
             "p": "Lo que acompaña al plato también tiene calorías, y casi nunca se registra."},
            {"tipo": "item", "k": "1 · El aceite", "kcal": 120, "h": "El aceite con que se cocinó.",
             "p": "Una cucharada. No se ve en el plato, pero ahí está.", "icono": "food/oils.webp"},
            {"tipo": "item", "k": "2 · La crema", "kcal": 90, "h": "La crema y la salsa.",
             "p": "Dos cucharadas de crema. La salsa casi no suma; la crema, sí.", "icono": "food/sauces.webp"},
            {"tipo": "item", "k": "3 · Las tortillas", "kcal": 130, "h": "Las dos tortillas de más.",
             "p": "Cada tortilla de maíz tiene unas 65 kcal. Las de \"una más\" también cuentan.",
             "icono": "food/tortillas.png"},
            {"tipo": "item", "k": "4 · El refresco", "kcal": 250, "h": "El refresco.",
             "p": "Uno de 600 ml. Te lo tomas en cinco minutos y suma casi la mitad de los tacos.",
             "icono": "food/refresco.png", "pos": (390, 760, 420)},
            {"tipo": "suma", "kcal": 590, "h": "Casi otra comida que no anotaste.",
             "p": "Si pasa todos los días, son más de 4,000 kcal a la semana. Por eso la báscula no se mueve.",
             "partes": [("Aceite", 120), ("Crema", 90), ("Tortillas", 130), ("Refresco", 250)]},
            {"tipo": "fio", "k": "Con Fio", "h": "Una foto al plato completo.",
             "p": "Fio reconoce cada ingrediente y sus calorías. Lo que no se ve, como el aceite, lo agregas en un toque."},
            {"tipo": "cta", "h": "¿Cuál se te olvida anotar?",
             "p": "Cuéntanos en comentarios y descarga Fio gratis."},
        ],
    },
    "en": {
        "swipe": "Swipe",
        "nota": "Approximate values.",
        "slides": [
            {"tipo": "portada", "h": "Why aren't you seeing results from training?",
             "p": "It might be what you don't log."},
            {"tipo": "intro", "k": "The problem", "h": "You log the tacos. You forget the rest.",
             "p": "Everything that comes with your plate has calories too, and it almost never gets logged."},
            {"tipo": "item", "k": "1 · The oil", "kcal": 120, "h": "The oil it was cooked in.",
             "p": "One tablespoon. You can't see it on the plate, but it's there.", "icono": "food/oils.webp"},
            {"tipo": "item", "k": "2 · The sour cream", "kcal": 60, "h": "The sour cream and salsa.",
             "p": "Two tablespoons of sour cream. The salsa barely counts; the sour cream does.",
             "icono": "food/sauces.webp"},
            {"tipo": "item", "k": "3 · The tortillas", "kcal": 130, "h": "The two extra tortillas.",
             "p": "Each corn tortilla is about 65 kcal. The \"just one more\" ones count too.",
             "icono": "food/tortillas.png"},
            {"tipo": "item", "k": "4 · The soda", "kcal": 240, "h": "The soda.",
             "p": "A 20 oz bottle. Gone in five minutes, and it adds almost half of the tacos.",
             "icono": "food/refresco.png", "pos": (390, 760, 420)},
            {"tipo": "suma", "kcal": 550, "h": "Almost a whole meal you didn't log.",
             "p": "If it happens every day, that's almost 4,000 kcal a week. That's why the scale won't move.",
             "partes": [("Oil", 120), ("Sour cream", 60), ("Tortillas", 130), ("Soda", 240)]},
            {"tipo": "fio", "k": "With Fio", "h": "One photo of the whole plate.",
             "p": "Fio recognizes every ingredient and its calories. What you can't see, like the oil, you add in one tap."},
            {"tipo": "cta", "h": "Which one do you forget to log?",
             "p": "Tell us in the comments and get Fio for free."},
        ],
    },
}

CSS = f"""
@font-face {{ font-family: Jakarta; src: url('{A}/PlusJakartaSans-VariableFont_wght.ttf'); font-weight: 200 800; }}
* {{ margin: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
body {{
  font-family: Jakarta, sans-serif; color: #FAFAFA; position: relative;
  background:
    radial-gradient(620px 520px at -6% 104%, rgba(31,148,234,.20), transparent 70%),
    radial-gradient(560px 460px at 108% -4%, rgba(31,148,234,.12), transparent 70%),
    #07080D;
}}
.top {{ position: absolute; top: 64px; left: 80px; right: 80px; display: flex; justify-content: space-between; align-items: center; }}
.logo {{ height: 34px; }}
.page {{ font-size: 24px; font-weight: 600; color: #8A8A90; letter-spacing: .04em; }}
.txt {{ position: absolute; left: 80px; right: 80px; top: 168px; }}
.k {{ display: inline-block; font-size: 24px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase;
      color: #C7C7CC; padding: 12px 22px; border: 1.5px solid #2E2E32; border-radius: 999px; background: #161618; }}
h1 {{ font-size: 88px; line-height: 1.02; font-weight: 800; letter-spacing: -.035em; margin-top: 30px; }}
h1 b {{ color: {AZUL}; font-weight: 800; }}
p {{ font-size: 33px; line-height: 1.36; color: #A8A8AE; font-weight: 500; margin-top: 26px; max-width: 860px; }}
.ico {{ position: absolute; filter: drop-shadow(0 26px 40px rgba(0,0,0,.55)); }}
.kcal {{ font-size: 150px; font-weight: 800; letter-spacing: -.045em; line-height: 1; color: {AZUL}; }}
.kcal small {{ font-size: 54px; font-weight: 700; color: #8A8A90; letter-spacing: -.01em; margin-left: 10px; }}
.nota {{ position: absolute; left: 80px; bottom: 70px; font-size: 22px; font-weight: 500; color: #5E5E66; }}
.fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 160px;
         background: linear-gradient(transparent, #07080D 85%); }}
.phone {{ position: absolute; width: 560px; height: 760px; left: 50%; transform: translateX(-30%); top: 650px;
          border-radius: 64px; border: 14px solid #1C1C20; overflow: hidden; background: #000;
          box-shadow: 0 0 0 2px #34343A, 0 40px 80px rgba(0,0,0,.6); }}
.phone img {{ width: 100%; display: block; }}
.swipe {{ position: absolute; right: 64px; bottom: 56px; padding: 14px 24px; border-radius: 999px; background: rgba(22,22,24,.86); border: 1.5px solid #2E2E32; font-size: 26px; font-weight: 600; color: #C7C7CC;
          display: flex; align-items: center; gap: 14px; }}
.swipe b {{ font-size: 34px; }}
.barra {{ display: flex; height: 34px; border-radius: 999px; overflow: hidden; gap: 6px; margin-top: 70px; }}
.leyenda {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px 40px; margin-top: 44px; }}
.leyenda div {{ display: flex; align-items: center; gap: 18px; font-size: 32px; font-weight: 600; color: #C7C7CC; }}
.leyenda i {{ width: 22px; height: 22px; border-radius: 50%; display: inline-block; }}
.leyenda span {{ margin-left: auto; color: #FAFAFA; font-weight: 700; }}
"""

TONOS = ["#1F94EA", "#5DB4F2", "#2F6FB0", "#9FD2F7"]


def icon(src: str, left: int, top: int, size: int, rot: int = 0) -> str:
    return (f'<img class="ico" src="{A}/{src}" style="left:{left}px;top:{top}px;width:{size}px;'
            f'transform:rotate({rot}deg)">')


def miles(n: int) -> str:
    return f"{n:,}"


def slide(lang: str, i: int, n: int, s: dict) -> str:
    c = COPY[lang]
    top = (f'<div class="top"><img class="logo" src="{A}/logo-mark.svg">'
           f'<span class="page">{i + 1}/{n}</span></div>')
    swipe = f'<div class="swipe">{c["swipe"]} <b>→</b></div>' if i < n - 1 else ""
    t = s["tipo"]

    if t == "portada":
        body = f"""
<div class="txt" style="top:230px">
  <h1 style="font-size:112px">{s['h']}</h1><p style="font-size:40px;color:{AZUL};font-weight:700">{s['p']}</p>
</div>
{icon('food/tortillas.png', 40, 900, 420, -6)}
{icon('food/refresco.png', 700, 760, 300, 6)}
{icon('food/oils.webp', 470, 860, 250, -4)}
{icon('food/sauces.webp', 430, 1110, 280, 4)}"""
    elif t == "intro":
        body = f"""
<div class="txt"><span class="k">{s['k']}</span><h1>{s['h']}</h1><p>{s['p']}</p></div>
{icon('food/oils.webp', 110, 760, 250, -6)}
{icon('food/sauces.webp', 560, 790, 330, 4)}
{icon('food/tortillas.png', 70, 1040, 380, 3)}
{icon('food/refresco.png', 640, 980, 250, -5)}"""
    elif t == "item":
        body = f"""
<div class="txt"><span class="k">{s['k']}</span>
  <div class="kcal" style="margin-top:44px">+{s['kcal']}<small>kcal</small></div>
  <h1 style="margin-top:22px;font-size:76px">{s['h']}</h1><p>{s['p']}</p></div>
{icon(s['icono'], *s.get('pos', (330, 820, 560)), -4)}
<div class="nota">{c['nota']}</div>"""
    elif t == "suma":
        total = sum(v for _, v in s["partes"])
        segs = "".join(f'<div style="flex:{v};background:{TONOS[k]}"></div>' for k, (_, v) in enumerate(s["partes"]))
        ley = "".join(f'<div><i style="background:{TONOS[k]}"></i>{nom}<span>+{v}</span></div>'
                      for k, (nom, v) in enumerate(s["partes"]))
        body = f"""
<div class="txt" style="top:220px">
  <div class="kcal" style="font-size:190px">+{miles(total)}<small>kcal</small></div>
  <h1 style="margin-top:26px;font-size:80px">{s['h']}</h1>
  <div class="barra">{segs}</div>
  <div class="leyenda">{ley}</div>
  <p style="margin-top:56px">{s['p']}</p>
</div>
<div class="nota">{c['nota']}</div>"""
    elif t == "fio":
        body = f"""
<div class="txt"><span class="k">{s['k']}</span><h1>{s['h']}</h1><p>{s['p']}</p></div>
<div class="phone"><img src="{A}/screens/scan_{lang}.png"></div>
<div class="fade"></div>
{icon('food/oils.webp', 60, 930, 300, -6)}"""
    else:  # cta
        stores = (f'<div style="display:flex;gap:24px;justify-content:center;margin-top:56px">'
                  f'<img src="{A}/stores/{lang}/app-store.svg" style="width:292px;height:92px;object-fit:fill">'
                  f'<img src="{A}/stores/{lang}/google-play.png" style="width:292px;height:92px;object-fit:fill"></div>')
        body = f"""
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px">
  <img src="{A}/logo-mark.svg" style="height:96px">
  <h1 style="margin-top:64px;font-size:92px">{s['h']}</h1>
  <p style="margin-top:22px">{s['p']}</p>
  {stores}
  <div style="margin-top:44px;font-size:30px;font-weight:700;color:#C7C7CC;letter-spacing:.02em">fioapp.net</div>
</div>
{icon('food/tortillas.png', -90, 60, 360, 12)}
{icon('food/refresco.png', 840, 1030, 250, -8)}
{icon('food/sauces.webp', 820, 140, 230, -10)}
{icon('food/oils.webp', 50, 1080, 190, 8)}"""
        top = f'<div class="top" style="justify-content:flex-end"><span class="page">{i + 1}/{n}</span></div>'

    return f"""<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>{CSS}</style>
<body>{top}{body}{swipe}</body></html>"""


def main() -> None:
    for lang, c in COPY.items():
        n = len(c["slides"])
        for i, s in enumerate(c["slides"]):
            html = ROOT / "html" / lang / f"{i + 1:02d}.html"
            png = ROOT / "png" / lang / f"{i + 1:02d}.png"
            html.parent.mkdir(parents=True, exist_ok=True)
            png.parent.mkdir(parents=True, exist_ok=True)
            html.write_text(slide(lang, i, n, s), encoding="utf-8")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--allow-file-access-from-files", "--virtual-time-budget=3000",
                            f"--screenshot={png}", f"--window-size={W},{H}", html.as_uri()],
                           check=True, capture_output=True)
        print(lang, n, "slides")


if __name__ == "__main__":
    main()
