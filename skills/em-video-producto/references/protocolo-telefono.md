# Protocolo TELÉFONO: demostración vertical de una app (o de un sitio en el teléfono)

Para el sitio web en vertical se sigue el mismo protocolo grabando Chrome del teléfono en
vez de la app: los pasos de `adb` son iguales y el paquete es `com.android.chrome`.

## Índice

1. Datos de partida
2. Preparar el teléfono
3. Ensayo
4. Toma
5. Montaje
6. Composición
7. Música, revisión y render

## 1. Datos de partida

Reunir, sin preguntar lo que ya esté en la conversación:

- APK de prueba (o URL del sitio), paquete y actividad (`aapt dump badging` o el `AndroidManifest`).
- Flujo a mostrar, en orden, con los momentos clave para acercar (campos, validaciones, avisos).
- Cuenta de demostración (B11) y si hay huella: cuántas veces y cuándo (B12).
- Carpeta del proyecto: la que indique el encargo o, por defecto, `E:\Videos\<PRODUCTO>` (B18) con `scripts/`, `tomas/`, `edicion/` y `video/`.

## 2. Preparar el teléfono

Guía: `grabacion-telefono.md`, secciones 1 y 2. Confirmar con `adb devices` antes de seguir.

## 3. Ensayo

Escribir `pasos-ensayo.sh` con `anota`/`anota_campo` y correr
`bash scripts/toma_telefono.sh ensayo pasos-ensayo.sh` (`grabacion-telefono.md`, sección 3).
Con `coordenadas.txt`, escribir `pasos.sh` con `dedo`, `teclea`, `desliza`, `pausa`,
`espera … || corta` y `marca` (ejemplo: `examples/cflotas/pasos.sh`).

## 4. Toma

1. Avisar a Enzo: la app se reinstala, cuánto dura y cuándo pone el dedo (B12).
2. `PAQUETE=… APK=… SALIDA=tomas SCRCPY=… bash scripts/toma_telefono.sh grabar pasos.sh`
   en segundo plano; queda `tomas/toma.mkv` y `tomas/toques.txt`.
3. Revisar con mosaico, escenas y negros (`grabacion-telefono.md`, sección 6). Si `corta`
   detuvo la toma o falta un tramo, repetir; nunca entregar una toma rota.

## 5. Montaje

Copiar `templates/montaje.json`, fijar los tramos desde las escenas y las marcas, con
velocidad 1,0–1,35×, y `congelar` 1,4 s al final de cada tramo que termina en huella.
`python scripts/montar_toma.py montaje.json` → `edicion/montaje.mp4` y `montaje.json` con
los tiempos de cada tramo y los toques. Revisar el mosaico del montaje.

## 6. Composición

1. `npx hyperframes init video` (skill `hyperframes-cli`); copiar
   `templates/composicion-vertical.html` como `index.html` y los recursos que lista su cabecera.
2. Copiar el montaje a `assets/app.mp4` y el marco del teléfono (`estilo-telefono.md`, sección 3).
3. Reemplazar los marcadores; títulos, acercamientos, modos de barra y tarjetas de huella
   con los tiempos de `edicion/montaje.json` + 1,4 s (inicio del video de la app).
4. `python scripts/insertar_toques.py index.html ../edicion/montaje.json`.
5. Guía de estilo: `estilo-telefono.md` y `marca-y-musica.md`.

## 7. Música, revisión y render

1. Música a la duración exacta (`marca-y-musica.md`).
2. `python scripts/validar_composicion.py index.html`, `npx hyperframes check` y
   `snapshot` en los momentos clave; mirar los cuadros: barra legible, toques en su lugar,
   acercamientos sobre el componente, cierre solo con los ojitos (B10).
3. `npx hyperframes render --quiet --fps 60 --quality delivery -o ../<PRODUCTO>-<flujo>-vertical-v1.mp4`
   con `DO_NOT_TRACK=1`; cada ajuste con el número siguiente (B9).
4. Comprobar con `ffprobe` (1080 × 1920, 60 fps, duración) y `volumedetect`.
