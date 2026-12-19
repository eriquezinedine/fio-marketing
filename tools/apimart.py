"""CLI mínima para generar imágenes con APIMart (api.apimart.ai).

El token se lee de APIMART_API_KEY o del .env de fio_marketing.

    python tools/apimart.py "prompt" -o salida.png [--modelo nano|gpt|seedream]
                            [--ratio 4:5] [--res 2K] [--ref imagen.jpg ...]

La API es asíncrona: POST /v1/images/generations devuelve un task_id y se
consulta GET /v1/tasks/{id} hasta que termina. Las URL de resultado caducan
(24–72 h), así que el script descarga la imagen al terminar.
Solo usa la librería estándar.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.apimart.ai/v1"
ROOT = Path(__file__).resolve().parent.parent

MODELOS = {
    "nano": "gemini-3-pro-image-preview",  # Nano Banana Pro, ~US$0.11 (2K)
    "gpt": "gpt-image-2",                  # GPT Image 2, ~US$0.015 (2K)
    "seedream": "seedream-5-0-pro",        # sin 4:5; usar 3:4
}


def token() -> str:
    if key := os.environ.get("APIMART_API_KEY"):
        return key
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("APIMART_API_KEY="):
                return line.split("=", 1)[1].strip()
    sys.exit("Falta APIMART_API_KEY (variable de entorno o fio_marketing/.env).")


def pedir(method: str, url: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(
        url,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {token()}", "Content-Type": "application/json",
                 "User-Agent": "fio-marketing/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")


def data_uri(path: str) -> str:
    mime = mimetypes.guess_type(path)[0] or "image/png"
    return f"data:{mime};base64,{base64.b64encode(Path(path).read_bytes()).decode()}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Genera una imagen con APIMart.")
    ap.add_argument("prompt")
    ap.add_argument("-o", "--salida", required=True)
    ap.add_argument("--modelo", default="nano", choices=MODELOS)
    ap.add_argument("--ratio", default="1:1")
    ap.add_argument("--res", default="2K")
    ap.add_argument("--ref", nargs="*", default=[], help="imágenes de referencia")
    a = ap.parse_args()

    body = {"model": MODELOS[a.modelo], "prompt": a.prompt, "n": 1, "size": a.ratio,
            "resolution": a.res.lower() if a.modelo == "gpt" else a.res.upper()}
    if a.ref:
        body["image_urls"] = [data_uri(p) for p in a.ref]

    r = pedir("POST", f"{API}/images/generations", body)
    task = r["data"][0]["task_id"]
    print(f"tarea {task}", flush=True)

    for _ in range(120):
        time.sleep(6)
        t = pedir("GET", f"{API}/tasks/{task}")
        t = t.get("data", t)
        estado = t.get("status")
        if estado in ("completed", "success"):
            url = t["result"]["images"][0]["url"]
            url = url[0] if isinstance(url, list) else url
            out = Path(a.salida)
            out.parent.mkdir(parents=True, exist_ok=True)
            urllib.request.urlretrieve(url, out)
            print(f"listo: {out} (costo {t.get('cost', '?')})")
            return
        if estado in ("failed", "error", "cancelled"):
            sys.exit(f"falló: {json.dumps(t.get('error'), ensure_ascii=False)}")
        print(f"  {estado} {t.get('progress', '')}", flush=True)
    sys.exit("Tiempo de espera agotado.")


if __name__ == "__main__":
    main()
