# Destacadas de Instagram

Portadas 1080×1920 (se suben como historia; Instagram recorta el círculo del centro).
`python generar.py` regenera `svg/`, `png/` y `preview.html`. Variantes: `carbon` (A) y `tinte` (B).

| # | Nombre en IG | Qué va dentro |
|---|---|---|
| 01 | Cómo usar | Tutoriales cortos: escanear una comida, crear una rutina, seguir un plan, compartir el entreno. |
| 02 | Rutinas | Rutinas del catálogo y entrenamientos del día, con el enlace para abrirlas en la app. |
| 03 | Nutrición | Planes de comida, platos del catálogo, tips de macros y del factor crudo/cocido. |
| 04 | Comunidad | Reposts de usuarios que comparten su entreno o su progreso desde Fio. |
| 05 | Coaches | El panel para entrenadores: membresías, agenda, seguimiento y precios. |
| 06 | Reseñas | Capturas de reseñas de App Store y Play Store, y mensajes de usuarios. |
| 07 | Novedades | Lo nuevo de cada versión de la app. |

Colores: tokens `AppColorTokens.dark` de app_ui. Sin verde (solo marca "serie hecha").

## Versión 3D (Antigravity)

Íconos en el mismo estilo arcilla 3D de los ingredientes de la app. Prompt en `antigravity/prompt.md`;
lo generado va en `antigravity/elegidas/<clave>.jpg` (fondo plano #E6ECF2).

    uv run --python 3.12 --with "rembg[cpu]" --with pillow --with scipy componer.py

Deja el recorte en `antigravity/sin_fondo/` y las portadas en `png3d/carbon` y `png3d/tinte`
(vista previa: `preview3d.html`). Para regenerar un recorte, borra su PNG de `sin_fondo/`.

Pendiente: `ig_resenas` (la cuota semanal de Antigravity se agotó; vuelve el 2026-12-15 22:10 hora local).
