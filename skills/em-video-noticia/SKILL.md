---
name: em-video-noticia
description: >
  Produce shorts verticales que explican una noticia o un suceso con animación 3D en
  Blender, voz local, subtítulos y la intro fija de enke. Usar cuando pidan "haz un short
  sobre esta noticia", "explica en video qué pasó" o "usa el estilo noticia 3D". No hace
  videos de lanzamiento de marca (usa em-video-lanzamiento), no graba sitios ni apps (usa
  em-video-producto) ni publica en redes.
metadata:
  version: "0.1.0"
---

# Short de noticia explicada en 3D

Produce un short 9:16 de unos 50 s a partir de una noticia: fuentes, guion aprobado, voz,
imagen 3D, montaje y revisión.

## Verificación de arranque

1. `ffmpeg -version` y `ffprobe -version` responden.
2. Comprobar las herramientas de la ficha (Blender con GPU, voz local). Si falta una, detener solo esa
   parte y decir cuál falta; instalar en el disco E:, no en C:.
3. El skill `em-video-producto` está instalado (la intro sale de sus reglas de marca).

## Detección de modo

Declarar el modo en la primera línea.

| Modo | Señales | Leer |
|---|---|---|
| `PRODUCIR` | «haz un short sobre X», «explica qué pasó» | `references/proceso.md` y la ficha |
| `CORREGIR` | «cambia el subtítulo», «corrige esta toma» | la ficha; rehacer solo lo afectado |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Antes de abrir el video | `references/intro.md` |
| Antes de la imagen, los textos y la voz | `references/estilo-noticia-3d.md` |

## Validación

```bash
python scripts/validar_short.py <carpeta-del-short>
```

## Reglas de bloqueo

- **B1** — No animar ni renderizar sin guion o storyboard aprobado por Enzo.
- **B2** — Intro fija: solo los ojitos, sin texto (`references/intro.md`).
- **B3** — No dar el estilo por fijado sin preguntar a Enzo qué aprueba y qué corrige.
- **B4** — Todo dato de una noticia lleva su fuente; lo no confirmado se dice como tal.
- **B5** — No publicar el video en redes sin que Enzo lo pida.
- **B6** — Solo música y sonidos con licencia comprobada.
- **B7** — No pedir ni guardar claves; antes de usar un servicio de pago, preguntar.

## Cierre

Informar la ruta o URL del video, duración, resultado del validador, lo que no se pudo
comprobar (el agente no escucha la voz ni la mezcla) y qué debe revisar Enzo.
