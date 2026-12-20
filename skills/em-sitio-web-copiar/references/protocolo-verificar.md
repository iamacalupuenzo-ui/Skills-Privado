# Protocolo VERIFICAR

Compara lo construido con la referencia usando capturas y mediciones. Se usa después de
cada cambio visible y al final de cada bloque. «Listo» significa que se vio en una captura.

## Índice

1. Herramientas
2. Qué se compara
3. Estados de movimiento
4. Medir en lugar de suponer
5. Responsivo, reducción de movimiento y rendimiento
6. Reporte

## 1. Herramientas

- `scripts/capturar-secciones.mjs <url> <salida>`: una captura por sección a 1440 y 390.
- `scripts/capturar-scroll.mjs <url> <salida> <scrollY> [ancho] [alto]`: captura a un
  desplazamiento dado; sirve para ver los estados intermedios de `pin` y scrub.
- Selector opcional para capturar un solo elemento y medir su caja.
- Servidor local activo (`astro dev`). Chrome con `channel: "chrome"`.

## 2. Qué se compara

Para cada sección, lado a lado con su captura de referencia:
- Escala de títulos y proporciones de la grilla.
- Color de fondo, de texto y de las cintas.
- Composición: qué va a la izquierda, a la derecha, encima, recortado.
- Detalles de firma: cintas inclinadas, sellos, adornos, fotos B/N.

Recorrer la lista de efectos firma: cada fila pasa a «hecho» solo con captura.

## 3. Estados de movimiento

Un estado final correcto no prueba que la animación esté bien. Para cada efecto con
`pin`, scrub o entrada, capturar al menos tres estados:

| Estado | Qué mirar |
|---|---|
| Inicio | Elemento fuera de lugar o invisible, sin parpadeos |
| Mitad | Posición intermedia, recortes, capas (qué pasa por detrás o por encima) |
| Final | Posición definitiva y que no queda barra de desplazamiento |

Ejemplo real: la tarjeta oscura de Filosofía se veía bien al final y a mitad de recorrido
estaba recortada en el borde del contenedor y no en el de la pantalla. Solo se vio con la
captura intermedia.

Hover: pasar el cursor (`page.hover`) y capturar; después quitar el cursor y comprobar que
vuelve al estado base. Probar un elemento de cada columna.

## 4. Medir en lugar de suponer

Medir con `page.evaluate` y `getBoundingClientRect()`:
- Separaciones a ambos lados de un elemento centrado (deben ser iguales).
- Tamaño real de un título frente al de la referencia.
- Posición de una pieza respecto a su vecina a varios anchos (1100, 1280, 1440, 1920).

Ejemplo real: la foto del equipo parecía «más o menos centrada»; la medición dio 312 px a un
lado y 54 px al otro. Tras la corrección, 183/183 a 1440 y 1920.

## 5. Responsivo, reducción de movimiento y rendimiento

- 1440, 820 y 390 px como mínimo; capturar la portada y la sección más compleja.
- `reducedMotion: "reduce"`: el sitio debe mostrar el estado final sin animaciones.
- `npm run build` y `npx astro check` sin errores.
- Lighthouse móvil cuando se acerque la publicación; anotar TBT, CLS y LCP.
- Sin consola con errores y sin desbordamiento horizontal (`scrollWidth <= innerWidth`).

## 6. Reporte

Corto y honesto, en este orden:
1. Qué se verificó y con qué (capturas y mediciones).
2. Qué quedó bien y qué diferencias persisten.
3. Qué no se pudo verificar y por qué.

Nada de «debería funcionar». Si algo no se miró, se dice.
