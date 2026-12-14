# Funciones para conducir la app por adb usando las etiquetas de accesibilidad.
export MSYS_NO_PATHCONV=1
A="${ADB:-adb}"   # en Windows: ADB=E:/Android/Sdk/platform-tools/adb.exe
S="${SERIAL:-$($A devices | awk 'NR>1 && $2=="device" && $1 !~ /^emulator/ {print $1; exit}')}"   # primer teléfono físico
[ -z "$S" ] && echo "No hay un teléfono conectado con depuración USB." >&2
X="${UIXML:-$TEMP/ui-app.xml}"
dump() { $A -s $S shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; $A -s $S pull /sdcard/ui.xml "$X" >/dev/null 2>&1; }
ver() { dump; grep -oE '(text|content-desc)="[^"]+"[^>]*bounds="[^"]+"' "$X" | sed -E 's/ (resource-id|class|package|checkable|clickable|enabled|focusable|focused|scrollable|long-clickable|password|selected|index|drawing-order|display-id)="[^"]*"//g'; }
centro() { # $1 = texto exacto o regex de text/content-desc; devuelve "x y" del primer elemento
  dump; py -3 - "$X" "$1" <<'PY'
import re, sys, xml.etree.ElementTree as ET
t = ET.parse(sys.argv[1]); pat = re.compile(sys.argv[2], re.S)
for n in t.iter('node'):
    for k in ('text', 'content-desc', 'hint'):
        v = n.get(k) or ''
        if v and pat.fullmatch(v):
            x1, y1, x2, y2 = map(int, re.findall(r'\d+', n.get('bounds'))); print((x1 + x2) // 2, (y1 + y2) // 2); sys.exit()
sys.exit(1)
PY
}
toca() { local p; p=$(centro "$1") || { echo "NO ENCONTRADO: $1" >&2; return 1; }; $A -s $S shell input tap $p; }
escribe() { $A -s $S shell input text "$1"; }
atras() { $A -s $S shell input keyevent 4; }
campo() { # toca el N-ésimo EditText visible (1 = usuario, 2 = contraseña)
  dump; local p; p=$(py -3 - "$X" "$1" <<'PY'
import re, sys, xml.etree.ElementTree as ET
ns = [n for n in ET.parse(sys.argv[1]).iter('node') if n.get('class') == 'android.widget.EditText']
x1, y1, x2, y2 = map(int, re.findall(r'\d+', ns[int(sys.argv[2]) - 1].get('bounds'))); print((x1 + x2) // 2, (y1 + y2) // 2)
PY
) || return 1; $A -s $S shell input tap $p; }
borra() { $A -s $S shell input keyevent 123; for i in $(seq 1 ${1:-20}); do $A -s $S shell input keyevent 67; done; }
