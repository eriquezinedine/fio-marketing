"""Genera las portadas de destacadas de Instagram de Fio.

Salida (junto a este archivo):
  svg/<variante>/<nn>-<slug>.svg   1080x1920, lista para subir como historia
  png/<variante>/<nn>-<slug>.png   render con Chrome headless
  preview.html                     perfil simulado con las dos variantes

Uso: python generar.py   (necesita Chrome en la ruta de abajo)

Colores: AppColorTokens.dark de fio/packages/app_ui. El mint (verde) no se
usa: en Fio solo marca "serie hecha".
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

INK = "#FAFAFA"
W, H = 1080, 1920
CX, CY = W / 2, H / 2

# Tokens dark de app_ui
HOT = "#F0744D"
CARBS = "#D9975C"
PROTEIN = "#E47070"
FAT = "#6FA0D4"
YELLOW = "#E0BE55"
GLOW = "#1F94EA"  # halo de fio-web


def star(cx: float, cy: float, r: float, inner: float = 0.48) -> str:
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def sparkle(cx: float, cy: float, r: float) -> str:
    k = r * 0.16
    return (
        f"M{cx},{cy - r} C{cx + k},{cy - k} {cx + k},{cy - k} {cx + r},{cy} "
        f"C{cx + k},{cy + k} {cx + k},{cy + k} {cx},{cy + r} "
        f"C{cx - k},{cy + k} {cx - k},{cy + k} {cx - r},{cy} "
        f"C{cx - k},{cy - k} {cx - k},{cy - k} {cx},{cy - r} Z"
    )


S = f'stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"'

# Cada ícono se dibuja en una caja de 200x200. `bg` es el color de fondo del
# círculo, para tapar lo que queda detrás de un trazo.
ICONS = {
    "como-usar": lambda a, bg: f"""
      <rect x="58" y="18" width="84" height="164" rx="22" {S}/>
      <path d="M88 78 L124 100 L88 122 Z" fill="{a}" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
      <line x1="88" y1="160" x2="112" y2="160" {S} stroke-width="9"/>""",
    "rutinas": lambda a, bg: f"""
      <rect x="52" y="93" width="96" height="14" rx="7" fill="{INK}"/>
      <rect x="40" y="50" width="20" height="100" rx="10" fill="{a}"/>
      <rect x="140" y="50" width="20" height="100" rx="10" fill="{a}"/>
      <rect x="16" y="70" width="16" height="60" rx="8" fill="{INK}"/>
      <rect x="168" y="70" width="16" height="60" rx="8" fill="{INK}"/>""",
    "nutricion": lambda a, bg: f"""
      <circle cx="72" cy="90" r="20" fill="{a}"/>
      <circle cx="104" cy="78" r="25" fill="{a}" opacity="0.8"/>
      <circle cx="134" cy="92" r="17" fill="{a}"/>
      <path d="M26 104 H174 C174 146 142 172 100 172 C58 172 26 146 26 104 Z" fill="{bg}" {S}/>
      <path d="M150 52 L176 26" {S} stroke-width="10"/>""",
    "comunidad": lambda a, bg: f"""
      <path d="M58 34 H142 C160 34 172 46 172 64 V116 C172 134 160 146 142 146 H96 L64 172 V146 H58 C40 146 28 134 28 116 V64 C28 46 40 34 58 34 Z" {S}/>
      <path d="M100 124 C84 112 70 102 70 86 C70 76 78 68 88 68 C94 68 98 71 100 75 C102 71 106 68 112 68 C122 68 130 76 130 86 C130 102 116 112 100 124 Z" fill="{a}"/>""",
    "entrenadores": lambda a, bg: f"""
      <rect x="44" y="36" width="112" height="144" rx="18" {S}/>
      <rect x="74" y="22" width="52" height="30" rx="12" fill="{INK}"/>
      <circle cx="74" cy="90" r="8" fill="{a}"/>
      <circle cx="74" cy="122" r="8" fill="{a}"/>
      <circle cx="74" cy="154" r="8" fill="{a}" opacity="0.45"/>
      <line x1="96" y1="90" x2="130" y2="90" {S} stroke-width="10"/>
      <line x1="96" y1="122" x2="130" y2="122" {S} stroke-width="10"/>
      <line x1="96" y1="154" x2="118" y2="154" {S} stroke-width="10" opacity="0.45"/>""",
    "resenas": lambda a, bg: f"""
      <path d="{star(100, 84, 54)}" fill="{a}" stroke="{a}" stroke-width="8" stroke-linejoin="round"/>
      <path d="{star(28, 140, 22)}" fill="none" {S} stroke-width="8"/>
      <path d="{star(172, 140, 22)}" fill="none" {S} stroke-width="8"/>
      <line x1="70" y1="170" x2="130" y2="170" {S} stroke-width="10"/>""",
    "novedades": lambda a, bg: f"""
      <path d="{sparkle(88, 112, 70)}" fill="{INK}"/>
      <path d="{sparkle(154, 48, 30)}" fill="{a}"/>
      <circle cx="160" cy="150" r="9" fill="{a}" opacity="0.7"/>""",
}

GRUPOS = [
    ("01", "como-usar", "Cómo usar", YELLOW),
    ("02", "rutinas", "Rutinas", HOT),
    ("03", "nutricion", "Nutrición", CARBS),
    ("04", "comunidad", "Comunidad", PROTEIN),
    ("05", "entrenadores", "Coaches", FAT),
    ("06", "resenas", "Reseñas", YELLOW),
    ("07", "novedades", "Novedades", GLOW),
]


def mix(hex_a: str, hex_b: str, t: float) -> str:
    a = [int(hex_a[i : i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex_b[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def cover(slug: str, accent: str, variante: str) -> str:
    # Instagram recorta un círculo del centro de la historia; el ícono vive
    # en ~50% del ancho para que se lea a 64 px en el perfil.
    if variante == "carbon":
        inner, outer = "#1A1B21", "#07080D"
        ring = '<circle cx="540" cy="960" r="470" fill="none" stroke="#FFFFFF" stroke-opacity="0.07" stroke-width="4"/>'
    else:  # "tinte": fondo del color del grupo, muy oscuro
        inner, outer = mix("#0C0C0D", accent, 0.30), mix("#07080D", accent, 0.10)
        ring = f'<circle cx="540" cy="960" r="470" fill="none" stroke="{accent}" stroke-opacity="0.22" stroke-width="4"/>'
    bg_mid = inner
    scale = 2.7
    icon = ICONS[slug](accent, bg_mid)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <radialGradient id="g" cx="540" cy="960" r="620" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{inner}"/>
      <stop offset="1" stop-color="{outer}"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="{outer}"/>
  <circle cx="540" cy="960" r="620" fill="url(#g)"/>
  {ring}
  <g transform="translate({CX - 100 * scale} {CY - 100 * scale}) scale({scale})">{icon}
  </g>
</svg>
"""


