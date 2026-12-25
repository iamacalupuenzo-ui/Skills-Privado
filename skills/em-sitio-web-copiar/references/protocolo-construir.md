# Protocolo CONSTRUIR

Levanta el sitio sección por sección, con la referencia al lado. Entrada: la carpeta
`referencia/` y la guía de diseño de EXTRAER. Salida: sitio en el framework elegido (hoy
Astro) que se ve y se mueve como la referencia, con contenido propio.

## Índice

1. Antes de escribir
2. Orden de construcción
3. Ciclo por sección
4. Cuándo usar un playground
5. Contenido propio
6. Cierre del modo

## 1. Antes de escribir

1. Leer `references/astro-practicas.md` (pila, estructura, tokens) y
   `references/lecciones-bristles.md` (qué falló la primera vez).
2. Leer `guia/arquitectura.md` (B9): secciones, roles de botón, destinos y pares de color.
3. Confirmar la lista de efectos firma de EXTRAER; cada uno tiene dueño y sección.
4. Crear el proyecto y volcar los tokens a `global.css` antes de la primera sección.
5. Crear el componente de botón con sus tres roles antes de la primera sección (B10).

## 2. Orden de construcción

1. Tokens, fuentes y estilos globales.
2. Piezas que se repiten (cinta, sello, botón, poste, tarjeta inclinada).
3. Cabecera y portada (lo que más pesa en la primera impresión).
4. Secciones en el orden del sitio, de arriba abajo.
5. Script de movimiento: primero las familias genéricas (entradas, hovers) y después los
   efectos firma complejos, uno por uno.
6. Pie, menú y estados (acordeón, formulario).

## 3. Ciclo por sección

Para cada sección, sin saltarse pasos:

1. Mirar la captura de referencia y medir lo que importa (tamaños de título, alturas,
   proporciones de la grilla).
2. Escribir el componente con el HTML semántico y sus estilos.
3. Añadir los atributos `data-*` de sus animaciones.
4. Capturar a 1440 y 365 y comparar con la referencia; medir la altura con `medir-secciones.mjs`.
5. Corregir las diferencias visibles. Solo entonces pasar a la siguiente.

Reglas:
- Un cambio, una verificación. Nada de acumular diez cambios y mirar después.
- Si algo se parece «más o menos», no está terminado: medir la diferencia.
- Los títulos gigantes mandan: si la captura se ve más pequeña que la referencia, está mal.

## 4. Cuándo usar un playground

Cuando un efecto no sale a la primera (título partido, panel con `pin`, silla que se
desplaza), aislarlo en una página de prueba antes de integrarlo. Detalle y plantilla en
`references/playground.md`. Si el efecto sale directo con el ciclo normal, no se necesita.

## 5. Contenido propio

- Textos, fotos, marca y datos del cliente van en `src/data/sitio.ts` e `imagenes.ts`.
- Las fotos de la referencia son provisionales y solo existen en local; el build usa
  marcadores propios. Se anota como pendiente reemplazarlas antes de publicar.
- Mantener visible el aviso «contenido de ejemplo» mientras haya relleno.
- Imágenes o video que falten: `references/medios-generados.md`.
- Logo y firma: si se pide una ilustración o una marca, decidir con Enzo quién la hace
  (otro agente, un diseñador). No improvisar íconos donde se pidieron imágenes.

## 6. Cierre del modo

- Commit pequeño por sección o efecto, con mensaje en español.
- Actualizar `estado.md` (qué se hizo, qué sigue, qué se necesita de Enzo).
- Pasar a VERIFICAR para la revisión completa. CONSTRUIR no declara el trabajo terminado.
