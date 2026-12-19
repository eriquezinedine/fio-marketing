#!/usr/bin/env bash
# Fotos cenitales de los platos, misma mesa y luz, con Nano Banana Pro.
cd "$(dirname "$0")/../../.."   # fio_marketing
D=videos/comparativa_calorias/platos
BASE="Professional overhead top-down food photograph, shot straight from above, on the same light oak wooden table, soft natural window light from the left, realistic and appetizing, natural colors, the food centered in the middle of the frame with plenty of wooden table visible around it. Portrait 3:4. No hands, no people, no text, no logos, no brands, no labels, no packaging text."
while IFS=$'\t' read -r id sujeto; do
  [ -f "$D/$id.png" ] && continue
  python tools/apimart.py "$BASE Subject: $sujeto" -o "$D/$id.png" --modelo nano --ratio 3:4 --res 2K > "$D/$id.log" 2>&1 &
  sleep 2
done <<'L'
concha_cafe	one Mexican pan dulce concha (sweet bread with a white sugar shell pattern) on a small white plate, next to a white ceramic cup of cafe con leche
huevos_frijoles_tortillas	a white plate with scrambled eggs (three eggs), a portion of refried black beans and two folded warm corn tortillas
refresco_600	a 600 ml plastic bottle of dark cola soda with a plain red unprinted label and a glass of cola with ice cubes next to it
pechuga_ensalada	a white plate with a sliced grilled chicken breast and a fresh green salad with tomato, cucumber and lettuce
papas_bolsa	an open plain silver unbranded snack bag of potato chips with some chips spilled onto the table
yogur_fruta_almendras	a bowl of thick Greek yogurt topped with fresh strawberries, blueberries, banana slices and a handful of almonds
dona_latte	one glazed donut on a small white plate next to a latte in a white ceramic cup with latte art
L
wait
for f in $D/*.log; do echo "$(basename $f): $(tail -n 1 $f)"; done
