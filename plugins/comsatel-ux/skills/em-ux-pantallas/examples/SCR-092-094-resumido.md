---
okf_version: "0.2"
id: "SCR-092-094"
type: Screen
title: "SCR-092 a SCR-094 — Identidad visual del Cliente en Web Cliente"
description: "Editor con el origen de cada elemento, confirmación del retiro y acceso no disponible de la identidad visual del Cliente."
tags: [ux-ui, screen, dsp-009, identidad-visual, cliente, web-cliente]
status: draft
generated: {by: "em-ux-pantallas/2.0", at: "2026-11-26T18:30:00-05:00"}
sources:
  - {id: FLW-052, resource: /design/user-flows/FLW-052-identidad-visual-cliente.md}
  - {id: HU-01-14, resource: /requirements/context-packs/user-stories/HU-01-14-personalizar-identidad-visual-cliente.md}
  - {id: UXR-140, resource: /design/ux-requirements/UXR-140-personalizar-identidad-visual-cliente.md}
  - {id: SCR-011-013, resource: /design/screens/SCR-011-013-identidad-visual-distribuidor.md}
research:
  investigation: no-aplica
  decision: DEC-005
  decision_reused: true
  motivo: "Reutiliza el editor del Distribuidor (SCR-011 a 013) con las decisiones de DEC-005. Lo propio del Cliente ya lo decidieron el PO y el analista en HU-01-14 (Q2, Q5, AC-10)."
screens:
  - id: SCR-092
    flow: FLW-052
    requirements: [HU-01-14, AC-1, AC-2, AC-9, AC-10, UXR-140, UXR-014]
    required_states: [default, loading, empty-no-aplica, error, disabled, heredada, parcial, personalizada, sin-elemento-propio, contraste-insuficiente, cambio-concurrente, salir-con-cambios]
    responsive: [desktop, mobile]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav, focus-visible, accessible-names, status-announcement, no-drag-only]
    components: [AppLayout, PageHeader, Tabs, FormField, Input, FileUpload, Tag, Button, Banner, Modal]
    tokens: [--color-background-canvas, --color-text-base-default, --color-border-focused, --layout-gap-lg]
  - id: SCR-093
    flow: FLW-052
    requirements: [HU-01-14, AC-4, AC-10, UXR-014]
    required_states: [default, loading, empty-no-aplica, error, disabled, confirmation]
    responsive: [desktop, mobile]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav, focus-trap, focus-return, accessible-names]
    components: [Modal, Button, Banner]
    tokens: [--elevation-surface-overlay, --color-background-danger-default]
  - id: SCR-094
    flow: FLW-052
    requirements: [HU-01-14, AC-6, AC-8, UXR-013]
    required_states: [default, loading-no-aplica, empty-no-aplica, error, disabled-no-aplica, unauthorized, funcion-no-habilitada]
    responsive: [desktop, mobile]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav, focus-visible]
    components: [AppLayout, PageHeader, EmptyState]
    tokens: [--color-background-canvas, --color-text-base-default]
---

# SCR-092 a SCR-094 — Identidad visual del Cliente en Web Cliente

**Antes de leer:** ¿en qué se diferencia el editor del Cliente del editor del Distribuidor (SCR-011)?

## En 30 segundos

Es el mismo editor de SCR-011 con tres diferencias: cada elemento dice de dónde viene; no se puede
guardar sin al menos un elemento propio; y «Retirar identidad propia» solo aparece cuando hay algo
propio. Sin permiso o sin la función habilitada se ve SCR-094.

> **[Fuente]** historia, BR o DH · **[Reutiliza]** SCR-011 a 013 · **[Construido]** observado en `microui-monitoring`, no aprobado · **[PENDIENTE: ID]** pregunta abierta. Los textos entre comillas son provisionales hasta UX writing (UXR-140-Q4).

## SCR-092 — Editor con el origen de cada elemento

**Actor:** Administrador del Cliente, desde «Ajustes › Identidad visual» **[Fuente: AC-6]**.

