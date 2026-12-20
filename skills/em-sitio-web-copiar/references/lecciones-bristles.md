# Lecciones del caso Bristles → barbería Stand 26

Leer antes de CONSTRUIR y antes de dar algo por terminado. Es lo que salió mal la primera
vez y cómo se corrigió. Caso: sitio de «Barber Shop Stand 26» (Pueblo Libre, Lima) en Astro,
tomando como referencia la plantilla de Webflow Bristles. Proyecto `enke-barberia-web`.

## Índice

1. Qué falló en la primera versión
2. Reglas que salen de ahí
3. Errores concretos de la segunda versión
4. Trampas técnicas descubiertas

## 1. Qué falló en la primera versión

Se construyó desde una guía de tokens (colores, tipografías, medidas) y un resumen de
secciones. El sitio tenía los colores correctos y no se parecía a la plantilla. Faltaba:

- El título de portada **partido en dos mitades** (arriba blanca sobre la foto, abajo oscura
  en la sección siguiente), con el eje en el borde inferior del hero.
- La silla que **se desplaza y cambia de orientación** al hacer scroll.
- La galería de fotos **estructurada** (mosaico), no una fila de tarjetas.
- Los servicios con **el tamaño de título** de la plantilla (150 px, no 60).
- El hover de servicios (foto en blanco y negro que recupera el color).

Causa: tokens y descripción no transmiten composición ni movimiento. Se compara lo que se
**ve y se mide**, no lo que se resume.

## 2. Reglas que salen de ahí

1. Extraer composición y movimiento con capturas y mediciones, no solo tokens.
2. Anotar cada efecto «firma» de la plantilla en una lista y marcarlo hecho solo con captura.
3. Construir sección por sección y comparar cada una contra su captura antes de seguir.
4. La escala tipográfica manda: si el título se ve «razonable», probablemente quedó chico.
5. Medir, no suponer: distancias, tamaños y posiciones con `getBoundingClientRect`.
6. Mirar la captura antes de decir «listo». Afirmar solo lo que se vio.

## 3. Errores concretos de la segunda versión

| Error | Qué pasó | Corrección |
|---|---|---|
| Título más chico que la referencia | Se cambió el nombre a «Stand 26» sin subir el tamaño; quedó pequeño | Usar el tamaño de portada de la plantilla (`clamp(120px, 17vw, 340px)`) y ajustar la cinta |
| Foto descentrada en «El Team» | Separación 312 px a un lado y 54 px al otro | Medir el hueco y compensar con `left: -0.645em`; verificar a 1100, 1280, 1440 y 1920 |
| Íconos donde se pidió imágenes | Hover de precios con íconos de trazo | Tres fotos en abanico (rotación y desplazamiento distintos, borde de papel) |
| Tarjeta oscura recortada | Salía desde dentro de la foto y no desde el borde de la pantalla | Ampliar el recorte (`clip-path: inset(0 -100vw 0 -36px)`) y animar `x` en píxeles |
| Cinta tapando el título en tablet | Margen inferior insuficiente a 820 px | Margen propio en ≤991 px, verificado en 820 y 390 |

## 4. Trampas técnicas descubiertas

- `img { max-width: 100% }` global colapsa a barras de 5 px las imágenes absolutas dentro de
  un contenedor de ancho 0. Usar `max-width: none`.
- GSAP anima `transform`. Un desplazamiento fijo en un elemento con `data-revelar` se
  pierde: usar `left`, `top` o padding.
- Con `pin` y desplazamiento lateral, los hijos que salen del contenedor se recortan en el
  borde del contenedor y no en el de la pantalla: revisar `overflow` y `clip-path`.
- `xPercent` mide contra el elemento, no contra la pantalla. Para entrar «desde el borde del
  viewport» calcular píxeles: `innerWidth - (left - xActual)`.
- Lighthouse móvil: armar lo que está bajo la portada cuando el navegador queda libre
  (`requestIdleCallback`) para no alargar la primera tarea larga.
- Tarjetas que arrancan fuera de pantalla (`x: ±200`, giros) crean scroll horizontal de la página aunque no se vea: la sección de Valores desplazaba 74 px. Se detectó con `capturar-scroll.mjs` (aviso de desbordamiento) y se corrigió con `overflow-x: clip` en la sección. Medir siempre `scrollWidth` contra `clientWidth` y comprobar `scrollTo(200, 0)`: `body { overflow-x: clip }` no alcanza para elementos absolutos.
- Las fotos de la plantilla son solo referencia local: no se suben ni se publican. El sitio
  usa marcadores propios en el build y las fotos de la plantilla solo en desarrollo.
