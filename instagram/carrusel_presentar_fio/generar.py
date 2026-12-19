"""Carrusel de Instagram "Presentar Fio" (es y en), 1080x1350 (4:5).

    python generar.py            -> html/<lang>/NN.html y png/<lang>/NN.png

Marca: fondo negro azulado como fioapp.net (#07080D con halo #1F94EA),
texto blanco, Plus Jakarta Sans (la fuente de la app). Íconos 3D de arcilla
(los de las destacadas y los de los grupos de ingredientes) y capturas
reales de la app con marco de iPhone (fio-web/public/screens). El verde no se
usa: en Fio solo marca "serie hecha". El macro de hidratos se escribe "Carb".
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A = (ROOT / "assets").as_uri()
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
W, H = 1080, 1350

COPY = {
    "es": {
        "swipe": "Desliza",
        "slides": [
            {"tipo": "portada", "h": "Entrena y come mejor.",
             "p": "Rutinas, nutrición y amigos en una sola app."},
            {"tipo": "pantalla", "k": "Escáner de comida", "h": "Una foto y listo.",
             "p": "Fio reconoce tu plato y te da las calorías y los macros de cada ingrediente.",
             "screen": "scan", "icono": "iconos/ig_nutricion.png"},
            {"tipo": "pantalla", "k": "Tu día", "h": "Todo tu día de un vistazo.",
             "p": "Calorías, macros y agua frente a tu meta, al día con cada comida.",
             "screen": "day", "icono": "food/egg.webp", "icono2": "food/fruits.webp"},
            {"tipo": "pantalla", "k": "Entrenamiento", "h": "Rutinas para casa o gimnasio.",
             "p": "Marca cada serie, mira lo que hiciste la vez anterior y sigue tu volumen.",
             "screen": "training", "icono": "iconos/ig_rutinas.png"},
            {"tipo": "icono", "k": "Amigos", "h": "Entrena con tus amigos.",
             "p": "Comparte el entrenamiento del día y tu progreso, y mira cómo van ellos.",
             "icono": "iconos/ig_comunidad.png"},
            {"tipo": "cta", "h": "Empieza hoy, gratis.",
             "p": "Descarga Fio en App Store y Google Play."},
        ],
    },
    "en": {
        "swipe": "Swipe",
        "slides": [
            {"tipo": "portada", "h": "Train and eat better.",
             "p": "Workouts, nutrition and friends in one app."},
            {"tipo": "pantalla", "k": "Food scanner", "h": "One photo. Done.",
             "p": "Fio recognizes your plate and gives you the calories and macros of every ingredient.",
             "screen": "scan", "icono": "iconos/ig_nutricion.png"},
            {"tipo": "pantalla", "k": "Your day", "h": "Your whole day at a glance.",
             "p": "Calories, macros and water against your goal, updated with every meal.",
             "screen": "day", "icono": "food/egg.webp", "icono2": "food/fruits.webp"},
            {"tipo": "pantalla", "k": "Training", "h": "Workouts for home or the gym.",
             "p": "Check off every set, see what you did last time and track your volume.",
             "screen": "training", "icono": "iconos/ig_rutinas.png"},
            {"tipo": "icono", "k": "Friends", "h": "Train with your friends.",
             "p": "Share today's workout and your progress, and see how they're doing.",
             "icono": "iconos/ig_comunidad.png"},
            {"tipo": "cta", "h": "Start today, for free.",
             "p": "Get Fio on the App Store and Google Play."},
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
p {{ font-size: 33px; line-height: 1.36; color: #A8A8AE; font-weight: 500; margin-top: 26px; max-width: 860px; }}
.phone {{ position: absolute; width: 560px; left: 50%; transform: translateX(-30%); top: 650px;
          filter: drop-shadow(0 40px 80px rgba(0,0,0,.6)); }}
.ico {{ position: absolute; filter: drop-shadow(0 26px 40px rgba(0,0,0,.55)); }}
.fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 160px;
         background: linear-gradient(transparent, #07080D 85%); }}
.swipe {{ position: absolute; right: 64px; bottom: 56px; padding: 14px 24px; border-radius: 999px; background: rgba(22,22,24,.86); border: 1.5px solid #2E2E32; font-size: 26px; font-weight: 600; color: #C7C7CC;
          display: flex; align-items: center; gap: 14px; }}
.swipe b {{ font-size: 34px; }}
"""


def icon(src: str, left: int, top: int, size: int, rot: int = 0) -> str:
    return (f'<img class="ico" src="{A}/{src}" style="left:{left}px;top:{top}px;width:{size}px;'
            f'transform:rotate({rot}deg)">')


def slide(lang: str, i: int, n: int, s: dict) -> str:
    top = (f'<div class="top"><img class="logo" src="{A}/logo-mark.svg">'
           f'<span class="page">{i + 1}/{n}</span></div>')
    swipe = f'<div class="swipe">{COPY[lang]["swipe"]} <b>→</b></div>' if i < n - 1 else ""
    t = s["tipo"]

    if t == "portada":
        body = f"""
<div class="txt" style="top:250px">
  <h1 style="font-size:118px">{s['h']}</h1><p style="font-size:38px">{s['p']}</p>
</div>
{icon('iconos/ig_nutricion.png', 520, 760, 470, -4)}
{icon('iconos/ig_rutinas.png', 40, 830, 400, 6)}
{icon('food/fish.webp', 360, 640, 190, -10)}
{icon('food/fruits.webp', 790, 600, 200, 8)}
{icon('food/egg.webp', 330, 1090, 170, 4)}"""
    elif t == "pantalla":
        extra = icon(s["icono"], 60, 900, 380, -6)
        if "icono2" in s:
            extra = icon(s["icono"], 70, 880, 260, -8) + icon(s["icono2"], 150, 1080, 230, 6)
        body = f"""
<div class="txt"><span class="k">{s['k']}</span><h1>{s['h']}</h1><p>{s['p']}</p></div>
<img class="phone" src="{A}/screens/{lang}/{s['screen']}.webp">
<div class="fade"></div>
{extra}"""
    elif t == "icono":
        body = f"""
<div class="txt"><span class="k">{s['k']}</span><h1>{s['h']}</h1><p>{s['p']}</p></div>
{icon(s['icono'], 190, 640, 700, 0)}
{icon('food/milk.webp', 70, 1010, 170, -8)}
{icon('food/nuts.webp', 850, 980, 160, 10)}"""
    else:  # cta
        stores = (f'<div style="display:flex;gap:24px;justify-content:center;margin-top:56px">'
                  f'<img src="{A}/stores/{lang}/app-store.svg" style="width:292px;height:92px;object-fit:fill">'
                  f'<img src="{A}/stores/{lang}/google-play.png" style="width:292px;height:92px;object-fit:fill"></div>')
        body = f"""
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px">
  <img src="{A}/logo-mark.svg" style="height:96px">
  <h1 style="margin-top:64px;font-size:96px">{s['h']}</h1>
  <p style="margin-top:22px">{s['p']}</p>
  {stores}
  <div style="margin-top:44px;font-size:30px;font-weight:700;color:#C7C7CC;letter-spacing:.02em">fioapp.net</div>
</div>
{icon('iconos/ig_nutricion.png', -70, 40, 300, 12)}
{icon('iconos/ig_rutinas.png', 820, 1080, 300, -8)}
{icon('food/fruits.webp', 860, 150, 170, -10)}
{icon('food/egg.webp', 40, 1130, 160, 8)}"""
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
