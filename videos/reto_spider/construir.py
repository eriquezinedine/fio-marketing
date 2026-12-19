"""Genera los dos proyectos de HyperFrames del video "Reto Spider/Araña" (ES y EN).

    python construir.py            -> escribe edicion_es/ y edicion_en/
    python construir.py es         -> solo uno

Cada proyecto es HTML normal de HyperFrames (index.html + compositions/*.html) y se puede seguir
editando en Studio. OJO: volver a correr este script pisa esos archivos; si editas a mano, no lo
vuelvas a correr (o pasa tus cambios aquí primero).

Los medios viven en edicion/assets y se copian a cada proyecto.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ASSETS = AQUI / "edicion" / "assets"
PALABRAS = json.loads((ASSETS / "max_palabras.json").read_text(encoding="utf-8"))

W, H = 1080, 1920
AZUL = "#1F94EA"
FONDO = "#030409"

# Teléfono: grabación 1080x2404 a 520 px de ancho, dentro de un marco con 12 px de borde.
REC_W = 520
REC_H = round(2404 * REC_W / 1080)          # 1157
PH_PAD = 12
PH_W = REC_W + 2 * PH_PAD                   # 544
PH_X = W - PH_W - 44                         # 492: el teléfono a la derecha, Max a la izquierda
PH_Y = 360
DEV = REC_W / 1344                          # coordenadas del emulador (1344x2992) -> pantalla

# Clip del reto: 720x1280 mostrado a 760 de ancho.
CL_W = 760
CL_H = round(1280 * CL_W / 720)             # 1351
CL_X = (W - CL_W) // 2
CL_Y = 450
PARTE1 = (0.0, 13.7)
PARTE2 = (19.85, 25.65)

IDIOMAS = {
    "es": {
        "max": {"gancho": "es_1_gancho", "busca": "es_3_busca", "rondas": "es_3_rondas",
                "comida": "es_4_comida", "cierre": "es_5_cierre"},
        "gancho": ["¿Cuántas", "rondas", "aguantas", "en", "<b>20</b>", "<b>minutos?</b>"],
        "subtitulos": [  # (inicio, fin) en segundos del clip original
            (0.00, 2.30, "¿Cuál es tu entrenamiento cuando tienes poco tiempo?"),
            (2.92, 4.60, "Hago un WOD de CrossFit que se llama <b>Cindy</b>."),
            (8.04, 9.92, "Todas las rondas que puedas en <b>20 minutos</b>."),
            (10.26, 12.38, "Y es genial: no tienes que pensar en nada,"),
            (12.58, 13.70, "solo cuentas tus rondas."),
            (19.92, 23.68, "Si me siento muy bien, le doy con todo y hago todas las que pueda."),
            (23.82, 25.58, "Creo que mi récord es de 27 rondas."),
        ],
        "chips": [("5", "dominadas", 5.30), ("10", "lagartijas", 6.30), ("15", "sentadillas", 7.18)],
        "rondas_palabra": "rondas",
        "etiqueta": "Busca: <b>Araña</b>",
        # Instante en que CAMBIA la pantalla tras cada toque (medido con detección de escenas;
        # la pantalla reacciona ~1 s después del toque que registró grabar.sh).
        "rutina": {"archivo": "rutina_es.mp4", "ver_todas": 18.10, "rutina": 22.70,
                   "empezar": 27.47, "serie": 32.25},
        "escaner": {"archivo": "escaner_es.mp4", "camara": 10.43, "foto": 15.13, "usar": 18.67,
                    "detalle": 30.03},
        "palabra_resultado": "calorías",
        "brillo": (0.38, 0.478),   # franja de las kcal en el detalle (fracción del alto de pantalla)
        "cierre_texto": "Gratis en App Store y Google Play",
        "badges": ["app-store-es.svg", "google-play-es.png"],
    },
    "en": {
        "max": {"gancho": "en_1_hook", "busca": "en_3_search", "rondas": "en_3_rounds",
                "comida": "en_4_food", "cierre": "en_5_outro"},
        "gancho": ["How", "many", "rounds", "can", "you", "do", "in", "<b>20</b>", "<b>minutes?</b>"],
        "subtitulos": [
            (0.00, 2.30, "What's your go-to workout when you're short on time?"),
            (2.92, 4.60, "I do a CrossFit workout called <b>Cindy</b>."),
            (8.04, 9.92, "As many rounds as you can in <b>20 minutes</b>."),
            (10.26, 12.38, "And it's great: you don't have to think about anything,"),
            (12.58, 13.70, "you just count your rounds."),
            (19.92, 23.68, "If I'm feeling great, I just push through and do as many as I can."),
            (23.82, 25.58, "I think my record is 27 rounds."),
        ],
        "chips": [("5", "pull-ups", 5.30), ("10", "push-ups", 6.30), ("15", "squats", 7.18)],
        "rondas_palabra": "rounds",
        "subtitular_clip": False,   # el clip ya trae subtítulos en inglés quemados
        "etiqueta": "Search: <b>Spider</b>",
        "rutina": {"archivo": "rutina_en.mp4", "ver_todas": 14.93, "rutina": 18.90,
                   "empezar": 23.13, "serie": 27.50},
        "escaner": {"archivo": "escaner_en.mp4", "camara": 7.93, "foto": 12.37, "usar": 15.50,
                    "detalle": 26.47},
        "palabra_resultado": "calories",
        "brillo": (0.392, 0.49),    # la descripción ocupa dos líneas
        "cierre_texto": "Free on the App Store and Google Play",
        "badges": ["app-store-en.svg", "google-play-en.png"],
    },
}

FUENTE = """
@font-face { font-family: 'Jakarta'; src: url('assets/fonts/PlusJakartaSans-VariableFont_wght.ttf'); font-weight: 200 800; }
"""


def r(x: float) -> float:
    return round(x, 3)


def fin_habla(clip: str) -> float:
    return PALABRAS[clip][-1]["end"]


# ---------------------------------------------------------------------------------------------
# Medios y efectos
# ---------------------------------------------------------------------------------------------

def duracion(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


DUR = {f.stem: duracion(f) for f in (ASSETS / "max").glob("*.*")}
DUR.update({f.stem: duracion(f) for f in (ASSETS / "app").glob("*.mp4")})

# Efectos: (archivo, segundos desde el inicio del archivo hasta el golpe, duración)
SFX = {
    "whoosh": ("whoosh", 0.125, 0.57), "whoosh_grave": ("whoosh_grave", 0.156, 0.72),
    "whoosh_agudo": ("whoosh_agudo", 0.104, 0.48), "whoosh_inverso": ("whoosh_inverso", 0.41, 0.57),
    "click": ("click", 0.049, 0.37), "click_b": ("click_b", 0.043, 0.33),
    "pop": ("pop", 0.114, 0.72), "pop_b": ("pop_b", 0.102, 0.65), "pop_c": ("pop_c", 0.091, 0.58),
    "impacto": ("impact-bass-1", 0.048, 2.12), "impacto_b": ("impact-bass-2", 0.024, 2.59),
    "glitch": ("glitch-1", 0.252, 2.64), "ping": ("ping", 0.32, 1.32), "brillo": ("sparkle", 0.023, 1.8),
    "riser": ("riser", 2.374, 10.03),
}

# ---------------------------------------------------------------------------------------------
# Cálculo de tiempos
# ---------------------------------------------------------------------------------------------

P0 = 0.3            # cuándo entra el teléfono dentro de cada escena de app
SALE = 0.32         # lo que dura el latigazo de salida


def tramos_app(c: dict, cual: str) -> list[dict]:
    """Tramos de la grabación (tiempo de la grabación), cada uno con su toque opcional."""
    if cual == "rutina":
        x = c["rutina"]
        return [
            {"ini": x["ver_todas"] - 1.4, "fin": x["ver_todas"] + 0.35, "toque": (x["ver_todas"], 1187, 495)},
            {"ini": x["rutina"] - 1.1, "fin": x["rutina"] + 0.45, "toque": (x["rutina"], 672, 1000), "etiqueta": True},
            {"ini": x["empezar"] - 1.2, "fin": x["empezar"] + 0.5, "toque": (x["empezar"], 672, 2834)},
            {"ini": x["serie"] - 0.9, "fin": x["serie"] + 1.3, "toque": (x["serie"], 1165, 1349), "check": True},
        ]
    x = c["escaner"]
    return [
        {"ini": x["camara"] - 1.5, "fin": x["camara"] + 0.9, "toque": (x["camara"], 672, 1245)},
        {"ini": x["foto"] - 1.0, "fin": x["foto"] + 0.9, "toque": (x["foto"], 672, 2754), "obturador": True},
        {"ini": x["usar"] - 0.9, "fin": x["usar"] + 0.6, "toque": (x["usar"], 672, 2613)},
        {"ini": x["detalle"] + 0.7, "fin": x["detalle"] + 0.8, "resultado": True},
    ]


def colocar(tramos: list[dict], t0: float, t1: float, archivo: str, minimo: float = 1.0, maximo: float = 2.2) -> float:
    """Reparte los tramos entre t0 y t1 (tiempo local) a una sola velocidad; el último se estira."""
    crudo = sum(x["fin"] - x["ini"] for x in tramos)
    rate = min(max(crudo / (t1 - t0), minimo), maximo)
    t = t0
    for i, x in enumerate(tramos):
        x["rate"] = rate
        x["t"] = t
        if i == len(tramos) - 1:
            x["fin"] = min(x["ini"] + (t1 - t) * rate, DUR[archivo] - 0.05)
        x["dur"] = (x["fin"] - x["ini"]) / rate
        t += x["dur"]
    return rate


def a_local(x: dict, m: float) -> float:
    return x["t"] + (m - x["ini"]) / x["rate"]


def tiempos(c: dict) -> dict:
    m = c["max"]
    t = {}
    t["gancho_fin"] = max(fin_habla(m["gancho"]) + 0.3, 4.0)
    t["clip0"] = t["gancho_fin"] - 0.15                           # el clip entra durante el zoom
    t["clip_fin"] = t["clip0"] + (PARTE1[1] - PARTE1[0]) + (PARTE2[1] - PARTE2[0])
    # Escena de la rutina: Max habla sin pausa (busca + rondas) y la app corre debajo.
    t["busca0"] = t["clip_fin"]
    t["rondas_loc"] = 0.05 + fin_habla(m["busca"]) + 0.22
    t["busca_dur"] = t["rondas_loc"] + fin_habla(m["rondas"]) + 0.3
    c["tramos_rutina"] = tramos_app(c, "rutina")
    colocar(c["tramos_rutina"], P0, t["busca_dur"] - 0.05, c["rutina"]["archivo"][:-4])
    # Escena de la comida: el resultado cae justo cuando Max dice "calorías".
    t["comida0"] = t["busca0"] + t["busca_dur"]
    pal = PALABRAS[m["comida"]]
    t_res = 0.05 + next(w["start"] for w in pal if w["text"].lower().startswith(c["palabra_resultado"]))
    t["res_loc"] = t_res
    t["comida_dur"] = 0.05 + fin_habla(m["comida"]) + 0.5
    tr = tramos_app(c, "comida")
    colocar(tr[:-1], P0, t_res - 0.05, c["escaner"]["archivo"][:-4], maximo=2.6)
    tr[-1]["t"], tr[-1]["rate"] = t_res - 0.05, 1.0
    tr[-1]["fin"] = tr[-1]["ini"] + (t["comida_dur"] - tr[-1]["t"])
    tr[-1]["dur"] = tr[-1]["fin"] - tr[-1]["ini"]
    c["tramos_comida"] = tr
    t["cierre0"] = t["comida0"] + t["comida_dur"]
    t["total"] = r(t["cierre0"] + fin_habla(m["cierre"]) + 0.85 + 2.3)
    return {k: r(v) for k, v in t.items()}


def clip_a_raiz(t: dict, m: float) -> float | None:
    """Tiempo del clip original -> tiempo del video (None si cae en la parte cortada)."""
    if PARTE1[0] <= m <= PARTE1[1]:
        return t["clip0"] + m - PARTE1[0]
    if PARTE2[0] <= m <= PARTE2[1]:
        return t["clip0"] + (PARTE1[1] - PARTE1[0]) + m - PARTE2[0]
    return None


# ---------------------------------------------------------------------------------------------
# Piezas comunes
# ---------------------------------------------------------------------------------------------

def escena(cid: str, dur: float, estilo: str, cuerpo: str, js: str) -> str:
    return f"""<template>
  <style>
    {FUENTE}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: 'Jakarta', sans-serif; }}
    .full {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
    .cover {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    {estilo}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{r(dur)}">
{cuerpo}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def telefono(pref: str, video: str) -> str:
    return f"""    <div id="{pref}-tel" class="tel">
      <div class="tel-pantalla">
{video}
      </div>
    </div>"""


TEL_CSS = f"""
    .fondo-marca {{ position: absolute; inset: 0; background: radial-gradient(120% 60% at 50% 0%, #0d2a44 0%, {FONDO} 60%); }}
    .tel {{ position: absolute; left: {PH_X}px; top: {PH_Y}px; width: {PH_W}px; height: {REC_H + 2 * PH_PAD}px;
            padding: {PH_PAD}px; border-radius: 64px; background: #0f1117; border: 2px solid #23262f;
            box-shadow: 0 40px 120px rgba(0,0,0,.6), 0 0 80px rgba(31,148,234,.18); }}
    .tel-pantalla {{ position: relative; width: {REC_W}px; height: {REC_H}px; border-radius: 52px; overflow: hidden; background: #000; }}
    .tel-pantalla video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    .toque {{ position: absolute; width: 56px; height: 56px; margin: -28px 0 0 -28px; border-radius: 50%;
              background: rgba(255,255,255,.55); border: 3px solid #fff; opacity: 0; }}
"""


def toques(pref: str, taps: list[tuple[float, float, float]]) -> tuple[str, str]:
    """taps: (tiempo local, x dispositivo, y dispositivo)."""
    html, js = [], []
    for i, (t, x, y) in enumerate(taps):
        px, py = r(PH_PAD + x * DEV), r(PH_PAD + y * DEV)
        html.append(f'        <div id="{pref}-toque{i}" class="toque" style="left:{px}px;top:{py}px"></div>')
        js.append(f'    tl.fromTo("#{pref}-toque{i}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.08, ease: "power2.out" }}, {r(t - 0.08)});')
        js.append(f'    tl.to("#{pref}-toque{i}", {{ opacity: 0, scale: 1.25, duration: 0.22, ease: "power2.in" }}, {r(t + 0.05)});')
    return "\n".join(html), "\n".join(js)


# ---------------------------------------------------------------------------------------------
# Escenas
# ---------------------------------------------------------------------------------------------

def esc_gancho(c: dict, t: dict) -> str:
    dur = t["gancho_fin"] + 0.05
    escucha = PALABRAS[c["max"]["gancho"]]
    frases, f = [], []
    for w in escucha:
        f.append(w)
        if w["text"][-1] in "?.!":
            frases.append(f); f = []
    if f:
        frases.append(f)
    resalta = {"veinte": "<b>20</b>", "twenty": "<b>20</b>", "minutos": "<b>minutos</b>", "minutes": "<b>minutes</b>",
               "reto.": "<b>reto.</b>", "challenge.": "<b>challenge.</b>"}
    lineas, js_p = [], []
    for k, fr in enumerate(frases):
        spans = []
        for j, w in enumerate(fr):
            txt = w["text"]
            base = txt.rstrip("?.!,")
            punta = txt[len(base):]
            txt = resalta.get(txt, resalta.get(base, base) + punta if base in resalta else txt)
            spans.append(f'<span class="gp">{txt}</span>')
            t_w = max(w["start"] - 0.04, 0) if (k, j) != (0, 0) else 0
            sel = f"#g-l{k} .gp:nth-child({j + 1})"
            if (k, j) == (0, 0):
                js_p.append(f'    tl.set("{sel}", {{ opacity: 1 }}, 0);')
            else:
                js_p.append(f'    tl.fromTo("{sel}", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.13, ease: "power4.out" }}, {r(t_w)});')
        lineas.append(f'    <h1 id="g-l{k}" class="g-titulo">{" ".join(spans)}</h1>')
        if k + 1 < len(frases):
            sal = frases[k + 1][0]["start"] - 0.16
            js_p.append(f'    tl.to("#g-l{k}", {{ opacity: 0, filter: "blur(10px)", duration: 0.14, ease: "power2.in" }}, {r(sal)});')
            js_p.append(f'    tl.set("#g-l{k}", {{ visibility: "hidden" }}, {r(sal + 0.15)});')
    t_punch = frases[-1][0]["start"]
    cuerpo = f"""    <div id="g-cam" class="full">
      <video id="g-max" class="clip cover" src="assets/max/{c['max']['gancho']}.mp4" data-start="0" data-duration="{r(dur)}" data-track-index="11" playsinline data-has-audio="true"></video>
    </div>
    <div id="g-sombra" class="full" style="background:linear-gradient(180deg,rgba(3,4,9,0) 35%,rgba(3,4,9,.55) 62%,rgba(3,4,9,.2) 80%)"></div>
""" + "\n".join(lineas)
    estilo = f"""
    .g-titulo {{ position: absolute; left: 70px; right: 70px; top: 780px; margin: 0; text-align: center;
                 color: #fff; font-size: 104px; line-height: 1.04; font-weight: 800; letter-spacing: -0.03em;
                 text-shadow: 0 6px 30px rgba(0,0,0,.45); }}
    .g-titulo b {{ color: {AZUL}; font-weight: 800; }}
    .gp {{ display: inline-block; opacity: 0; }}"""
    js = "\n".join(js_p) + f"""
    tl.fromTo("#g-cam", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.18, ease: "power2.out", transformOrigin: "540px 520px" }}, {r(t_punch)});
    tl.to(".g-titulo", {{ opacity: 0, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }}, {r(t["gancho_fin"] - 0.45)});
    // zoom-through hacia el clip
    tl.to("#g-cam", {{ scale: 2.4, filter: "blur(18px)", opacity: 0, duration: 0.42, ease: "power3.in", transformOrigin: "540px 700px" }}, {r(t["gancho_fin"] - 0.42)});"""
    return escena("gancho", dur, estilo, cuerpo, js)


def esc_reto(c: dict, t: dict) -> str:
    ini = t["clip0"] - 0.05
    dur = t["clip_fin"] - ini + 0.4
    l1 = PARTE1[1] - PARTE1[0]
    l2 = PARTE2[1] - PARTE2[0]
    a = t["clip0"] - ini            # inicio local del clip
    b = a + l1                      # inicio local de la parte 2
    v = lambda vid, s, d, ms, extra: (f'      <video id="{vid}" class="clip" src="assets/{s}" data-start="{r(d)}" '
                                      f'data-duration="{r(ms[1] - ms[0])}" data-media-start="{ms[0]}" data-track-index="1" {extra}></video>')
    chips = "".join(
        f'<div class="chip" id="r-chip{i}"><span class="n">{n}</span> {p}</div>' for i, (n, p, _) in enumerate(c["chips"]))
    cuerpo = f"""    <div id="r-fondo" class="full">
{v("r-blur1", "thom_blur.mp4", a, PARTE1, 'muted playsinline style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"')}
{v("r-blur2", "thom_blur.mp4", b, PARTE2, 'muted playsinline style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"')}
    </div>
    <div id="r-caja">
{v("r-clip1", "thom.mp4", a, PARTE1, 'playsinline data-has-audio="true"')}
{v("r-clip2", "thom.mp4", b, PARTE2, 'playsinline data-has-audio="true"')}
    </div>
    <div id="r-chips">{chips}</div>
    <div id="r-27"><div class="num">27</div><div class="txt">{c['rondas_palabra']}</div></div>
    <div id="r-flash" class="full" style="background:#fff;opacity:0"></div>"""
    estilo = f"""
    #r-caja {{ position: absolute; left: {CL_X}px; top: {CL_Y}px; width: {CL_W}px; height: {CL_H}px; border-radius: 36px;
               overflow: hidden; box-shadow: 0 30px 100px rgba(0,0,0,.6); }}
    #r-caja video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    #r-chips {{ position: absolute; left: 60px; right: 60px; top: 230px; display: flex; gap: 18px; justify-content: center; }}
    .chip {{ padding: 18px 26px; border-radius: 100px; background: rgba(15,17,23,.88); border: 2px solid #2a2e3a;
             color: #fff; font-size: 40px; font-weight: 700; white-space: nowrap; opacity: 0; }}
    .chip .n {{ color: {AZUL}; font-weight: 800; }}
    #r-27 {{ position: absolute; left: 0; right: 0; top: 1010px; text-align: center; color: #fff; opacity: 0; }}
    #r-27 .num {{ font-size: 340px; font-weight: 800; line-height: .9; letter-spacing: -0.05em; color: {AZUL};
                 text-shadow: 0 10px 60px rgba(0,0,0,.55); }}
    #r-27 .txt {{ font-size: 84px; font-weight: 800; letter-spacing: -0.02em; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}"""
    loc = lambda m: clip_a_raiz(t, m) - ini
    js = [f"""
    tl.fromTo("#r-fondo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, 0);
    tl.fromTo("#r-caja", {{ scale: 1.35, opacity: 0, filter: "blur(16px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "power4.out" }}, 0.02);
    // punch-in en "Cindy"
    tl.to("#r-caja", {{ scale: 1.06, duration: 0.2, ease: "power2.out" }}, {r(loc(4.22))});
    tl.to("#r-caja", {{ scale: 1, duration: 0.35, ease: "power2.inOut" }}, {r(loc(5.0))});"""]
    for i, (_, _, m) in enumerate(c["chips"]):
        js.append(f'    tl.fromTo("#r-chip{i}", {{ opacity: 0, y: 20, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "back.out(1.6)" }}, {r(loc(m) - 0.05)});')
    js.append(f'    tl.to("#r-chips .chip", {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in", stagger: 0.04 }}, {r(loc(7.78))});')
    js.append(f"""    // corte con destello entre las dos partes del clip
    tl.fromTo("#r-flash", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.05 }}, {r(b - 0.05)});
    tl.to("#r-flash", {{ opacity: 0, duration: 0.18, ease: "power2.out" }}, {r(b)});
    tl.set("#r-caja", {{ scale: 1.08 }}, {r(b)});
    tl.to("#r-caja", {{ scale: 1, duration: 0.3, ease: "power3.out" }}, {r(b + 0.001)});
    // 27 rondas
    tl.fromTo("#r-27", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "power4.out" }}, {r(loc(24.54) - 0.05)});
    tl.set("#r-caja", {{ x: -14 }}, {r(loc(24.54) + 0.2)});
    tl.to("#r-caja", {{ x: 0, duration: 0.25, ease: "elastic.out(1, 0.4)" }}, {r(loc(24.54) + 0.201)});
    // zoom-through inverso: el clip se va al fondo
    tl.to(["#r-caja", "#r-27"], {{ scale: 0.35, opacity: 0, filter: "blur(14px)", duration: 0.38, ease: "power3.in" }}, {r(dur - 0.42)});
    tl.to("#r-27", {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, {r(dur - 0.62)});
    tl.to("#r-fondo", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, {r(dur - 0.32)});""")
    return escena("reto", dur, estilo, cuerpo, "\n".join(js))


# Max recortado: entra a pantalla completa con su fondo real y, con un "rack focus", el fondo se
# desenfoca y él se corre a la izquierda para que el teléfono entre por la derecha.
MAX_X, MAX_Y = -300, 330


def capa_max(pref: str, tomas: list[tuple[str, float, float]]) -> tuple[str, str]:
    """tomas: (clip, inicio local, duración). Devuelve (html del fondo + Max, html de la voz)."""
    fondo, recorte, voz = [], [], []
    for i, (clip, t0, d) in enumerate(tomas):
        d_med = min(d, DUR[clip] - 0.02)
        fondo.append(f'      <video id="{pref}-fondo{i}" class="clip cover" src="assets/max/{clip}_fondo.mp4" data-start="{r(t0)}" '
                      f'data-duration="{r(min(d, DUR[clip + "_fondo"] - 0.02))}" data-track-index="{20 + i}" muted playsinline></video>')
        recorte.append(f'        <video id="{pref}-cut{i}" class="clip cover" src="assets/max/{clip}_cut.webm" data-start="{r(t0)}" '
                        f'data-duration="{r(min(d, DUR[clip + "_cut"] - 0.02))}" data-track-index="{24 + i}" muted playsinline></video>')
        voz.append(f'      <video id="{pref}-voz{i}" class="clip cover" src="assets/max/{clip}.mp4" data-start="{r(t0)}" '
                   f'data-duration="{r(d_med)}" data-track-index="{(28 if pref == 'b' else 32) + i}" playsinline data-has-audio="true"></video>')
    html = f"""    <div id="{pref}-fondo" class="full">
{chr(10).join(fondo)}
    </div>
    <div id="{pref}-velo" class="full" style="background:linear-gradient(90deg,rgba(3,4,9,.15) 0%,rgba(3,4,9,.55) 55%,rgba(3,4,9,.75) 100%);opacity:0"></div>
    <div id="{pref}-max" class="full">
      <div id="{pref}-zoom" class="full">
{chr(10).join(recorte)}
      </div>
    </div>"""
    nitida = f"""    <div id="{pref}-nitida" class="full">
{chr(10).join(voz)}
    </div>"""
    return html, nitida


def max_js(pref: str, t0: float = 0.28) -> str:
    return f"""
    tl.set("#{pref}-nitida", {{ opacity: 1 }}, 0);
    tl.to("#{pref}-nitida", {{ opacity: 0, duration: 0.25, ease: "power2.inOut" }}, {r(t0)});
    tl.set("#{pref}-max", {{ x: 0, y: 0 }}, 0);
    tl.to("#{pref}-max", {{ x: {MAX_X}, y: {MAX_Y}, duration: 0.6, ease: "power3.inOut" }}, {r(t0)});
    tl.fromTo("#{pref}-velo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "power2.inOut" }}, {r(t0)});"""


def videos_app(pref: str, archivo: str, tramos: list[dict]) -> tuple[str, list]:
    html, taps = [], []
    for i, x in enumerate(tramos):
        html.append(f'        <video id="{pref}-app{i}" class="clip" src="assets/app/{archivo}" data-start="{r(x["t"])}" '
                    f'data-duration="{r(x["dur"])}" data-media-start="{r(x["ini"])}" data-playback-rate="{r(x["rate"])}" '
                    f'data-track-index="{10 + i}" muted playsinline></video>')
        if "toque" in x:
            m, px, py = x["toque"]
            taps.append((a_local(x, m - 0.12), px, py))
    return "\n".join(html), taps


def esc_app(c: dict, t: dict, cual: str) -> str:
    pref = "b" if cual == "rutina" else "c"
    m = c["max"]
    tramos = c["tramos_rutina"] if cual == "rutina" else c["tramos_comida"]
    archivo = c["rutina" if cual == "rutina" else "escaner"]["archivo"]
    if cual == "rutina":
        dur = t["busca_dur"] + 0.35
        tomas = [(m["busca"], 0.05, t["rondas_loc"] - 0.05), (m["rondas"], t["rondas_loc"], dur - t["rondas_loc"])]
    else:
        dur = t["comida_dur"] + 0.45
        tomas = [(m["comida"], 0.05, dur - 0.05)]
    fondo_max, nitida = capa_max(pref, tomas)
    vids, taps = videos_app(pref, archivo, tramos)
    th, tj = toques(pref, taps)
    extra = ""
    js_extra = []
    if cual == "rutina":
        b = next(x for x in tramos if x.get("etiqueta"))
        etq = b["t"] + 0.05
        extra = f'    <div id="b-etiqueta"><span class="pill"><span class="lupa"></span>{c["etiqueta"]}</span></div>'
        js_extra.append(f'    tl.fromTo("#b-etiqueta", {{ opacity: 0, y: 30, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.7)" }}, {r(etq)});')
        js_extra.append(f'    tl.to("#b-etiqueta", {{ opacity: 0, y: -16, duration: 0.18, ease: "power2.in" }}, {r(a_local(b, b["toque"][0] - 0.05))});')
        # "¿Cuántas rondas…?": golpe de zoom sobre la cara de Max
        js_extra.append(f'    tl.fromTo("#b-zoom", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.16, ease: "power2.out", transformOrigin: "540px 420px" }}, {r(t["rondas_loc"])});')
        # salida: latigazo hacia arriba
        js_extra.append(f'    tl.to("#b-escena", {{ y: -1920, duration: {SALE}, ease: "power3.in" }}, {r(t["busca_dur"] - 0.02)});')
    else:
        res = tramos[-1]
        ob = next(x for x in tramos if x.get("obturador"))
        t_ob = a_local(ob, ob["toque"][0])
        vids += '\n        <div id="c-flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>\n        <div id="c-brillo"></div>'
        js_extra.append(f'    tl.fromTo("#c-flash", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.04 }}, {r(t_ob - 0.04)});')
        js_extra.append(f'    tl.to("#c-flash", {{ opacity: 0, duration: 0.25, ease: "power2.out" }}, {r(t_ob)});')
        k_top, k_bot = REC_H * c["brillo"][0], REC_H * c["brillo"][1]
        zc = PH_PAD + (k_top + k_bot) / 2
        tr = t["res_loc"]
        js_extra.append(f'    tl.to("#c-max", {{ x: -1100, duration: 0.5, ease: "power3.inOut" }}, {r(tr - 0.35)});')
        js_extra.append(f'    tl.to("#c-tel", {{ x: {r(W / 2 - (PH_X + PH_W / 2))}, y: 40, scale: 1.15, duration: 0.6, ease: "power3.inOut", transformOrigin: "50% {r(zc)}px" }}, {r(tr - 0.25)});')
        js_extra.append(f'    tl.fromTo("#c-brillo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, ease: "power2.out" }}, {r(tr + 0.35)});')
        js_extra.append(f'    tl.to("#c-tel", {{ filter: "blur(20px)", opacity: 0, scale: 1.4, duration: 0.4, ease: "power2.in" }}, {r(dur - 0.42)});')
        js_extra.append(f'    tl.to("#c-fondo", {{ opacity: 0, duration: 0.4, ease: "power2.in" }}, {r(dur - 0.42)});')
    cuerpo = f"""    <div id="{pref}-escena" class="full">
{fondo_max}
{telefono(pref, vids + chr(10) + th)}
    <div id="{pref}-piso" class="full" style="background:linear-gradient(180deg,rgba(3,4,9,0) 74%,rgba(3,4,9,.92) 90%,rgba(3,4,9,1) 100%)"></div>
{extra}
{nitida}
    </div>"""
    k_top, k_bot = r(REC_H * c["brillo"][0]), r(REC_H * c["brillo"][1])
    estilo = TEL_CSS + f"""
    #b-etiqueta {{ position: absolute; left: {PH_X - 40}px; width: {PH_W + 80}px; top: {PH_Y - 40}px; text-align: center; opacity: 0; }}
    #b-etiqueta .pill {{ display: inline-block; padding: 22px 38px; border-radius: 100px; background: {AZUL}; color: #fff;
                   font-size: 48px; font-weight: 700; box-shadow: 0 16px 50px rgba(31,148,234,.5); }}
    #b-etiqueta b {{ font-weight: 800; }}
    #b-etiqueta .lupa {{ display: inline-block; width: 30px; height: 30px; border: 6px solid #fff; border-radius: 50%;
                          margin-right: 16px; position: relative; top: 2px; }}
    #c-brillo {{ position: absolute; left: 14px; right: 14px; top: {k_top}px; height: {r(k_bot - k_top)}px; border-radius: 26px;
                 border: 4px solid {AZUL}; box-shadow: 0 0 50px rgba(31,148,234,.75), inset 0 0 30px rgba(31,148,234,.25); opacity: 0; }}"""
    entrada = ('    tl.fromTo("#b-escena", { scale: 1.25, opacity: 0, filter: "blur(14px)" }, { scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power4.out" }, 0);'
               if cual == "rutina" else
               '    tl.fromTo("#c-escena", { y: 1920 }, { y: 0, duration: 0.32, ease: "power3.out" }, 0);')
    js = f"""
{entrada}
{max_js(pref)}
    tl.fromTo("#{pref}-tel", {{ x: 700 }}, {{ x: 0, duration: 0.55, ease: "power3.out" }}, {r(P0 - 0.05)});
{tj}
{chr(10).join(js_extra)}"""
    return escena(cual, dur, estilo, cuerpo, js)


def esc_busca(c: dict, t: dict) -> str:
    return esc_app(c, t, "rutina")


def esc_comida(c: dict, t: dict) -> str:
    return esc_app(c, t, "comida")


def esc_cierre(c: dict, t: dict) -> str:
    ini = t["cierre0"] - 0.1
    dur = t["total"] - ini
    fin = PALABRAS[c["max"]["cierre"]][-1]["end"] + 0.1
    b1, b2 = c["badges"]
    cuerpo = f"""    <div id="z-cam" class="full">
      <video id="z-max" class="clip cover" src="assets/max/{c['max']['cierre']}.mp4" data-start="0.1" data-duration="{r(dur - 0.1)}" data-track-index="16" playsinline data-has-audio="true"></video>
    </div>
    <div id="z-velo" class="full" style="background:linear-gradient(180deg,rgba(3,4,9,.2) 0%,rgba(3,4,9,.78) 45%,rgba(3,4,9,.9) 70%);opacity:0"></div>
    <div id="z-tarjeta">
      <img id="z-logo" src="assets/brand/logo-mark.svg" alt="Fio">
      <div id="z-texto">{c['cierre_texto']}</div>
      <div id="z-badges"><img src="assets/brand/{b1}" alt=""><img src="assets/brand/{b2}" alt=""></div>
    </div>"""
    estilo = f"""
    #z-tarjeta {{ position: absolute; left: 0; right: 0; top: 760px; text-align: center; }}
    #z-logo {{ width: 520px; height: auto; display: block; margin: 0 auto; opacity: 0; }}
    #z-texto {{ margin-top: 54px; color: #fff; font-size: 48px; font-weight: 700; opacity: 0; }}
    #z-badges {{ margin-top: 40px; display: flex; gap: 28px; justify-content: center; align-items: center; opacity: 0; }}
    #z-badges img {{ height: 110px; width: auto; }}"""
    js = f"""
    tl.fromTo("#z-cam", {{ filter: "blur(20px)", scale: 1.06 }}, {{ filter: "blur(0px)", scale: 1, duration: 0.45, ease: "power3.out" }}, 0);
    tl.fromTo("#z-velo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power2.inOut" }}, {r(fin + 0.25)});
    tl.fromTo("#z-logo", {{ opacity: 0, scale: 0.85, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.4, ease: "power4.out" }}, {r(fin + 0.4)});
    tl.fromTo("#z-texto", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power4.out" }}, {r(fin + 0.7)});
    tl.fromTo("#z-badges", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power4.out" }}, {r(fin + 0.85)});"""
    return escena("cierre", dur, estilo, cuerpo, js)


# ---------------------------------------------------------------------------------------------
# Subtítulos (una sola pista)
# ---------------------------------------------------------------------------------------------

def grupos(palabras: list[dict], maxp: int = 3) -> list[list[dict]]:
    out, g = [], []
    for i, p in enumerate(palabras):
        g.append(p)
        pausa = palabras[i + 1]["start"] - p["end"] if i + 1 < len(palabras) else 9
        if len(g) >= maxp or p["text"][-1] in ".?!," or pausa >= 0.15:
            out.append(g)
            g = []
    if g:
        out.append(g)
    return out


def esc_subtitulos(c: dict, t: dict) -> str:
    dur = t["total"]
    m = c["max"]
    # (clip, tiempo raíz del inicio del video de Max, posición)
    tomas = [
        (m["busca"], t["busca0"] + 0.05, ("abajo", t["busca0"] + 0.45)),
        (m["rondas"], t["busca0"] + t["rondas_loc"], "arriba"),
        (m["comida"], t["comida0"] + 0.05, ("abajo", t["comida0"] + 0.45)),
        (m["cierre"], t["cierre0"], "abajo"),
    ]
    html, js = [], []
    n = 0
    for clip, base, pos in tomas:
        gs = grupos(PALABRAS[clip])
        for k, g in enumerate(gs):
            s = base + g[0]["start"] - 0.05
            e = base + g[-1]["end"] + 0.08
            if k + 1 < len(gs):
                e = min(e + 0.25, base + gs[k + 1][0]["start"] - 0.06)
            s = max(s, 0.15)
            lugar = pos if isinstance(pos, str) else (pos[0] if s < pos[1] else "arriba")
            gid = f"s{n}"
            spans = " ".join(f'<span class="w">{p["text"]}</span>' for p in g)
            html.append(f'    <div id="{gid}" class="grupo {lugar}">{spans}</div>')
            js.append(f'    tl.fromTo("#{gid}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "power4.out" }}, {r(s)});')
            for j, p in enumerate(g):
                js.append(f'    tl.fromTo("#{gid} .w:nth-child({j + 1})", {{ color: "#ffffff" }}, {{ color: "{AZUL}", duration: 0.05 }}, {r(base + p["start"])});')
                js.append(f'    tl.to("#{gid} .w:nth-child({j + 1})", {{ color: "#ffffff", duration: 0.05 }}, {r(base + max(p["end"], p["start"] + 0.07))});')
            js.append(f'    tl.to("#{gid}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {r(e - 0.1)});')
            js.append(f'    tl.set("#{gid}", {{ opacity: 0, visibility: "hidden" }}, {r(e)});')
            n += 1
    # subtítulos del clip (arriba, en la franja desenfocada)
    for s0, e0, txt in (c["subtitulos"] if c.get("subtitular_clip", True) else []):
        s, e = clip_a_raiz(t, s0), clip_a_raiz(t, e0)
        if s is None or e is None:
            continue
        gid = f"s{n}"
        html.append(f'    <div id="{gid}" class="grupo clipsub">{txt}</div>')
        js.append(f'    tl.fromTo("#{gid}", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.13, ease: "power4.out" }}, {r(s)});')
        js.append(f'    tl.to("#{gid}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {r(e + 0.1)});')
        js.append(f'    tl.set("#{gid}", {{ opacity: 0, visibility: "hidden" }}, {r(e + 0.2)});')
        n += 1
    estilo = f"""
    .grupo {{ position: absolute; left: 60px; right: 60px; text-align: center; color: #fff; font-weight: 800;
              letter-spacing: -0.02em; opacity: 0; text-shadow: 0 4px 24px rgba(0,0,0,.65), 0 0 2px rgba(0,0,0,.9); }}
    .grupo.abajo {{ top: 1170px; font-size: 80px; line-height: 1.05; }}
    .grupo.arriba {{ top: 196px; font-size: 64px; line-height: 1.05; }}
    .grupo.clipsub {{ top: 200px; font-size: 50px; line-height: 1.18; font-weight: 700; padding: 0 20px; }}
    .grupo.clipsub b {{ color: #8CC8F5; }}
    .w {{ display: inline-block; }}"""
    return escena("subtitulos", dur, estilo, "\n".join(html), "\n".join(js))


# ---------------------------------------------------------------------------------------------
# Raíz
# ---------------------------------------------------------------------------------------------

def efectos(c: dict, t: dict) -> list[tuple[str, float, float, dict]]:
    """(efecto, instante del golpe en el video, volumen, extras). Cada golpe tiene su causa en pantalla."""
    e = []
    g = t["gancho_fin"]
    e.append(("impacto", 0.0, 0.35, {}))                                   # el gancho arranca con un golpe
    e.append(("whoosh_inverso", g - 0.12, 0.55, {}))                       # zoom-through al clip
    for i, (_, _, mm) in enumerate(c["chips"]):
        e.append((["pop", "pop_b", "pop_c"][i], clip_a_raiz(t, mm) - 0.02, 0.5, {}))
    e.append(("glitch", t["clip0"] + PARTE1[1] - PARTE1[0], 0.3, {}))      # salto entre las dos partes del clip
    e.append(("impacto_b", clip_a_raiz(t, 24.54), 0.5, {}))                # "27 rondas"
    b0 = t["busca0"]
    e.append(("whoosh", b0 + 0.05, 0.5, {}))                               # sale el clip, entra Max
    e.append(("whoosh_agudo", b0 + P0 + 0.15, 0.45, {}))                   # entra el teléfono
    clicks = ["click", "click_b"]
    for i, x in enumerate(c["tramos_rutina"]):
        if "toque" in x:
            e.append((clicks[i % 2], b0 + a_local(x, x["toque"][0] - 0.12), 0.55, {}))
        if x.get("etiqueta"):
            e.append(("pop", b0 + x["t"] + 0.15, 0.4, {}))
        if x.get("check"):
            e.append(("ping", b0 + a_local(x, x["toque"][0] + 0.05), 0.9, {}))
    c0 = t["comida0"]
    e.append(("whoosh_grave", c0 + 0.02, 0.55, {}))                        # latigazo a la cocina
    e.append(("whoosh", c0 + P0 + 0.15, 0.4, {}))
    for i, x in enumerate(c["tramos_comida"]):
        if "toque" in x:
            e.append((clicks[i % 2], c0 + a_local(x, x["toque"][0] - 0.12), 0.55, {}))
    res = c0 + t["res_loc"] + 0.35
    e.append(("riser", res, 0.35, {"desde": 1.2, "fade": 0.25}))           # sube hasta el resultado
    e.append(("impacto_b", res, 0.55, {}))                                 # las kcal
    e.append(("brillo", res + 0.02, 0.35, {}))
    z0 = t["cierre0"]
    e.append(("whoosh_inverso", z0 + 0.05, 0.4, {}))                       # rack focus al cierre
    fin = PALABRAS[c["max"]["cierre"]][-1]["end"] + 0.1
    e.append(("impacto", z0 - 0.1 + fin + 0.45, 0.5, {}))                  # aparece el logo
    e.append(("pop_b", z0 - 0.1 + fin + 0.9, 0.4, {}))                     # aparecen las tiendas
    return e


def audios(c: dict, t: dict) -> str:
    filas = []
    for i, (nombre, golpe, vol, extra) in enumerate(efectos(c, t)):
        archivo, ataque, largo = SFX[nombre]
        desde = extra.get("desde", 0.0)
        ini = golpe - (ataque - desde)
        if ini < 0:
            desde, ini = desde - ini, 0.0
        largo = min(largo - desde, t["total"] - ini - 0.02)
        if extra.get("fade"):
            largo = min(largo, golpe - ini + 0.35)
        fade = f' data-fade-out="{extra["fade"]}"' if extra.get("fade") else ""
        filas.append(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{archivo}.mp3" data-start="{r(ini)}" '
                     f'data-duration="{r(largo)}" data-media-start="{r(desde)}" data-volume="{vol}"{fade} data-track-index="{40 + i % 6}"></audio>')
    return "\n".join(filas)


def raiz(lang: str, c: dict, t: dict) -> str:
    hosts = [
        ("gancho", 0, t["gancho_fin"] + 0.05, 1),
        ("reto", t["clip0"] - 0.05, t["clip_fin"] - t["clip0"] + 0.45, 2),
        ("busca", t["busca0"], t["busca_dur"] + 0.35, 3),
        ("comida", t["comida0"], t["comida_dur"] + 0.45, 4),
        ("cierre", t["cierre0"] - 0.1, t["total"] - t["cierre0"] + 0.1, 5),
    ]
    filas = []
    for cid, s0, d, z in hosts:
        filas.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                     f'data-start="{r(s0)}" data-duration="{r(d)}" data-track-index="{z}" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:{z}"></div>')
    filas.append(f'      <div id="subtitulos" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" '
                 f'data-start="0" data-duration="{t["total"]}" data-track-index="9" data-track-kind="captions" '
                 f'data-width="{W}" data-height="{H}" style="z-index:20"></div>')
    hosts_html = "\n".join(filas)
    return f"""<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {FONDO}; }}
      #fondo {{ position: absolute; inset: 0; background: {FONDO}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{t['total']}" data-width="{W}" data-height="{H}">
      <div id="fondo"></div>
{hosts_html}
{audios(c, t)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def sincronizar(origen: Path, destino: Path, lang: str) -> None:
    otro = "en" if lang == "es" else "es"
    for f in origen.rglob("*"):
        if f.is_dir() or f.name.startswith(otro + "_") or f"_{otro}." in f.name or f"_{otro}_" in f.name:
            continue
        d = destino / f.relative_to(origen)
        if d.exists() and d.stat().st_size == f.stat().st_size:
            continue
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, d)


def main() -> None:
    pedidos = sys.argv[1:] or list(IDIOMAS)
    for lang, c in IDIOMAS.items():
        if lang not in pedidos:
            continue
        c = json.loads(json.dumps(c))
        t = tiempos(c)
        dest = AQUI / f"edicion_{lang}"
        (dest / "compositions").mkdir(parents=True, exist_ok=True)
        sincronizar(ASSETS, dest / "assets", lang)
        for f in ("hyperframes.json", "package.json", "meta.json"):
            if (AQUI / "edicion" / f).exists() and not (dest / f).exists():
                shutil.copy(AQUI / "edicion" / f, dest / f)
        for viejo in ("rondas.html",):
            (dest / "compositions" / viejo).unlink(missing_ok=True)
        (dest / "index.html").write_text(raiz(lang, c, t), encoding="utf-8")
        for nombre, fn in (("gancho", esc_gancho), ("reto", esc_reto), ("busca", esc_busca),
                           ("comida", esc_comida), ("cierre", esc_cierre), ("subtitulos", esc_subtitulos)):
            (dest / "compositions" / f"{nombre}.html").write_text(fn(c, t), encoding="utf-8")
        rates = [round(x["rate"], 2) for x in c["tramos_rutina"]] + [round(x["rate"], 2) for x in c["tramos_comida"]]
        print(lang, json.dumps(t), "velocidades app:", rates)


if __name__ == "__main__":
    main()
