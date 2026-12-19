#!/usr/bin/env bash
# Graba la pantalla del emulador mientras ejecuta toques, y anota cada toque.
# Uso: grabar.sh <nombre> <pasos>   (pasos: "tap X Y PAUSA" o "swipe X1 Y1 X2 Y2 MS PAUSA" o "wait S", uno por línea)
export MSYS_NO_PATHCONV=1
N=$1; PASOS=$2; D=$(dirname "$0")/grabaciones
adb shell screenrecord --bit-rate 16000000 --size 1080x2404 --time-limit 170 /sdcard/$N.mp4 &
REC=$!; sleep 1.5; T0=$(date +%s.%N)
: > "$D/$N.toques.txt"
while read -r a b c d e f g; do
  [ -z "$a" ] && continue
  t=$(awk -v a="$(date +%s.%N)" -v b="$T0" "BEGIN{printf \"%.2f\", a-b+1.5}")
  case $a in
    tap) echo "$t tap $b $c" >> "$D/$N.toques.txt"; adb shell input tap $b $c </dev/null; sleep $d;;
    swipe) echo "$t swipe $b $c $d $e" >> "$D/$N.toques.txt"; adb shell input swipe $b $c $d $e $f </dev/null; sleep $g;;
    wait) sleep $b;;
  esac
done < "$PASOS"
sleep 1; adb shell pkill -INT screenrecord; wait $REC 2>/dev/null; sleep 2
adb pull /sdcard/$N.mp4 "$D/$N.mp4" | tail -1
