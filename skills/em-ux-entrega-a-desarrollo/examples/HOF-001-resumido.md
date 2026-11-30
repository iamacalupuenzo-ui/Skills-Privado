---
okf_version: "0.2"
id: HOF-001
type: UX Development Handoff
title: "HOF-001 — Pase a Desarrollo de DSP-009 (Identidad visual del Cliente y del Producto)"
description: "Qué reciben los desarrolladores de DSP-009: el front ya está construido con datos simulados, pero ninguna pantalla tiene todavía el Validado, así que el pase no está listo."
tags: [ux-ui, handoff, dsp-009, identidad-visual]
status: draft
generated: {by: "em-ux-entrega-a-desarrollo/2.0", at: "2026-11-28T21:30:00-05:00"}
sources:
  - {id: UXS-007, resource: /design/specs/UXS-007-dsp-009-identidad-visual-cliente-producto.md}
  - {id: SCR-092-094, resource: /design/screens/SCR-092-094-identidad-visual-cliente.md}
  - {id: SCR-095-096, resource: /design/screens/SCR-095-096-identidad-visual-base-producto.md}
  - {id: ARP-055, resource: /design/accessibility/ARP-055-scr-092-094-identidad-visual-cliente.md}
handoff:
  package: DSP-009
  uxs: UXS-007
  screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]
  result: NOT_READY
  blocking: [B1, B2, B3]
  conditions: [C1]
  human_review: {status: pending, reviewer: Enzo Macalupu}
---

# HOF-001 — Pase a Desarrollo de DSP-009

> Ejemplo resumido construido con el estado real de DSP-009 al 2026-11-28. En la KB todavía no
> hay un HOF de este paquete.

**Antes de leer:** si el front ya está fusionado en `integration`, ¿por qué el pase a Desarrollo
todavía no está listo?

## En 30 segundos

Las cinco pantallas están construidas en código con datos simulados, pero ninguna tiene el
Validado: falta la prueba de Enzo en el navegador. Además, el ARP del Cliente falla por dos
hallazgos (del Design System y del Shell) y el del Producto no existe. El pase es NOT_READY.

## Qué se entrega

- **Paquete:** DSP-009 (Identidad visual del Cliente y del Producto), historias HU-01-14 y HU-01-16.
- **Especificación:** [UXS-007](../specs/UXS-007-dsp-009-identidad-visual-cliente-producto.md). Este documento no la repite: dice qué hacer con ella.
- **Repositorios:** Cliente en `web-flotas` c1b7b9a y `microui-monitoring` 7d8cfc8; Producto en `web-backoffice` b118f77 y `microui-bo-tenants` 9768888. Todo en `integration`.
- **Design System:** `@comsatel/ui-components` 1.17.0.

## Prototipo aprobado

| Pantalla | Prototipo y versión | Preparación |
|---|---|---|
| SCR-092, SCR-093, SCR-094 | Código: `web-flotas` c1b7b9a + `microui-monitoring` 7d8cfc8, DS 1.17.0 | NOT_READY: sin Validado y con ARP-055 en fail |
| SCR-095, SCR-096 | Código: `web-backoffice` b118f77 + `microui-bo-tenants` 9768888, DS 1.17.0 | NOT_READY: sin Validado ni ARP |

## Qué construir o conectar

### SCR-092 a SCR-094 — Identidad visual del Cliente

- **Estados:** los `required_states` de la [SCR](../screens/SCR-092-094-identidad-visual-cliente.md); en local se comprobaron edición, guardado, retiro, 403, error 503 y 320 px.
- **Componentes del DS:** AppLayout, PageHeader, Tabs, FormField, Input, FileUpload, Tag, Button, Banner, Modal y EmptyState. **Brechas:** el contraste del botón destructivo (H1 de ARP-055) va a GAPS.md.
- **Datos simulados a reemplazar:** la carga y el guardado de la identidad del Cliente; el contrato lo fija Desarrollo con el PO (UXR-140-Q2).
- **Accesibilidad:** [ARP-055](../accessibility/ARP-055-scr-092-094-identidad-visual-cliente.md), fail por H1 y H2.

### SCR-095 y SCR-096 — Identidad base del Producto

- **Estados:** los de la [SCR](../screens/SCR-095-096-identidad-visual-base-producto.md); en local solo se vio la carga inicial.
- **Componentes del DS:** los que lista la SCR. **Brechas:** ninguna registrada.
- **Datos simulados a reemplazar:** la identidad base y el conteo de Distribuidores que la reciben (UXR-139-Q1).
- **Accesibilidad:** se evalúa sobre lo construido; todavía no hay ARP.

## Bloqueos y condiciones

| ID | Qué falta y quién lo resuelve | Efecto |
|---|---|---|
| B1 | Prueba de Enzo en el navegador y captura de las cinco pantallas (`ux-a-desarrollo`) | Impide el pase |
| B2 | ARP-055 en fail: H1 es del Design System (`flujo-ds`) y H2 del Shell (`orquestador-desarrollo`) | Impide el pase |
| B3 | ARP de SCR-095 y SCR-096 sobre lo construido (`em-ux-accesibilidad`) | Impide el pase |
| C1 | Textos provisionales (UXR-139-Q4 y UXR-140-Q4): Desarrollo usa los de la SCR hasta que el PO los cierre | No impide el pase |

## Decisiones y preguntas abiertas

| ID | Qué dice o qué falta decidir | Responsable |
|---|---|---|
| DEC-005 | El editor del Cliente reutiliza el del Distribuidor | Enzo Macalupu |
| UXR-140-Q1 | Si el diálogo de retirar avisa que se pierden los valores propios | Product Owner |
| UXR-010-Q8 | Isotipo, diferido a la siguiente versión | Product Owner |

## Revisión humana

- **Estado:** pendiente.
- **Revisa:** Enzo Macalupu (UX/UI). Al aprobar se registra `human_review` con su nombre y la fecha.
