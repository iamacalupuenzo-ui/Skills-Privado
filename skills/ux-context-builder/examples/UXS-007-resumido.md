---
okf_version: "0.2"
id: UXS-007
type: UX Design Specification
title: "UXS-007 — Identidad visual del Cliente y del Producto: especificación de diseño UX/UI"
description: "Especificación consolidada del paquete DSP-009: 2 UXR, 2 flujos, 5 pantallas, la exploración en baja fidelidad (IB-025) y el front construido por Desarrollo."
tags: [ux-design-specification, dsp-009, ux-ui, web-cliente, backoffice, identidad-visual]
status: draft
generated: {by: "ux-context-builder/2.0", at: "2026-11-26T19:00:00-05:00"}
sources:
  - {id: DSP-009, resource: /requirements/scope-packs/DSP-009-paquete-identidad-visual-cliente-producto.md}
  - {id: DEC-005, resource: /decisions/ux-ui/decisiones/DEC-005-decisiones-de-enzo-2026-10-14.md}
  - {id: IB-025, resource: /design/explorations/IB-025-baja-fidelidad-flw-052-053-identidad-cliente-producto.md}
---

# UXS-007 — Identidad visual del Cliente y del Producto

> Esta especificación indexa y evalúa los artefactos de diseño; no los duplica. Es un borrador para revisión humana: nada de lo que indexa está aprobado por esta especificación.

## 1. Alcance y escenario

- **Producto / iniciativa:** CL2 Flotas, Identidad visual del Cliente y del Producto (DSP-009), Web Cliente y BackOffice.
- **Historias en alcance:** HU-01-14 (Cliente) y HU-01-16 (Producto).
- **Design System:** `@comsatel/ui-components` 1.17.0.
- **Corte de la entrega:** 5 pantallas de 2 flujos (SCR-092 a 094 en FLW-052; SCR-095 y 096 en FLW-053).
- **Estado de construcción (2026-11-26):** front de Desarrollo fusionado a `integration` (`web-flotas` c1b7b9a, `microui-monitoring` 7d8cfc8); validado en local con datos simulados.

## 2. Artefactos del conjunto

| Tipo | ID | Archivo | Estado | Preparación |
|---|---|---|---|---|
| UX Requirement | UXR-140 | [UXR-140-personalizar-identidad-visual-cliente](../ux-requirements/UXR-140-personalizar-identidad-visual-cliente.md) | draft | CONDITIONAL: 4 preguntas abiertas, ninguna bloquea |
| User Flow | FLW-052 | [FLW-052-identidad-visual-cliente](../user-flows/FLW-052-identidad-visual-cliente.md) | draft | Recorrido sin huecos en IB-025 |
| Screen | SCR-092 a SCR-094 | [SCR-092-094-identidad-visual-cliente](../screens/SCR-092-094-identidad-visual-cliente.md) | draft | Con inventario del DS y brechas |
| Intent Brief | IB-025 | [IB-025-baja-fidelidad-flw-052-053-identidad-cliente-producto](../explorations/IB-025-baja-fidelidad-flw-052-053-identidad-cliente-producto.md) | accepted | Validada por Enzo; capturas en `captures` |

## 3. Resultado de la auditoría

- **Herramientas:** `audit_ux.py --exigir-uxs --paquetes DSP-009` y `validar_uxs.py`.

| ID | Hallazgo | Severidad | Artefacto y sección | Skill dueño | Estado |
|---|---|---|---|---|---|
| Q-UXS-1 | Sin isotipo (DH-659), el menú contraído recorta el logotipo horizontal | Mayor | UXR-010-Q8; SCR-092 | Enzo Macalupu (UX/UI) | Diferida |
| Q-UXS-2 | No hay ARP: la accesibilidad de lo construido no se evaluó | Mayor | SCR-092 a SCR-096 | `accessibility-reviewer` | Pendiente |

## 4. Matriz de trazabilidad por pantalla

| SCR | US | UXR | FLW | Estados | Exploración | Construido | ARP | Preguntas abiertas |
|---|---|---|---|---|---|---|---|---|
| SCR-092 | HU-01-14 | UXR-140 | FLW-052 | 14 | IB-025 | Sí, validado en local | — | 140-Q1 a Q4 |
| SCR-093 | HU-01-14 | UXR-140 | FLW-052 | 7 | IB-025 | Sí, validado en local | — | 140-Q1 |
| SCR-094 | HU-01-14 | UXR-140 | FLW-052 | 7 | IB-025 | Sí, validado en local | — | 140-Q4 |

## 5. Preguntas abiertas y decisiones humanas pendientes

| ID | Pregunta o decisión | Responsable | Prioridad | Bloquea |
|---|---|---|---|---|
| UXR-140-Q1 | El diálogo de retirar no avisa que se pierden los valores propios | Product Owner | Media | No |
| UXR-140-Q4 | Textos provisionales | UX | Baja | No |

## 6. Preparación por consumidor

| Consumidor | Veredicto | Razón y bloqueos | Skill siguiente |
|---|---|---|---|
| Exploración en baja fidelidad (fase 4, antes de la UXS) | **READY** | IB-025 recorrió FLW-052 y FLW-053 sin huecos, tiene sus capturas y la validación de Enzo | `ux-design-explorer` |
| Desarrollo | **CONDITIONAL** | Ya construyó y fusionó a `integration`. Quedan las preguntas del PO y los textos, que cambian copias y no estructura | `ux-a-desarrollo` |
| QA | **CONDITIONAL** | 28 estados definidos en 3 pantallas con resultado visible. Faltan el ARP y los textos finales | `test-case-generator` |

## 7. Registro de orquestación

| Pasada | Skill | Artefactos | Verificación |
|---|---|---|---|
| 1 | `ux-requirements-analyzer`, `user-flow-designer`, `ui-spec-writer` | UXR-140, FLW-052, SCR-092 a 094 | Revisión en MR |
| 2 | `ux-design-explorer` | IB-025 | Recorrido de los dos flujos sin huecos |
| 3 | `ux-context-builder` | UXS-007 | `validar_uxs.py` y `audit_ux.py --exigir-uxs` |

## 8. Validación humana

- **Estado:** Pendiente
- **Responsable:** Enzo Macalupu (UX/UI)
- **Fecha:** —
- **Decisión humana requerida:** confirmar que esta consolidación refleja el estado de DSP-009 y programar el ARP de lo construido.
