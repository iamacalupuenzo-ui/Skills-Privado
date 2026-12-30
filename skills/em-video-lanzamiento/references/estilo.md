# Estilo y producción del lanzamiento

**Estado:** aprobado por Enzo el 2026-12-30 (versión de 25 s, tras quitar un borde del botón).

**Cuándo:** presentar una marca, un servicio o un producto en 20 a 30 s, sin voz.

## Gramática (tomada de anuncios de Google; no se copia su marca, colores, íconos ni música)

- Una idea por toma, centrada, con mucho espacio libre.
- Todo pequeño: logo cerca de 1/5 del ancho, buscador 70 %, texto de interfaz 40 a 55 px y
  frase 80 px sobre 1080. Peso regular o medio, mayúsculas normales. Nunca gigante.
- Un ambiente de color por idea, con fondo vivo y tenue (resplandor, trama de puntos, degradado).
- Las formas se transforman unas en otras; nada aparece y desaparece sin más.
- Lo que entra y sale va desenfocado; el texto se teclea o se revela.
- Alternar ráfagas rápidas con pausas quietas.

## Estructura probada (124 BPM, 52 pulsos, 25,2 s)

| Pulsos | Ambiente | Qué pasa |
|---|---|---|
| 0–16 | Negro con resplandor | La luz dibuja un buscador, se teclea, clic y el punto inunda la pantalla |
| 16–24 | Blanco | Ojitos, logotipo, gotas |
| 24–36 | Azul noche con puntos | Punto → nombre → tarjeta, tres veces, y columna |
| 36–44 | Celeste | Frase revelada y píldora con ondas |
| 44–52 | Blanco | Formas que terminan en los ojitos y la web; golpe y silencio |

Abre con el buscador, no con la intro fija: los ojitos aparecen en el momento de marca y
cierran el video.

## Herramientas

- HyperFrames 0.10.82 (GSAP, una sola línea de tiempo), Chrome, FFmpeg, `uv` con OpenCV y NumPy.
- Tipografía Figtree (OFL), desde Google Fonts.
- Música: sintetizada por código (`scripts/audio.py`), sin terceros. Efectos: la
  librería de sonidos de Enzo, que no se copia al repo. Nunca sonidos que imiten a Apple o iPhone.
- Sin claves de pago. Sin voz.

## Producir

`render.py` y `validar_short.py` están en `scripts/`. Antes de entregar: `video.mp4`, `guion.md` y
`nota.md` en la carpeta del short (plantilla en `templates/nota.md`, ejemplo en `examples/nota-enke.md`).

1. Proponer el storyboard con la tabla de arriba y esperar el OK.
2. Crear la carpeta del short en E: y copiar `templates/contenido.json` como
   `contenido.json`. La consulta admite 24 caracteres como máximo.
3. Fotogramas: `python scripts/render.py <carpeta> --fotos 2.9,5.75,12.6,19,23`
4. Render: `python scripts/render.py <carpeta>` (revisa, renderiza a 240 fps,
   mezcla a 30 fps y deja el volumen en -14 LUFS).
5. Hacer escuchar la mezcla a un agente que oiga audio (Antigravity:
   `agy -p "<pregunta>"` desde la carpeta del audio) y corregir lo que señale.

Cambiar textos, logos y rutas se hace en `contenido.json`. Cambiar escenas, tiempos o
colores exige editar `plantilla.tpl` y `audio.py`, que van juntos (mismos pulsos). La
transformación de formas está hecha para el logotipo de enke: otra marca pide rehacerla.

## Tiempos medidos (2026-12-29, por las horas de los commits)

| Paso | Tiempo |
|---|---|
| Analizar la referencia (imagen y audio) | unos 12 min |
| Construir, revisar y publicar la versión aprobada | unos 14 min |
| Render completo desde `contenido.json` | 3 min 10 s (RTX 5060) |

Las tres versiones tomaron cerca de 1 h. Los tokens no se midieron.

## Corregido por Enzo

- Versión 1 (formas que aparecen y desaparecen): «no muy profesional».
- Versión 2 (letra gruesa y grande): tamaños «demasiado excesivos».
- Versión 3: el botón de enviar tenía un borde celeste fijo (resplandor sin apagar). Un brillo
  de clic debe valer cero fuera del clic, también su grosor.

## Lecciones técnicas

- Guardar la plantilla como `.tpl`: un segundo `.html` en la carpeta cuenta como otra
  composición y la revisión lo marca como error.
- Una pantalla negra de unas décimas entre transiciones se nota: dejar siempre un elemento.
- Mirar la hoja de fotogramas en tamaño de celular: el texto de las tarjetas salió ilegible.
