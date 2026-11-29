# Prototipo aprobado

## Índice

1. Qué es y de dónde sale
2. Prototipo en código: el Validado de la SCR
3. Prototipo en Figma: `validation.figma`
4. Preparación de cada pantalla
5. Lo que ya no cuenta como prototipo aprobado

## 1. Qué es y de dónde sale

Es la versión de cada pantalla que una persona aprobó como referencia para que los
desarrolladores construyan o conecten. Vive en la propia SCR, junto a `validation.accessibility`,
nunca en un mapa aparte. Hay dos fuentes y una pantalla usa una de ellas:

| Fuente | Cuándo | Quién deja la evidencia |
|---|---|---|
| Código | Las pantallas en Angular con datos simulados (micro UI, Shell y DS) | `orquestador-desarrollo` dirige la construcción y `ux-a-desarrollo` la verifica contra la SCR (PRT); Enzo prueba en el navegador, `accessibility-reviewer` deja el ARP |
| Figma | Prototipo en alta fidelidad | `figma-design-validator` compara el nodo con la SCR y registra el bloque |

Stitch y Claude Design son exploración (la IB), no prototipo aprobado.

## 2. Prototipo en código: el Validado de la SCR

No agrega campos: es el Validado que ya exige `audit_ux.py`. La pantalla (o la SCR que la agrupa)
está en `status: validated` y trae:

```yaml
iteration:
  version: "web-flotas c1b7b9a + microui-monitoring 7d8cfc8 (integration, local con datos simulados), DS 1.17.0"
validation:
  by: Enzo Macalupu
  date: 2026-11-28
  browser: Chrome 131, local con datos simulados
  version: "<la misma cadena que iteration.version>"
  screenshot: design/evidence/<tema>-<fecha>/01-<estado>.png
  accessibility:
    target: implemented
    status: pass
    report: design/accessibility/ARP-NNN-<slug>.md
    version: "<la misma cadena>"
```

La cadena de versión es la misma en los cuatro lugares, letra por letra, y el ARP la repite en
`a11y_review.version`. Es la que el HOF entrega a Desarrollo.

## 3. Prototipo en Figma: `validation.figma`

```yaml
validation:
  figma:
    file: "https://www.figma.com/design/<clave>/<nombre>"
    node: "123:456"
    version: "<versión de Figma o fecha de la última edición observada>"
    states_covered: [default, loading, error, empty, forbidden]
    breakpoints: [1440, 320]
    approved_by: Enzo Macalupu
    approved_at: 2026-11-28
```

- Es el único lugar de la SCR donde se admite un enlace de Figma (excepción a B7 de
  `ui-spec-writer`).
- `approved_by` y `approved_at` transcriben una aprobación humana que ya ocurrió. El agente no la
  pone.
- `states_covered` lista solo lo que se vio en Figma. Si falta un estado de `required_states`, la
  pantalla queda CONDITIONAL y el estado faltante va como condición en el HOF.
- Si el nodo cambió después de aprobarse, la aprobación no vale para la nueva versión: se vuelve a
  validar.
- La accesibilidad de un prototipo en Figma es un diagnóstico preliminar. El ARP sobre lo
  construido queda como condición para Desarrollo.

## 4. Preparación de cada pantalla

`scripts/validar_hof.py --kb` la calcula para cada pantalla del HOF:

| Resultado | Cuándo |
|---|---|
| READY | Validada en código con prueba, captura y ARP pass de la misma versión; o Figma aprobado que cubre todos los `required_states` |
| CONDITIONAL | Figma aprobado al que le faltan estados |
| NOT_READY | Sin prototipo aprobado; en código pero sin Validado, o con un ARP que no pasa |

El paquete toma el peor resultado de sus pantallas. Una pregunta abierta que bloquea lo deja en
NOT_READY, aunque todas las pantallas estén listas.

## 5. Lo que ya no cuenta como prototipo aprobado

- Un DTM con `governed_design`: no hay ninguno en la KB. Se dejó en la versión 2.0.0 (2026-11-28,
  decisión de Enzo).
- Stitch registrado como diseño gobernado: Stitch no hace alta fidelidad.
- Una rama `CLF_Feature_<US>` fusionada sin la prueba de Enzo: es trazabilidad, no aprobación.
