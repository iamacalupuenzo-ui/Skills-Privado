---
name: em-video-shorts
description: >
  Produce shorts verticales informativos o de lanzamiento con código (Blender, Python,
  HyperFrames), con la intro fija de enke y una ficha por estilo aprobado. Usar cuando
  pidan "haz un short sobre X", "haz un video vertical de esta noticia", "usa el estilo
  noticia 3D" o "agrega un estilo de short". No graba sitios ni apps (usa
  em-video-producto) ni publica en redes.
metadata:
  version: "0.1.0"
---

# Shorts verticales

Produce un short 9:16 a partir de un tema: guion aprobado, voz, imagen, montaje y
revisión. El proceso es común; la forma de cada video sale de la ficha de su estilo.

## Verificación de arranque

1. `ffmpeg -version` y `ffprobe -version` responden.
2. Elegir la ficha del estilo y comprobar sus herramientas. Si falta una, detener solo esa
   parte y decir cuál falta; instalar en el disco E:, no en C:.
3. El skill `em-video-producto` está instalado (la intro sale de sus reglas de marca).

## Detección de modo

Declarar el modo en la primera línea.

| Modo | Señales | Leer |
|---|---|---|
| `PRODUCIR` | «haz un short sobre X», «usa el estilo X» | `references/proceso.md` y la ficha |
| `ESTILO` | «agrega un estilo», «quiero que se vea como este video» | `references/estilo-nuevo.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Antes de abrir el video | `references/intro.md` |
| Estilo noticia explicada en 3D | `references/estilo-noticia-3d.md` |

## Validación

```bash
python scripts/validar_short.py <carpeta-del-short>
```

## Reglas de bloqueo

- **B1** — No animar ni renderizar sin guion o storyboard aprobado por Enzo.
- **B2** — Intro fija en todos los estilos: solo los ojitos, sin texto (`references/intro.md`).
- **B3** — No dar un estilo por fijado sin preguntar a Enzo qué aprueba y qué corrige.
- **B4** — Todo dato de una noticia lleva su fuente; lo no confirmado se dice como tal.
- **B5** — No publicar el video en redes sin que Enzo lo pida.
- **B6** — Solo música y sonidos con licencia comprobada.
- **B7** — No pedir ni guardar claves; antes de usar un servicio de pago, preguntar.

## Cierre

Informar la ruta o URL del video, duración, resultado del validador, lo que no se pudo
comprobar (el agente no escucha la voz ni la mezcla) y qué debe revisar Enzo.
