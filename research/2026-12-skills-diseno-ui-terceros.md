# Investigación: cuatro skills de terceros para diseño y desarrollo de UI

> **Antes de leer:** de los cuatro skills probados, ¿cuál no se copió al catálogo y por qué?

**Fecha:** 2026-12-13
**Decisión que informa:** qué skills de terceros se suman al catálogo como especialistas de la capacidad de
diseño y desarrollo de UI.
**Lector:** quien mantiene el catálogo y quien elige qué skill usar para revisar o animar una interfaz.

## En 30 segundos

Se copiaron tres skills sin modificar: `impeccable` (Apache-2.0), `hallmark` (MIT) y `stageshow` (MIT).
Motion no se copió porque su repositorio no declara licencia y su skill depende de un servidor MCP.
Cada uno cubre algo distinto: foco y controles, consistencia visual, demos animadas y transiciones.

## El problema

El catálogo ya tenía `micro-interactions` y `m3-expressive` para movimiento y Material 3. Faltaba un skill que
auditara y puliera una interfaz web existente, otro que pusiera un piso de calidad visual a las páginas nuevas
y otro que permitiera ver cómo se entiende un cambio de estado. Se probaron cuatro candidatos sobre copias
locales de páginas propias, el 13-dic-2026.

## Qué se probó y qué pasó

| Skill | Qué se midió | Resultado |
| --- | --- | --- |
| Impeccable 4.13.11 | Teclado, tacto a 390 px y su detector | El foco pasó a la explicación; 6 de 6 controles llegaron a 44 px; el detector bajó a cero hallazgos |
| Hallmark 2.0.0 | Su revisión de incumplimientos | De 21 a 0 obligatorios; quedaron una observación de espaciado y dos avisos |
| Stageshow 1.1.1 | Demo de reserva: error, corrección y confirmación | Pasó la compuerta de encuadre; el detector marcó interrupciones de muestreo |
| Motion (ai-kit) | El mismo desplegable con y sin transición de 220 ms | Con movimiento reducido, cero animaciones activas |

**Impeccable.** Al seleccionar «Script» con Enter, el foco quedaba en el diagrama; con el pulido llega a la
explicación. En móvil, el texto pasó de empezar a 292 px del borde superior a 12 px. Se revisó en 320, 390,
768 y 1280 px. Quedan pendientes una prueba con usuarios y una comparación entre dos corridas independientes.

**Hallmark.** Los colores repetidos pasaron a variables compartidas y se ajustaron el encabezado y los enlaces
en móvil. Su modo de pulido deja como notas los cambios de composición que están fuera de su alcance.

**Stageshow.** En los cuadros de 2,4 s, 4,8 s y 6,4 s se ven el mensaje bajo el campo, el código corregido y
la visita confirmada. Se ajustó el encuadre móvil hasta eliminar dos marcas de recorte. La fluidez del recorrido
completo queda pendiente de validar, y el detector marcó una aparición brusca del ícono de validación.

**Motion.** La prueba confirmó que respeta el movimiento reducido. Su skill es un enrutador de 30 líneas que pide
las guías al servidor MCP `motion`: sin ese servidor no tiene contenido propio.

## Qué decidimos

1. Copiar `impeccable`, `hallmark` y `stageshow` sin modificar, con su licencia, `LICENSE-UPSTREAM.md` y
   `UPSTREAM.json`. La copia la hace `npm run sync:terceros` y `npm test` falla si alguien la edita.
2. No copiar Motion: su repositorio no declara licencia. Queda registrado en
   [`docs/skills-de-terceros-sin-licencia.md`](../docs/skills-de-terceros-sin-licencia.md).
3. Registrar los cuatro como especialistas de la capacidad de diseño y desarrollo de UI en Notion.

## Lo que hay que saber antes de usarlos

- **Impeccable** trae un lanzador (`scripts/impeccable`) que descarga su motor desde las versiones de GitHub y
  lo verifica con `scripts/engine-checksums.txt`. Necesita red la primera vez.
- **Hallmark** sugiere `npm i -g puppeteer-core` para su nivel de render. Es opcional: sin él corre las
  revisiones estáticas y avisa que el render no se ejecutó. No se instaló nada global en esta prueba.
- **Stageshow** usa React y Vite para su playground. Su `NOTICE.md` aclara que los íconos de
  `assets/app-icons.ts` y las marcas de `kit/brands/` no quedan cubiertos por la licencia MIT.
- Los cuatro están en inglés. Las reglas propias no se agregan dentro de la copia: van en un skill propio.

## Qué sigue

- Probar Impeccable con usuarios y repetir la comparación en dos corridas independientes.
- Validar la fluidez completa de la demo de Stageshow.
- Revisar cada mes si Motion declara licencia.

## Comprueba

Si quieres saber si elegir un concepto con Enter te lleva a su explicación, ¿cuál de las cuatro pruebas revisarías?
