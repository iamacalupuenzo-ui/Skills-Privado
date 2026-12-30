---
name: em-video-lanzamiento
description: >
  Produce videos verticales de lanzamiento de marca, sin voz, con motion de producto en
  HyperFrames: buscador que se teclea, formas que se transforman, tarjetas, frase y cierre,
  con música propia por código. Usar cuando pidan "haz un video de lanzamiento de la
  marca", "un video con motion como los de Google" o "cambia los textos del lanzamiento".
  No explica noticias (usa em-video-noticia), no graba sitios ni apps (usa
  em-video-producto) ni publica en redes.
metadata:
  version: "0.1.1"
---

# Video de lanzamiento de marca

Produce un video 9:16 de 25 s: storyboard aprobado, contenido, fotogramas, render y revisión.

## Verificación de arranque

1. `ffmpeg -version`, `ffprobe -version`, `uv --version` y `npx --version` responden.
2. Existen los logos, la tipografía y la librería de sonidos que indica `contenido.json`. Si
   falta algo, decir qué; instalar en el disco E:, no en C:.

## Detección de modo

Declarar el modo en la primera línea.

| Modo | Señales | Leer |
|---|---|---|
| `PRODUCIR` | «haz un video de lanzamiento», «cambia los textos» | `references/estilo.md` |
| `VARIANTE` | «quiero que se vea como este video», «cambia las escenas» | `references/variante-nueva.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Antes del storyboard y antes de producir | `references/estilo.md` |
| Antes de cambiar escenas o ritmo | `references/variante-nueva.md` |

## Validación

```bash
python scripts/validar_short.py <carpeta-del-short>
```

## Reglas de bloqueo

- **B1** — No renderizar sin storyboard aprobado por Enzo.
- **B2** — Sin voz. Abre con el buscador; los ojitos aparecen en el momento de marca y cierran.
- **B3** — No dar una variante por fijada sin preguntar a Enzo qué aprueba y qué corrige.
- **B4** — Solo música y sonidos con licencia comprobada; nunca sonidos que imiten a Apple.
- **B5** — No publicar el video en redes sin que Enzo lo pida.
- **B6** — No pedir ni guardar claves; antes de usar un servicio de pago, preguntar.

## Cierre

Informar la ruta o URL del video, duración, resultado del validador, lo que no se pudo
comprobar (la mezcla, si nadie la escuchó) y qué debe revisar Enzo.