def render(svg_path: Path, png_path: Path) -> None:
    png_path.parent.mkdir(parents=True, exist_ok=True)
    html = png_path.with_suffix(".tmp.html")
    html.write_text(
        f'<html><body style="margin:0;background:#000">{svg_path.read_text(encoding="utf-8")}</body></html>',
        encoding="utf-8",
    )
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         f"--screenshot={png_path}", f"--window-size={W},{H}", html.as_uri()],
        check=True, capture_output=True,
    )
    html.unlink()


def preview() -> None:
    def fila(variante: str) -> str:
        items = "".join(
            f'<div class="h"><div class="r"><img src="png/{variante}/{n}-{s}.png"></div><span>{label}</span></div>'
            for n, s, label, _ in GRUPOS
        )
        return f'<div class="row">{items}</div>'

    html = f"""<!doctype html><html lang="es"><meta charset="utf-8">
<title>Destacadas de Fio</title>
<style>
body{{margin:0;font-family:-apple-system,Segoe UI,Inter,sans-serif;background:#fff;color:#0a0a0a}}
.wrap{{max-width:760px;margin:40px auto;padding:0 20px}}
h2{{font-size:15px;margin:36px 0 4px}} p{{margin:0 0 16px;color:#666;font-size:13px}}
.row{{display:flex;gap:18px;overflow-x:auto;padding:6px 2px 12px}}
.h{{display:flex;flex-direction:column;align-items:center;gap:6px;flex:0 0 auto}}
.r{{width:77px;height:77px;border-radius:50%;padding:3px;border:1px solid #dbdbdb;box-sizing:border-box}}
.r img{{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}}
.h span{{font-size:12px;font-weight:600}}
.dark{{background:#000;color:#fafafa;padding:16px 20px;border-radius:16px}}
.dark .r{{border-color:#363636}} .dark p{{color:#a8a8a8}}
</style>
<div class="wrap">
<h2>A · Carbón</h2><p>Fondo negro azulado de la marca, ícono blanco y un acento del color de cada grupo.</p>
{fila("carbon")}
<div class="dark">{fila("carbon")}</div>
<h2>B · Tinte</h2><p>Cada grupo con su color muy oscuro de fondo: más fácil de distinguir de un vistazo.</p>
{fila("tinte")}
<div class="dark">{fila("tinte")}</div>
</div></html>"""
    (ROOT / "preview.html").write_text(html, encoding="utf-8")


def main() -> None:
    for variante in ("carbon", "tinte"):
        for n, slug, _, accent in GRUPOS:
            svg = ROOT / "svg" / variante / f"{n}-{slug}.svg"
            svg.parent.mkdir(parents=True, exist_ok=True)
            svg.write_text(cover(slug, accent, variante), encoding="utf-8")
            render(svg, ROOT / "png" / variante / f"{n}-{slug}.png")
    preview()


if __name__ == "__main__":
    main()
