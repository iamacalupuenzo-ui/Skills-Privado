# Anatomía del ARP

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Secciones
4. Valores permitidos

## 1. Dónde vive y cómo se llama

`design/accessibility/ARP-NNN-scr-NNN[-NNN]-<tema>.md`. Uno por pantalla o por grupo de pantallas
de la misma SCR. El número es el siguiente libre y se conserva al reevaluar. La evidencia va en
`design/evidence/<tema>-<AAAA-MM-DD>/` y se enlaza con ruta relativa.

## 2. Frontmatter

```yaml
okf_version: "0.2"
id: ARP-NNN
type: Accessibility Report
title: "ARP-NNN — Informe de accesibilidad de SCR-NNN (<tema>)"
description: "<resultado en una frase y por qué>"
tags: [ux-ui, accessibility, dsp-NNN, <tema>]
status: draft
generated: {by: "accessibility-reviewer/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: SCR-NNN, resource: /design/screens/SCR-NNN-<slug>.md}
a11y_review:
  screen: [SCR-NNN, SCR-NNN]        # lista; una sola pantalla puede ir sin lista
  target: implemented
  result: fail
  blocking: [H1]
  version: "<repo> <commit> + <repo> <commit> (<rama>, local con datos simulados), DS <versión>"
  previous_version: "<versión de la evaluación anterior, si la hay>"
  requirements_checked: [WCAG-2.2-AA, keyboard-nav, focus-visible, contrast, reflow, target-size]
```

`screen` va como lista de identificadores: la compuerta G5, el Validado y el handoff comparan
identificadores, no texto. «SCR-092, SCR-093 y SCR-094» como texto no lo lee nadie.

## 3. Secciones

| Sección | Qué lleva |
|---|---|
| Antes de leer y En 30 segundos | La pregunta y el resultado en tres líneas, con quién lo arregla |
| `## Alcance y método` | Entorno, `version`, herramientas, estados medidos, capturas y **No evaluado** |
| `## Hallazgos` | Tabla `ID · Hallazgo · Estado`: H para lo que falla, O para observaciones |
| `## Criterios evaluados` | Tabla `Criterio · Resultado · Evidencia`, una fila por criterio medido |
| `## Móvil (320 px)` | Reflujo, axe y táctil |
| `## Siguiente paso` | Quién corrige qué y qué falta para el Validado |
| `## Iteración N (<versión>)` | Solo al reevaluar: qué cambió y el nuevo resultado |

## 4. Valores permitidos

| Campo | Valores | Nota |
|---|---|---|
| `target` | implemented, spec, figma-node | `html` es antiguo: se escribe implemented |
| `result` | pass, pass-with-observations, fail, inconclusive | Con guion, no con guion bajo |
| `status` | draft, in_review | Nunca approved ni verified |
| `blocking` | Lista de H del informe | Vacía en pass; no vacía en fail |
