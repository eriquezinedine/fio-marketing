#!/usr/bin/env bash
# Regenera las referencias de Vale a partir del retrato maestro.
# Uso: bash influencer/vale/generar_referencias.sh   (desde fio_marketing/)
R=influencer/vale/referencias
ADN="$(sed -n '52p' influencer/vale/personaje.md) Use the attached photo as the exact identity reference: same face, same person."
gen() { python tools/apimart.py "$ADN $2" -o "$R/$1" --modelo nano --ratio "$3" --res 2K --ref "$R/01_maestro.png" > "$R/${1%.png}.log" 2>&1; tail -1 "$R/${1%.png}.log"; }
[ -f "$R/03_cuerpo_completo.png" ] || gen 03_cuerpo_completo.png "Full body shot standing in a dark modern gym with cool blue light and light haze, confident relaxed pose with arms crossed, black sports top, black leggings, black zip-up training jacket with thin electric blue (#1F94EA) details open over the top, black training shoes. Dumbbell rack softly blurred behind. No text, no logos, no green lighting." 4:5 &
[ -f "$R/04_selfie_9x16.png" ] || gen 04_selfie_9x16.png "Vertical 9:16 video frame: she is talking directly to the camera like a social media creator, front-facing phone camera at eye level, framed from mid-torso up, centered, mouth slightly open mid-sentence, expressive hand gesture, in a dark modern gym with cool blue ambient light and soft bokeh behind her. Natural, candid. No text, no logos." 9:16 &
[ -f "$R/05_cocina.png" ] || gen 05_cocina.png "In a bright modern kitchen with natural daylight, she holds a smartphone in one hand pointing it at a healthy bowl of rice, grilled chicken, avocado and vegetables on the counter, as if photographing it, smiling at the camera. Wearing a black sports top and black zip-up jacket with thin blue details. The phone screen is not visible. No text, no logos." 4:5 &
[ -f "$R/06_expresiones.png" ] || gen 06_expresiones.png "Character expression sheet on a plain dark charcoal background: a 2x3 grid of six head-and-shoulders shots of the exact same woman with different expressions: big laugh, surprised, thinking with hand on chin, determined and focused, winking, pointing at the viewer. Consistent lighting, same hair and earrings in every panel. No text, no labels, no logos." 3:2 &
wait
