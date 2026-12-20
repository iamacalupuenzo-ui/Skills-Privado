---
name: em-video-producto
description: >
  Produce videos de producto con calidad de estudio: el antes y después de un sitio web
  o su recorrido de arriba abajo (horizontal, para el cliente), los tutoriales paso a
  paso de una plataforma web (guía con voz en off, recuadros numerados y música muy
  baja) y la demostración de una app o un sitio en el teléfono (vertical, para Instagram
  y WhatsApp). Graba con ritmo de persona (Chrome sin interfaz en segundo plano, Chrome
  al frente o scrcpy en el teléfono), monta casi a velocidad real, compone en
  HyperFrames con marco real del teléfono, toques visibles, acercamientos, la marca de
  enke y música propia, y renderiza el MP4. Usar cuando pidan "haz el video del antes y
  después", "haz el recorrido del home", "haz los videos tutoriales de la plataforma",
  "graba la app para un video", "haz un video vertical del sitio para Instagram" o
  "ajusta el video". No diseña ni publica el sitio o la app, ni hace videos de otro tipo
  (usa hyperframes).
metadata:
  version: "2.4.0"
---

# Videos de producto

Un solo skill para los videos que muestran un producto: comparten marca, música, estilo
de movimiento y revisión, y cambian la forma de grabar y el formato. Se apoya en los
skills `hyperframes` y `hyperframes-cli`, que se usan con su nombre original.

## Verificación de arranque

1. `npx hyperframes --version` responde y los skills `hyperframes` y `hyperframes-cli`
   están instalados (si no, `npx hyperframes skills update`); `ffmpeg -version` responde.
2. Web: sitio publicado → `playwright-core` en el proyecto; vista previa en borrador →
   Chrome abierto y `powershell`. Teléfono: `adb devices` lo
   muestra como `device` y scrcpy está disponible (`references/grabacion-telefono.md`).
3. Exportar `DO_NOT_TRACK=1` antes de usar la CLI de HyperFrames.
4. Si algo falta, detener solo el paso afectado y decir qué falta.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `WEB` | «antes y después», «mejoras del sitio», video horizontal para el cliente | `references/protocolo-web.md` |
| `RECORRIDO` | «recorrido del home», «video del sitio de arriba abajo», animaciones y hovers sin «antes» | `references/protocolo-recorrido.md` |
| `TUTORIAL` | «videos tutoriales», «video de guía o capacitación», «paso a paso para estudiantes o docentes», con voz en off | `references/protocolo-tutorial.md` |
| `TELÉFONO` | «video de la app», «graba el flujo en el teléfono», «vertical para Instagram o WhatsApp», sitio en el teléfono | `references/protocolo-telefono.md` |
| `AJUSTAR` | «cambia el video», «la barra se ve cortada», «quita la palabra», hay un `index.html` previo | `references/protocolo-ajustar.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al grabar el sitio en el computador | `references/grabacion-web.md` |
| Al grabar en el teléfono (ensayo, toma, huella) | `references/grabacion-telefono.md` |
| Al componer o revisar el video web | `references/estilo-web.md` |
| Al montar, componer o revisar el video vertical | `references/estilo-telefono.md` |
| Entrada, cierre y música (los dos formatos) | `references/marca-y-musica.md` |
| Para animar una interfaz simulada en vez de grabarla | skill `stageshow` (de terceros) |
| Ante un atajo dudoso | `references/reglas.md` |

Plantillas en `templates/` (web, recorrido, tutorial, vertical y montaje); ejemplos reales en `examples/geamedic/`, `examples/ivendario/` y `examples/cflotas/`.

## Scripts

```bash
# Web: fotografiar_sitio.mjs, grabar_ventana.ps1 y unir_tramos.mjs (uso en grabacion-web.md)
node scripts/grabar_sitio.mjs <url> <guion.txt> <salida> [ensayo]   # sin pantalla (protocolo-recorrido.md)
node scripts/grabar_tutorial.mjs <url> <guion.txt> <salida> [ensayo]   # tutorial: escribe, clic por texto, cuentas
node scripts/voz_kokoro.mjs <frases.txt> <carpeta>     # voz en off local (Kokoro ef_dora)
node scripts/armar_tutorial.mjs <video> <plantilla>    # video.json → index.html; adelanta la voz 0,5 s
bash scripts/toma_telefono.sh ensayo|grabar <pasos.sh>     # usa scripts/adb-ui.sh
python scripts/montar_toma.py <montaje.json>     # "fundido": 0 para un recorrido continuo
python scripts/insertar_toques.py <index.html> <montaje.json> [--inicio 1.4]
node scripts/componer_musica_animada.mjs <salida.wav> <segundos>   # o componer_musica_dembow.mjs / componer_musica.mjs (calma)
python scripts/validar_composicion.py index.html [--sin-musica]   # Windows: py -3; pruebas: -m unittest discover -s tests
```

## Reglas de bloqueo

Detalle en `references/reglas.md`.

- **B1** — Sitio publicado: grabar sin pantalla (`grabar_sitio.mjs`). Con `grabar_ventana.ps1`, Chrome al frente y aviso previo.
- **B2** — Fotografiar el sitio publicado antes de publicar la versión nueva.
- **B3** — No cambiar la pestaña ni la página del usuario por él.
- **B4** — No publicar el sitio para grabarlo; solo si Enzo lo pide.
- **B5** — Textos pequeños: frase de 46 px (opcional), títulos de 32 px en web y 36 px en vertical.
- **B6** — El cierre lleva solo logos, sin texto: en vertical, solo los ojitos de enke.
- **B7** — Música propia o CC0; no crear cuentas ni usar Pixabay.
- **B8** — Avisar antes de entregar si aparecen personas, niños o historias sin autorización.
- **B9** — Cada ajuste se renderiza con un número nuevo; nunca sobre el MP4 anterior.
- **B10** — No entregar sin `validar_composicion.py`, `check` y `snapshot` revisados.
- **B11** — Cuenta de demostración; nunca pedir ni escribir una contraseña real.
- **B12** — Avisar antes de pedir la huella; si no llega, cortar la toma, no seguir a ciegas.
- **B13** — Velocidad máxima 1,35× por tramo; para acortar, quitar pausas o tramos.
- **B14** — Ensayo sin grabar antes de la toma; la toma usa coordenadas fijas y ritmo humano.
- **B15** — Modo claro y app reinstalada antes de grabar.
- **B16** — Marco real del teléfono (Android Studio), del mismo sistema que la app.
- **B17** — La barra de estado no tiene fondo propio: solo cambia el color de los íconos.
- **B18** — Proyectos y renders en la ruta del encargo; por defecto en `E:\` (SSD), o `D:\` si falta.
- **B19–B21** — Tutorial: lo que gasta datos se ensaya sin pulsar y se graba una vez; ninguna clave en pantalla, guion ni archivo; la voz dice lo que se ve y el MP4 se revisa entero.

## Cierre

Ruta del MP4, formato, duración, qué muestra en una línea por tramo, resultado de la
revisión, y qué falta que Enzo haga: verlo con sonido y confirmar el contenido sensible
o el permiso para publicar si el producto es de otra empresa.
