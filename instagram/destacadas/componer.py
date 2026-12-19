"""Monta los íconos 3D de Antigravity sobre las portadas de las destacadas.

Lee   antigravity/elegidas/<clave>.(png|jpg)   (las que salieron de Antigravity)
Deja  antigravity/sin_fondo/<clave>.png        (recorte con transparencia)
      png3d/<variante>/<nn>-<slug>.png         (portada 1080x1920 para subir)
      preview3d.html

    uv run --python 3.12 --with "rembg[cpu]" --with pillow --with scipy componer.py

Fondo: el mismo de generar.py (carbón o tinte del color del grupo), así el
ícono 3D queda sobre la marca oscura de Fio y no sobre el gris claro.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
from rembg import new_session, remove

from generar import GRUPOS, H, W, mix

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "antigravity" / "elegidas"
CUT = ROOT / "antigravity" / "sin_fondo"

ICON_SIDE = 740  # ~70 % del círculo que recorta Instagram


def hex_rgb(h: str) -> tuple[int, int, int]:
    return tuple(int(h[i : i + 2], 16) for i in (1, 3, 5))  # type: ignore[return-value]


def fondo(accent: str, variante: str) -> Image.Image:
    if variante == "carbon":
        inner, outer = "#1A1B21", "#07080D"
    else:
        inner, outer = mix("#0C0C0D", accent, 0.30), mix("#07080D", accent, 0.10)
    a, b = hex_rgb(inner), hex_rgb(outer)
    img = Image.new("RGB", (W, H), b)
    # Degradado radial a mano: centro `inner`, a 620 px `outer`.
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    steps = 120
    for i in range(steps):
        r = 620 * (1 - i / steps)
        d.ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=round(255 * i / steps))
    mask = mask.filter(ImageFilter.GaussianBlur(8))
    img.paste(Image.new("RGB", (W, H), a), mask=mask)
    return img


def rellenar_huecos(orig: Image.Image, cut: Image.Image) -> Image.Image:
    """rembg toma por fondo lo claro de adentro (la pantalla del celular, el
    papel del portapapeles). Se cierra su máscara, se rellenan los huecos y se
    suma lo que dentro de esa silueta no es del color del fondo #E6ECF2."""
    # El color sale del original: rembg pinta de negro lo que deja transparente.
    rgb = np.asarray(orig, dtype=np.int16)
    alpha = np.asarray(cut.getchannel("A"), dtype=np.float32)
    silueta = ndimage.binary_fill_holes(
        ndimage.binary_closing(alpha > 40, structure=np.ones((3, 3)), iterations=6)
    )
    # Fondo o sombra: el mismo tono gris azulado de #E6ECF2 aunque más oscuro
    # (la sombra dentro del lazo del cordón del silbato). Se compara el color
    # normalizado, no el brillo; la pantalla y el papel crema sí pasan.
    norm = rgb / np.maximum(rgb.sum(axis=2, keepdims=True), 1)
    tono = np.abs(norm - np.array([230, 236, 242]) / 708).sum(axis=2)
    no_fondo = ndimage.binary_opening(tono > 0.03, iterations=2)
    dentro = ndimage.binary_erosion(silueta, iterations=4) & no_fondo
    final = np.maximum(alpha, dentro * 255.0)
    out = orig.convert("RGBA")
    out.putalpha(Image.fromarray(final.clip(0, 255).astype(np.uint8)))
    return out


def recorte(clave: str, session) -> Image.Image | None:
    out = CUT / f"{clave}.png"
    if out.exists():
        return Image.open(out).convert("RGBA")
    src = next((p for p in SRC.glob(f"{clave}.*")), None)
    if src is None:
        return None
    orig = Image.open(src).convert("RGB")
    cut = rellenar_huecos(orig, remove(orig, session=session))
    cut = cut.crop(cut.getbbox())
    CUT.mkdir(parents=True, exist_ok=True)
    cut.save(out)
    return cut


def main() -> None:
    session = new_session("isnet-general-use")
    hechas = []
    for n, slug, label, accent in GRUPOS:
        clave = "ig_" + slug.replace("-", "_").replace("entrenadores", "coaches")
        icon = recorte(clave, session)
        if icon is None:
            print(f"falta {clave}")
            continue
        icon.thumbnail((ICON_SIDE, ICON_SIDE), Image.LANCZOS)
        for variante in ("carbon", "tinte"):
            img = fondo(accent, variante)
            x = (W - icon.width) // 2
            y = (H - icon.height) // 2
            img.paste(icon, (x, y), icon)
            out = ROOT / "png3d" / variante / f"{n}-{slug}.png"
            out.parent.mkdir(parents=True, exist_ok=True)
            img.save(out)
        hechas.append((n, slug, label))

    def fila(v: str) -> str:
        return '<div class="row">' + "".join(
            f'<div class="h"><div class="r"><img src="png3d/{v}/{n}-{s}.png"></div><span>{l}</span></div>'
            for n, s, l in hechas
        ) + "</div>"

    (ROOT / "preview3d.html").write_text(
        f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Destacadas 3D</title>
<style>
body{{margin:0;font-family:Segoe UI,Inter,sans-serif;background:#fff;color:#0a0a0a}}
.wrap{{max-width:760px;margin:40px auto;padding:0 20px}} h2{{font-size:15px;margin:28px 0 8px}}
.row{{display:flex;gap:18px;padding:6px 2px 12px}}
.h{{display:flex;flex-direction:column;align-items:center;gap:6px}}
.r{{width:77px;height:77px;border-radius:50%;padding:3px;border:1px solid #dbdbdb;box-sizing:border-box}}
.r img{{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}}
.h span{{font-size:12px;font-weight:600}}
.dark{{background:#000;color:#fafafa;padding:16px 20px;border-radius:16px}} .dark .r{{border-color:#363636}}
</style><div class="wrap">
<h2>A · Carbón 3D</h2>{fila("carbon")}<div class="dark">{fila("carbon")}</div>
<h2>B · Tinte 3D</h2>{fila("tinte")}<div class="dark">{fila("tinte")}</div>
</div></html>""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
