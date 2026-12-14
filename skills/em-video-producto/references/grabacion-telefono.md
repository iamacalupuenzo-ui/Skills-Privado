# Grabación en el teléfono

Se lee en los pasos 2 a 4 de `protocolo-telefono.md`. Resume lo que funcionó al grabar
C-Flotas (2026-12-13) en un OnePlus 9 con Android 14 desde Windows.

## Índice

1. Herramientas
2. Preparar el teléfono
3. Ensayo: medir coordenadas sin grabar
4. La toma con ritmo de persona
5. La huella
6. Revisar la toma
7. Lo que no funciona

## 1. Herramientas

| Pieza | Qué es | Dónde |
|---|---|---|
| adb | Conduce la app y lee la pantalla (`uiautomator dump`) | SDK de Android (`platform-tools`) |
| scrcpy 5.x portable | Graba la pantalla a 60 fps en MKV | En Windows, `E:\Herramientas\scrcpy-win64-v5.1` |
| `scripts/adb-ui.sh` | `centro`, `toca`, `campo N`, `ver`, `atras` por etiquetas de accesibilidad | Este skill |
| `scripts/toma_telefono.sh` | Ensayo y toma con un archivo de pasos | Este skill |

`adb shell screenrecord` falla en el OnePlus 9 con Android 14 (segfault, código 139): usar
scrcpy. Grabar en **MKV**: si la toma se corta, el archivo sigue legible.

## 2. Preparar el teléfono

1. USB en **transferencia de archivos** con **depuración USB** activa. En modo de anclaje
   (compartir internet por USB) el teléfono no aparece en `adb devices`.
2. Internet por Wi-Fi: sin red, el mapa sale gris. Revisar que no esté en modo avión.
3. Tiempo de pantalla en 30 min (lo cambia la persona; `settings put system` está bloqueado
   en OnePlus).
4. **Modo claro**: `adb shell cmd uimode night no`. La app se instala de nuevo después de
   cambiarlo para que el primer ingreso salga en claro.
5. App desde cero: `uninstall` + `install` del APK (`pm clear` está bloqueado en OnePlus).
6. **Cuenta de demostración** del proyecto (por ejemplo, la del `main_preview.dart`); nunca
   pedir ni escribir una contraseña real (B11).

## 3. Ensayo: medir coordenadas sin grabar

Recorrer el flujo una vez con `toma_telefono.sh ensayo pasos-ensayo.sh` usando `anota` y
`anota_campo`: guarda en `coordenadas.txt` el centro de cada botón y campo. Los campos de
texto sin etiqueta se ubican por orden (`anota_campo usuario 1`). Medir el campo de
contraseña **con el teclado abierto**: sube cuando aparece.

Así la toma usa coordenadas fijas y no espera a leer la pantalla entre toques; esas esperas
irregulares son las que la hacen ver mecánica.

## 4. La toma con ritmo de persona

El archivo de pasos (ejemplo real: `examples/cflotas/pasos.sh`) usa:

| Función | Uso |
|---|---|
| `dedo X Y nombre` | Toque con registro en `toques.txt` |
| `teclea texto` | Letra por letra con pausas de 50–160 ms |
| `desliza X0 Y0 X1 Y1 MS` | Desplazamiento suave: 500–700 ms |
| `pausa A B` | Pausa al azar entre A y B s: lectura (1,2–2,2 s) o gesto (0,5–0,9 s) |
| `espera 'texto' S \|\| corta` | Espera una pantalla; si no llega, corta la toma |
| `marca nombre` | Marca de tiempo para ubicar tramos |

Mostrar la validación cuando la app la tiene (por ejemplo, tocar «Siguiente» sin marcar la
casilla y luego marcarla). Un elemento tapado por la barra inferior se toca 50 px sobre su centro.

## 5. La huella

- Avisar a Enzo **antes** de empezar: cuántas veces pondrá el dedo y en qué momento (B12).
- El guion emite un pitido y espera hasta 150 s cada huella; si no llega, `corta` detiene
  la grabación. Nunca seguir a ciegas: los pasos siguientes caen en la pantalla equivocada.
- El aviso de huella de Android (BiometricPrompt) sale **negro** en la grabación. Se corta
  del montaje y se cubre con una pausa congelada y la tarjeta «Huella reconocida».

## 6. Revisar la toma

- Duración: `ffmpeg -i toma.mkv -map 0:v -c copy -f null -` (el «File ended prematurely» es normal).
- Mosaico: `ffmpeg -i toma.mkv -vf "setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv,fps=1/3,scale=180:-1,tile=10x6" -frames:v 1 hoja.png`.
- Cambios de escena y negros (`select='gt(scene,0.08)',showinfo` y `blackdetect=d=0.5`) para
  fijar los tramos. Desfase entre el registro y el archivo: unos +1,5 s; confirmarlo con un
  toque que cambie la pantalla.
- Si falta el final (por ejemplo, el mapa tras la segunda huella), se puede tomar de otra
  toma del mismo APK: la barra de estado propia tapa la hora real.

## 7. Lo que no funciona

- **`pm clear`, `settings put system`, `svc power stayon`** en OnePlus: bloqueados.
- **ffmpeg `drawtext`** en Windows sin fontconfig: falla. Los textos van en HyperFrames.
- **Colores de scrcpy**: graba en `ycgco`; sin `setparams=…bt709` el video sale con tonos raros.
- **Git Bash y rutas `/sdcard`**: exportar `MSYS_NO_PATHCONV=1` (lo hace `adb-ui.sh`).
- **Dos guiones de toma a la vez**: el que termina mata el scrcpy del otro. Detener el anterior antes.
