# Verificar lo construido (modo VERIFICAR)

## Índice

1. Cuándo entra este modo
2. Comparar con la SCR
3. Devolver lo que cambió
4. Llevar la pantalla al Validado
5. Evidencia en Notion y en la KB
6. Compuertas

## 1. Cuándo entra este modo

En el paso 4 de `orquestador-desarrollo`, cuando lo construido ya corre en local con datos
simulados (Shell + micro UI, `mapa-de-decisiones-y-validacion.md` de `em-orquestador-ux`) y
`verificar-calidad` dio verde. `verificar-calidad` responde si funciona; este modo responde si es
lo que el diseño decidió.

## 2. Comparar con la SCR

Pantalla por pantalla, en el navegador:

1. Recorrer cada estado del PRT. Un estado que no se puede provocar con el mock se dice como
   «no verificado» y qué dato falta.
2. Comparar componentes, textos, orden y reglas con la SCR y el FLW.
3. Comparar el patrón con el piloto (medidas con `getBoundingClientRect`, `iteracion-visual.md`).
4. Anotar cada diferencia: ¿es un defecto del código o una mejora que conviene conservar?

| Diferencia | Qué se hace |
|---|---|
| Defecto (el código no hace lo que dice la SCR) | Va al PRT como pendiente y lo corrige `angular-product-builder` |
| Mejora que Enzo acepta | Vuelve a los documentos (sección 3) |
| Toca negocio, permisos, datos o alcance | Pregunta abierta al PO; no se resuelve en la pantalla |

## 3. Devolver lo que cambió

Lo que se conserva vuelve a la documentación en la misma rama, con el skill dueño y su validador,
siguiendo el orden de propagación de `seguimiento-de-cambios.md`, sección 2 (SCR → nota en la IB →
FLW → UXR → UXS, parando en el primer nivel que no cambia). Cada cambio queda en la tabla
«Cambios devueltos a la documentación» del PRT.

## 4. Llevar la pantalla al Validado

Estados de cada pantalla en el PRT: Por construir → En construcción → Por validar → Validado, o
Devuelta si sale un defecto. La SCR sigue Borrador → En revisión → En construcción → Validado.

- **En construcción:** hay código que referencia la HU, el FLW o la SCR. Una rama `CLF_Feature_<n>`
  o un merge aislado son evidencia, no validación.
- **Por validar:** la comparación de la sección 2 no deja defectos abiertos y el ARP sobre lo
  implementado existe (`em-ux-accesibilidad`, durante la construcción, no al final).
- **Validado:** Enzo lo probó en el navegador, hay captura y el ARP implementado es de la misma
  versión. Se registra en la SCR (`status: validated` y `validation`) con `em-ux-pantallas`. Sin
  esas tres cosas no se escribe (B8). Figma es opcional si se validó en código.

Cuando todas las pantallas del paquete tienen el Validado, sigue `em-ux-entrega-a-desarrollo`.

## 5. Evidencia en Notion y en la KB

- Cada paso verificado en el navegador deja en ese momento, en la tarea FRONT de Notion, las capturas
  de cada estado y una explicación breve de cómo funciona; la bitácora solo enlaza ([regla de
  evidencia](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/flujo-producto/references/evidencia-de-avance.md)).
  El avance de la tarea lo marca `em-gestion-tareas`.
- Las respuestas y preguntas se registran primero en Open questions de la KB y después en Notion.
- Las propuestas de otros responsables no se remapean a Propuesta UX.

## 6. Compuertas

Con el `audit_ux.py` instalado con `em-orquestador-ux`, sin copiarlo al producto:

| Momento | Comando |
|---|---|
| Antes de cerrar la SCR | `--compuerta G3` (INV y DEC vinculados) |
| Durante la construcción y antes del Validado | `--compuerta G5` y `--compuerta G6` |
| Al cerrar la iteración | `--compuerta GI` |
| Al cerrar el paquete | `--cerrar-paquete --conciliacion <informe.json>` |

El hook `guardia-uxs` del orquestador impide subir una rama de diseño con esos errores. La auditoría
verifica que la evidencia exista; no reemplaza el juicio ni la aprobación de Enzo.
