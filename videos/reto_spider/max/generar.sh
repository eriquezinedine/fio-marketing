#!/usr/bin/env bash
# Genera las frases de Max (frases.tsv) con Seedance 2.0 Mini. Salta las que ya existen.
cd "$(dirname "$0")/../../.."   # fio_marketing
D=videos/reto_spider/max
while IFS=$'\t' read -r id escena dur lang linea; do
  [ -f "$D/$id.mp4" ] && continue
  if [ "$lang" = es ]; then voz="neutral Latin American Spanish"; else voz="general American English, casual"; fi
  if [ "$escena" = gym ]; then lugar="in a busy gym"; amb="gym ambience"; else lugar="in a bright home kitchen"; amb="quiet kitchen ambience"; fi
  P="Vertical handheld smartphone video $lugar. The man in the image (Max) looks straight into the camera and immediately starts talking, like a fitness TikTok creator: fast, natural conversational pace, no pauses, upbeat and confident, warm male voice, $voz. He says exactly this line ONCE and nothing else: \"$linea\" Then he stops talking, smiles and keeps looking at the camera in silence until the video ends; he never repeats any word. The app name Fio is pronounced FEE-oh. Accurate lip sync, natural small hand gestures and head movement, slight handheld camera movement, $amb very low in the background. No music, no subtitles, no text on screen."
  python tools/apimart_video.py "$P" -o "$D/$id.mp4" --imagen "$D/escena_$escena.png" --modelo seedance-mini --dur "$dur" > "$D/$id.log" 2>&1 &
  sleep 2
done < "$D/frases.tsv"
wait
for f in $D/*.log; do echo "$(basename $f): $(tail -n 1 $f)"; done
