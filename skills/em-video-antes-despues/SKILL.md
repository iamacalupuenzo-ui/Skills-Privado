---
name: em-video-antes-despues
description: >
  Arma el video de antes y después de las mejoras de un sitio web para mostrárselo al
  cliente: fotografía el sitio publicado, graba la versión nueva en el Chrome del usuario,
  compone la comparación con HyperFrames (barridos, títulos palabra por palabra, cursor,
  cierre con el logo), le pone música suave propia y renderiza el MP4. Usar cuando pidan
  "haz el video del antes y después", "graba un video con las mejoras del sitio",
  "muéstrale al cliente cómo cambió la web" o "ajusta el video del antes y ahora". No
  diseña ni publica el sitio, ni hace videos de otro tipo (usa hyperframes).
metadata:
  version: "1.0.0"
---

# Video de antes y después

Produce un MP4 de 1920 × 1080 que compara el sitio anterior con el nuevo sobre un fondo de
color, con movimiento suave y profesional, listo para enviar al cliente. Se apoya en los
skills `hyperframes` y `hyperframes-cli`, que se usan con su nombre original.

## Verificación de arranque

1. `npx hyperframes --version` responde y los skills `hyperframes` y `hyperframes-cli`
   están instalados; si no, `npx hyperframes skills update` desde la carpeta de usuario.
2. `ffmpeg -version` responde (grabación, unión de tramos, música).
3. Para el «ahora» en Windows: Chrome abierto con la vista previa y `powershell` disponible.
4. Exportar `DO_NOT_TRACK=1` antes de usar la CLI de HyperFrames.
5. Si algo falta, detener solo el paso afectado y decir qué falta.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `CREAR` | «haz el video del antes y después», «graba las mejoras», sin proyecto previo | `references/protocolo-crear.md` |
| `AJUSTAR` | «cambia el video», «más pequeño», «agrega música», hay un `index.html` previo | `references/protocolo-ajustar.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al capturar el «antes» o el «ahora» | `references/grabacion.md` |
| Al componer o revisar cuadros | `references/criterios-de-estilo.md` |
| Al poner la música | `references/musica.md` |
| Ante un atajo dudoso | `references/reglas.md` |

Plantilla en `templates/composicion.html`; ejemplo real en `examples/geamedic/index.html`.

## Scripts

```bash
node scripts/fotografiar_sitio.mjs <url> <carpeta> [ancho] [alto] [prefijo]
powershell -File scripts/grabar_ventana.ps1 -Titulo "<pestaña>" -Salida <carpeta> -Pasos "..."
node scripts/unir_tramos.mjs <carpeta> <prefijo> <salida.jpg> [alto-del-menú]
node scripts/componer_musica.mjs <salida.wav> [segundos]
python scripts/validar_composicion.py index.html [--sin-musica]
```

En Windows, `py -3` en lugar de `python`. Pruebas: `py -3 -m unittest discover -s tests`.

## Reglas de bloqueo

Detalle en `references/reglas.md`.

- **B1** — Grabar con Chrome al frente y avisar antes; en segundo plano la toma sale congelada.
- **B2** — Fotografiar el sitio publicado antes de publicar la versión nueva.
- **B3** — No cambiar la pestaña ni la página del usuario por él: pedirle que la deje visible.
- **B4** — No publicar el sitio para grabarlo; solo si Enzo lo pide.
- **B5** — Frase de entrada de 46 px y títulos de 32 px; el validador rechaza más de 56 y 36.
- **B6** — El cierre lleva solo el logo, sin texto.
- **B7** — No crear ni usar cuentas (HeyGen u otras) para la música sin permiso.
- **B8** — Avisar antes de entregar si aparecen personas, niños o historias sin autorización.
- **B9** — Cada ajuste se renderiza con un nombre nuevo; nunca sobre el MP4 anterior.
- **B10** — No entregar sin `validar_composicion.py`, `check` y `snapshot` revisados.

## Cierre

Ruta del MP4, duración, qué muestra en una línea por tramo, resultado de la revisión, y
qué falta que Enzo haga: escucharlo con sonido y confirmar el contenido sensible.