**Jerarquía** **[Reutiliza SCR-011, D3 a D6]**: encabezado con migas, pestañas «Marca» y «Colores»,
vista previa al lado, pie con Cancelar y «Guardar cambios»; debajo, «Retirar identidad propia».

**Lo que cambia frente a SCR-011:**

| Elemento | Cliente (SCR-092) | Fuente |
|---|---|---|
| Origen de cada elemento | Etiqueta «Propio», «Heredado del Distribuidor» o «Heredado del Producto» | AC-9 |
| Guardar sin elementos propios | Se bloquea: «Personaliza al menos un elemento o usa Retirar.» | HU-01-14-Q5 |
| Retirar en estado heredado | No se muestra | AC-10 |

**Estados:**

| Estado | Qué se ve | Fuente |
|---|---|---|
| loading | «Cargando identidad visual…» | [Construido] |
| error | «No se pudo cargar la identidad visual» con Reintentar | [Construido] |
| heredada / parcial / personalizada | Elementos con su etiqueta; Retirar solo en parcial y personalizada | AC-9, AC-10 |
| sin-elemento-propio | Mensaje junto a las acciones; el foco se queda | HU-01-14-Q5 |
| contraste-insuficiente | «El contraste no es el permitido. Elige otro color para guardar.» | [Reutiliza D2] |
| disabled | «Guardando…», sin doble envío | [Reutiliza X-15] |
| cambio-concurrente | Aviso: se releyó lo vigente y se conservó lo escrito | [Construido] |
| salir-con-cambios | Diálogo antes de descartar | [Reutiliza X-14] |

`empty` no aplica: siempre hay una identidad resuelta (Distribuidor o Producto) **[Fuente: AC-9]**.

**Responsive** **[Reutiliza SCR-011]**: en móvil, editor y vista previa se apilan y las acciones siguen al alcance.

**Accesibilidad:** el éxito se anuncia sin mover el foco; el logotipo se carga también con el botón, no solo arrastrando.

## SCR-093 — Confirmación del retiro

Diálogo que se abre desde «Retirar identidad propia» **[Reutiliza SCR-012]**. Explica que el
Cliente vuelve a la identidad heredada **[Fuente: AC-4]**. Foco inicial en Cancelar; Escape cierra;
el foco vuelve al botón que lo abrió. Si los valores propios se pierden está
**[PENDIENTE: UXR-140-Q1]**; el texto no promete ninguna de las dos.

## SCR-094 — Acceso no disponible

Estado vacío en lugar del editor, con el mismo encabezado **[Reutiliza SCR-013]**.

| Variante | Texto | Fuente |
|---|---|---|
| unauthorized | «No tienes permiso para configurar la identidad de tu Cliente» | AC-6, AC-8 |
| funcion-no-habilitada | «Esta configuración no está habilitada para tu empresa» | [Construido] |

## Decisiones abiertas

UXR-140-Q1 (texto del retiro) y UXR-140-Q4 (UX writing). Ninguna bloquea la especificación.

## Inventario del Design System y brechas

Cada pieza con su componente de `@comsatel/ui-components` 1.17.0 (la versión de `microui-monitoring`).

| Pieza | Componente del DS | Estado |
|---|---|---|
| Encabezado y migas | `cs-page-header` | Existe |
| Pestañas «Marca» y «Colores» | `cs-tabs`, `cs-tab` | Existe. Brecha V-06: sin estado de error en la pestaña |
| Logotipo | `cs-file-dropzone`, `cs-file-item` | Existe. Brecha M-08: no muestra el archivo actual |
| Selector de color | — | Brecha C16 `cs-color-picker`: selector local del producto |
| Etiqueta de origen | `cs-tag` | Existe |
| Diálogo de retiro (SCR-093) | `cs-modal` con `cs-banner` | Existe |
| Acceso no disponible (SCR-094) | `cs-page-header`, `cs-empty-state` | Existe |

Exploración en baja fidelidad: IB-025.

# Historial

| Fecha | Cambio |
|---|---|
| 2026-11-27 | Inventario contrastado con el código (paridad KB-código). |
| 2026-11-26 | Creación desde FLW-052. |
