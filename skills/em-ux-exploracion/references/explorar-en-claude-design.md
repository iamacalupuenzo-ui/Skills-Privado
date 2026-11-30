# Explorar en Claude Design

## Índice

1. Antes de abrir el lienzo
2. El lienzo
3. Las pizarras
4. Qué se valida y qué no
5. Brechas durante la exploración

## 1. Antes de abrir el lienzo

- Leer las SCR del flujo completas: estados, componentes, inventario del DS y decisiones abiertas.
- Leer el flujo (FLW) para el recorrido que la exploración tiene que poder hacer de punta a punta.
- Buscar exploraciones anteriores del mismo tema (`design/explorations/`, todas las ramas) para
  reutilizarlas: la del Distribuidor sirve de base a la del Cliente.
- Si el front ya está construido, abrirlo en local con datos simulados y tomar sus textos (B3).
  Nunca DEV ni QA.

Al inicio de cada paquete el orquestador pregunta «¿cómo diseñamos esto?» con tres caminos:
directo al front con datos simulados, prototipo rápido en Angular con el DS (datos fijos, sin
backend) o exploración en Claude Design. Los tres dejan una IB; este skill la escribe.

## 2. El lienzo

- Un artefacto de Claude (privado a la cuenta de Enzo hasta que lo comparta) que usa el sistema
  de diseño de Comsatel publicado en Claude Design. Se anota la versión de tokens del sistema
  publicado y la versión del DS contra la que se contrastó la lista de componentes.
- Una sola página con todas las pizarras del flujo, en el orden del recorrido.

## 3. Las pizarras

- Una pizarra por pantalla y por estado que cambia la estructura (heredada frente a
  personalizada, acceso denegado con sus variantes). Tamaño de escritorio fijo (1280 × 820) y,
  si la SCR pide móvil y la disposición cambia, una de móvil.
- Cada bloque lleva en gris el nombre del componente del DS que lo arma (`cs-tabs`, `cs-modal`).
- Las brechas van con borde punteado y su código de GAPS.md.
- Los textos son los de la SCR o los construidos, marcados como provisionales; los datos, de
  ejemplo. Lo que la SCR deja abierto se rotula con su pregunta (`UXR-140-Q1`), no se resuelve (B5).

## 4. Qué se valida y qué no

| Se valida | No se valida |
|---|---|
| Que el flujo se recorre sin huecos | El estilo final (color, tipografía, espaciado fino) |
| Que cada estado de la SCR tiene dónde aparecer | La elección entre componentes que la SCR ya fijó |
| Que la lista de componentes alcanza | Lo que ya validó el front construido |
| Dónde caben las reglas visibles (un botón que aparece solo con algo propio) | Reglas de negocio nuevas |

## 5. Brechas durante la exploración

Si una pieza no tiene componente, o un componente no alcanza:

1. Revisar GAPS.md del DS (rama `develop`). Si ya está, citar su ID en la IB y sumarla a la tabla
   de la SCR si faltaba.
2. Si es nueva: agregarla a la tabla de la SCR (con `em-ux-pantallas`) y registrarla en GAPS.md con
   `npm run gap:report` en una rama del DS; el MR sigue las reglas de `flujo-ds`.
3. Lo que no es brecha también se dice («la etiqueta va debajo del campo con `cs-tag`; no es brecha»).
