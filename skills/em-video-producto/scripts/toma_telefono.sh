# Conduce una app Android por adb con ritmo de persona y, en modo grabar, la graba con scrcpy.
# Uso:  bash toma_telefono.sh ensayo <pasos.sh>   mide coordenadas sin grabar (coordenadas.txt)
#       bash toma_telefono.sh grabar <pasos.sh>   reinstala, graba toma.mkv y anota cada toque en toques.txt
# Variables: PAQUETE (com.empresa.app), ACTIVIDAD (.MainActivity), APK (ruta), SALIDA (carpeta de tomas),
#            SCRCPY (scrcpy.exe), ADB, SERIAL, LIMITE (segundos máximos de toma, 420).
# El archivo de pasos usa: abre, marca, pausa, dedo, teclea, desliza, atras, espera, corta, anota, anota_campo, centro.
MODO="$1"; PASOS="$2"
[ -z "$MODO" ] || [ ! -f "$PASOS" ] && { echo "Uso: bash toma_telefono.sh ensayo|grabar <pasos.sh>"; exit 2; }
source "$(dirname "$0")/adb-ui.sh"
: "${PAQUETE:?Falta PAQUETE}" "${SALIDA:?Falta SALIDA}"; ACTIVIDAD="${ACTIVIDAD:-.MainActivity}"; LIMITE="${LIMITE:-420}"
mkdir -p "$SALIDA"; T="$SALIDA/toques.txt"; C="$SALIDA/coordenadas.txt"
ahora() { date +%s.%N | cut -c1-14; }
marca() { echo "$(ahora) marca $1" | tee -a "$T"; }
pausa() { sleep "$(py -3 -c "import random;print(round(random.uniform($1,$2),2))" 2>/dev/null || python3 -c "import random;print(round(random.uniform($1,$2),2))")"; }
espera() { local fin=$((SECONDS + ${2:-40})); while [ $SECONDS -lt $fin ]; do dump; grep -qE "$1" "$X" && return 0; sleep 0.6; done; echo "TIEMPO AGOTADO: $1" >&2; return 1; }
corta() { marca FALLO; taskkill //IM scrcpy.exe //F >/dev/null 2>&1 || pkill scrcpy; echo "Toma cortada: no apareció lo esperado." >&2; exit 1; }
dedo() { echo "$(ahora) toque $1 $2 ${3:-}" >> "$T"; $A -s $S shell input tap $1 $2; }
teclea() { local s="$1" i; for ((i=0; i<${#s}; i++)); do $A -s $S shell input text "${s:i:1}"; pausa 0.05 0.16; done; }
desliza() { echo "$(ahora) desliza $1 $2 $3 $4 $5" >> "$T"; $A -s $S shell input swipe $1 $2 $3 $4 $5; }
abre() { $A -s $S shell am start -n "$PAQUETE/$ACTIVIDAD" >/dev/null; marca abre; }
anota() { local p; p=$(centro "$2") || { echo "FALTA $1 ($2)" >&2; return 1; }; echo "$1 $p" | tee -a "$C"; }
anota_campo() { dump; py -3 - "$X" "$2" "$1" <<'PY' | tee -a "$C"
import re, sys, xml.etree.ElementTree as ET
ns = [n for n in ET.parse(sys.argv[1]).iter('node') if n.get('class') == 'android.widget.EditText']
x1, y1, x2, y2 = map(int, re.findall(r'\d+', ns[int(sys.argv[2]) - 1].get('bounds'))); print(sys.argv[3], (x1 + x2) // 2, (y1 + y2) // 2)
PY
}
$A -s $S shell cmd uimode night no >/dev/null; $A -s $S shell input keyevent 224
if [ -n "$APK" ]; then $A -s $S uninstall "$PAQUETE" >/dev/null; $A -s $S install "$APK" >/dev/null || { echo "No se pudo instalar $APK" >&2; exit 1; }; fi
$A -s $S shell input keyevent 3; sleep 1.5
if [ "$MODO" = grabar ]; then
  : > "$T"; "${SCRCPY:-scrcpy}" --serial $S --no-window --no-audio --max-fps 60 --video-bit-rate 24M --time-limit "$LIMITE" --record "$SALIDA/toma.mkv" >/dev/null 2>&1 &
  sleep 2.5; marca grabando; sleep 1.5
else : > "$C"; fi
source "$PASOS"
if [ "$MODO" = grabar ]; then sleep 1; taskkill //IM scrcpy.exe //F >/dev/null 2>&1 || pkill scrcpy; sleep 1.5; fi
echo TERMINADO
