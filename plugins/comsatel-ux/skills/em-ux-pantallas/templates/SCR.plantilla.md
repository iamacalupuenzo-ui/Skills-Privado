---
okf_version: "0.2"
id: "SCR-NNN"
type: Screen
title: "SCR-NNN — <qué resuelve la pantalla>"
description: "<una frase: qué ve y qué hace el actor>"
tags: [ux-ui, screen, dsp-NNN, <tema>, <plataforma>]
status: draft
generated: {by: "em-ux-pantallas/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: FLW-NNN, resource: /design/user-flows/FLW-NNN-<slug>.md}
  - {id: HU-NN-NN, resource: /requirements/context-packs/user-stories/HU-NN-NN-<slug>.md}
  - {id: UXR-NNN, resource: /design/ux-requirements/UXR-NNN-<slug>.md}
research:
  investigation: no-aplica
  decision: DEC-NNN
  decision_reused: true
  motivo: "<por qué no hay investigación nueva y qué decisión vigente se reutiliza>"
screens:
  - id: SCR-NNN
    flow: FLW-NNN
    requirements: [HU-NN-NN, AC-1, UXR-NNN]
    required_states: [default, loading, empty-no-aplica, error, disabled]
    responsive: [desktop, mobile]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav, focus-visible]
    components: [PageHeader, Button]
    tokens: [--color-text-base-default, --layout-gap-lg]
---

# SCR-NNN — <qué resuelve la pantalla>

**Antes de leer:** <la pregunta que esta especificación responde>

## En 30 segundos

<Qué ve el actor, qué puede hacer y la diferencia clave frente a una pantalla base, en tres líneas.>

> **[Fuente]** historia, BR o DH · **[Reutiliza]** pantalla base · **[Construido]** observado en el código, no aprobado · **[PENDIENTE: ID]** pregunta abierta. Los textos entre comillas son provisionales hasta UX writing.

## SCR-NNN — <nombre>

**Actor:** <quién y desde dónde entra> **[Fuente: AC-N]**.

**Jerarquía:** <de arriba abajo: encabezado, contenido principal, acciones>.

**Estados:**

| Estado | Qué se ve | Fuente |
|---|---|---|
| default | <contenido con datos> | AC-N |
| loading | «Cargando…» | FLW-NNN |
| error | «No se pudo cargar» con Reintentar; no se cambió nada | FLW-NNN X-NN |
| disabled | Durante guardar: sin doble envío | FLW-NNN |

`empty` no aplica: <por qué>.

**Responsive:** <qué se apila o cambia en móvil>.

**Accesibilidad:** <foco inicial, qué se anuncia, alternativa al arrastre si la hay>.

## Decisiones abiertas

<IDs de las preguntas del UXR y si bloquean. «Ninguna» si no hay.>

## Inventario del Design System y brechas

Cada pieza con su componente de `@comsatel/ui-components` <versión> (la del producto).

| Pieza | Componente del DS | Estado |
|---|---|---|
| Encabezado | `cs-page-header` | Existe |
| Acción principal | `cs-button` | Existe |

# Historial

| Fecha | Cambio |
|---|---|
| AAAA-MM-DD | Creación desde FLW-NNN. |
