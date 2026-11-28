---
okf_version: "0.2"
id: ARP-NNN
type: Accessibility Report
title: "ARP-NNN — Informe de accesibilidad de SCR-NNN (<tema>)"
description: "Evaluación WCAG 2.2 AA de lo construido, levantado en local con datos simulados: <resultado en una frase>."
tags: [ux-ui, accessibility, dsp-NNN, <tema>]
status: draft
generated: {by: "accessibility-reviewer/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: SCR-NNN, resource: /design/screens/SCR-NNN-<slug>.md}
a11y_review:
  screen: [SCR-NNN]
  target: implemented
  result: fail
  blocking: [H1]
  version: "<repo> <commit> + <repo> <commit> (<rama>, local con datos simulados), DS <versión>"
  requirements_checked: [WCAG-2.2-AA, keyboard-nav, focus-visible, accessible-names, contrast, reflow, target-size]
---

# ARP-NNN — Informe de accesibilidad de SCR-NNN

**Antes de leer:** <pregunta cuya respuesta está en el informe>

## En 30 segundos

<Resultado, qué falla y quién lo corrige, en tres líneas como máximo.>

## Alcance y método

> Revisión de lo implementado en local, no certificación. Nada se marca `verified` ni `approved`.

- **Entorno:** <Shell y micro UI con puertos, usuario simulado y estados simulados en el navegador>.
- **Medición:** Chrome con Playwright a 1440 × 900 y 320 × 700; axe-core <versión>; teclado con `document.activeElement`; atributos ARIA; regiones de estado; tamaño de los objetivos.
- **Estados medidos con axe:** <lista>.
- **Capturas:** [<qué muestra>](../evidence/<tema>-AAAA-MM-DD/01-<estado>.png).
- **No evaluado:** <lector de pantalla real, zoom al 200 % y 400 %, táctil real, estados no observados y por qué>.

## Hallazgos

| ID | Hallazgo | Estado |
|---|---|---|
| H1 | <control, medida frente a lo que pide WCAG, criterio y dueño> | **Abierto, de <la pantalla, el Shell o el Design System>** |
| O1 | <observación que no falla AA> | Observación |

## Criterios evaluados

| Criterio WCAG 2.2 | Resultado | Evidencia |
|---|---|---|
| 1.4.3 Contraste (AA) | **fail** | H1 |
| 2.1.1 Teclado (A) | pass | <qué se recorrió> |

## Móvil (320 px)

| Prueba | Resultado |
|---|---|
| Página sin desborde horizontal | <pass o fail> |
| axe a 320 px | <hallazgos nuevos o ninguno> |
| Táctil real | no evaluado |

## Siguiente paso

<Quién corrige cada bloqueante, qué se reevalúa y qué falta para el Validado: la prueba con Enzo en el navegador.>
