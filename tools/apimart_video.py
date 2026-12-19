"""CLI mínima para generar video con APIMart (Veo 3.1, Seedance 2.0, Kling).

    python tools/apimart_video.py "prompt" -o salida.mp4 --imagen max.png
                                  [--modelo veo|veo-hq|seedance|kling]
                                  [--dur 8] [--ratio 9:16] [--res 720p] [--sin-audio]

POST /v1/videos/generations devuelve un task_id; se consulta
GET /v1/tasks/{id} hasta que termina y se descarga el video (la URL caduca).
Solo usa la librería estándar. Reutiliza el token y helpers de apimart.py.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from apimart import API, pedir, token  # noqa: E402

MODELOS = {
    "veo": "veo3.1-fast-official",
    "veo-hq": "veo3.1-quality-official",
    "seedance": "seedance-2.0",
    "seedance-mini": "seedance-2.0-mini",
    "kling": "kling-v3-omni",
}


def subir(path: str) -> str:
    """Sube la imagen a APIMart (3 días, gratis) y devuelve su URL pública.
    Los modelos de video no aceptan data: URI."""
    import mimetypes
    import uuid
    boundary = uuid.uuid4().hex
    p = Path(path)
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
            f"filename=\"{p.name}\"\r\nContent-Type: {mime}\r\n\r\n").encode()
    body += p.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        f"{API}/uploads/images?retention_days=3", data=body, method="POST",
        headers={"Authorization": f"Bearer {token()}", "User-Agent": "fio-marketing/1.0",
                 "Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["url"]


def cuerpo(a: argparse.Namespace) -> dict:
    m = MODELOS[a.modelo]
    img = subir(a.imagen) if a.imagen else None
    if a.modelo.startswith("veo"):
        b = {"model": m, "prompt": a.prompt, "duration": a.dur, "aspect_ratio": a.ratio,
             "resolution": a.res, "generate_audio": not a.sin_audio}
        if img:
            b["first_frame_image"] = img
        return b
    if a.modelo.startswith("seedance"):
        b = {"model": m, "prompt": a.prompt, "duration": a.dur, "size": a.ratio,
             "resolution": a.res, "generate_audio": not a.sin_audio}
        if img:
            b["image_with_roles"] = [{"url": img, "role": "first_frame"}]
        return b
    b = {"model": m, "prompt": a.prompt, "duration": a.dur, "aspect_ratio": a.ratio,
         "mode": "pro" if a.res == "1080p" else "std", "audio": not a.sin_audio}
    if img:
        b["image_with_roles"] = [{"url": img, "role": "first_frame"}]
    return b


def url_de(result: dict) -> str:
    vids = result.get("videos") or []
    for v in vids:
        u = v.get("url") if isinstance(v, dict) else v
        if isinstance(u, list):
            u = u[0]
        if u:
            return u
    sys.exit("Sin URL en el resultado: " + json.dumps(result)[:500])


def main() -> None:
    ap = argparse.ArgumentParser(description="Genera un video con APIMart.")
    ap.add_argument("prompt")
    ap.add_argument("-o", "--salida", required=True)
    ap.add_argument("--imagen", help="primer cuadro (png/jpg)")
    ap.add_argument("--modelo", default="veo", choices=MODELOS)
    ap.add_argument("--dur", type=int, default=8)
    ap.add_argument("--ratio", default="9:16")
    ap.add_argument("--res", default="720p")
    ap.add_argument("--sin-audio", action="store_true")
    a = ap.parse_args()

    r = pedir("POST", f"{API}/videos/generations", cuerpo(a))
    task = r["data"][0]["task_id"]
    print("task", task, flush=True)
    while True:
        time.sleep(10)
        d = pedir("GET", f"{API}/tasks/{task}")["data"]
        print(d.get("status"), d.get("progress"), flush=True)
        if d["status"] == "completed":
            break
        if d["status"] in ("failed", "cancelled"):
            sys.exit("Falló: " + json.dumps(d.get("error"))[:500])
    url = url_de(d["result"])
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "fio-marketing/1.0"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        Path(a.salida).write_bytes(resp.read())
    print("ok", a.salida, "costo", d.get("cost"), d.get("credits_cost"))


if __name__ == "__main__":
    main()
