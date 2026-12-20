# Protocolo EXTRAER

Convierte el sitio de referencia en datos que se pueden comparar: capturas por sección,
estilos medidos, archivos fuente y una lista de animaciones. Se hace una vez, en una
carpeta `referencia/` ignorada por Git, antes de escribir código.

## Índice

1. Preparación y límites
2. Capturas por sección y ancho
3. Estilos y medidas
4. Fuentes del sitio (HTML, CSS, JS)
5. Animaciones: leer, resumir y ver en movimiento
6. Lista de efectos firma
7. Salida

## 1. Preparación y límites

- Instalar Playwright en el proyecto: `npm i -D playwright`. Si falta el navegador
  descargado, usar el Chrome instalado con `channel: "chrome"`.
- En Windows, importar con URL de archivo (`file:///C:/...`) si se corre desde otra carpeta.
- La referencia es solo guía. Textos, fotos, ilustraciones y marca finales son propios;
  no se copian ni se publican los de la plantilla. Anotar la licencia si es de pago.
- Carpeta de trabajo: `referencia/` con `capturas/`, `src/` y `estilos-medidos.json`.
  Se añade a `.gitignore`.

## 2. Capturas por sección y ancho

Usar `scripts/capturar-secciones.mjs <url> <salida>`: abre la página a 1440 y 390 px,
desplaza hasta cada sección para disparar las entradas por scroll y guarda una captura por
sección más la página completa.

Anchos mínimos: 1440 (escritorio), 820 (tablet), 390 (móvil). Añadir 1100, 1280 y 1920 si hay
composiciones que dependen del ancho (títulos partidos, mosaicos).

Reglas:
- Esperar a que las fuentes carguen (`document.fonts.ready`) antes de capturar.
- Para efectos con `pin` o scrub, capturar a varios desplazamientos con
  `scripts/capturar-scroll.mjs` (ver VERIFICAR).
- Una captura de movimiento a 200, 600, 1000, 1600, 2600 y 4000 ms muestra la secuencia de
  carga del hero.

## 3. Estilos y medidas

Medir con `page.evaluate` sobre los elementos clave y guardar en `estilos-medidos.json`:
`font-family`, `font-size`, `line-height`, `letter-spacing`, `color`, `background-color`,
`padding`, `margin`, `border-radius` y `getBoundingClientRect()`.

Sacar los tokens de las variables CSS del sitio (`:root` en su hoja de estilos): paleta,
tipografías, escala de espacios y puntos de quiebre. Registrar la escala tipográfica por
ancho (1440 y 390) en una tabla; los títulos gigantes son la firma de muchas plantillas.

## 4. Fuentes del sitio (HTML, CSS, JS)

Guardar en `referencia/src/`: el HTML renderizado (`page.content()`), la hoja de estilos y los
scripts, con un `_index.txt` que diga qué es cada archivo. Permite buscar clases, variables
y definiciones de animación sin volver a la red.

En una plantilla de Webflow, las interacciones están en un JSON de ix3/ix2 dentro de los
scripts (`webflow.*.js`): buscar `ix3` o `"ix"` y extraerlo a `ix3.json`.

## 5. Animaciones: leer, resumir y ver en movimiento

1. Identificar el motor: GSAP (ScrollTrigger, SplitText, CustomEase), Webflow IX, Lottie,
   CSS puro. Se ve en los scripts cargados.
2. Resumir cada definición en una línea: disparador (carga, scroll, hover, clic), selector,
   duración, retraso, `ease` y propiedades de→a. Ejemplo:
   `scroll[top 80%] .fade-in-up · d=1.2 · power4.out · opacity 0→1, y 50→0`.
3. Agrupar en familias: entradas por scroll, hovers, bucles lentos, `pin` + scrub, clics.
4. **Verlas en movimiento.** El código no cuenta cómo se ve: capturar en el navegador antes,
   durante y después, y escribir la observación (qué se mueve, hacia dónde, con qué ritmo).

Detalle de cómo se traduce cada familia a código: `references/animaciones-gsap.md`.

## 6. Lista de efectos firma

Antes de construir, escribir una lista corta de lo que hace reconocible al sitio. En
Bristles fueron: título partido, silla que se desplaza, mosaico de fotos, tarjeta oscura que
entra desde el borde, hover B/N→color, cintas inclinadas, sellos que giran, marquesinas.
Cada fila lleva: efecto, sección, captura de referencia y estado (pendiente / hecho con
captura). Esta lista es la que VERIFICAR recorre al final.

## 7. Salida

`referencia/` con capturas, medidas, fuentes y el resumen de animaciones, más una guía de
diseño (`guia/<sitio>.md`) con paleta, tipografía, espacios, secciones en orden, componentes
que se repiten, animaciones por familia y «qué copiar y qué no». Modelo: la guía de Bristles
del proyecto `enke-barberia-web`.
