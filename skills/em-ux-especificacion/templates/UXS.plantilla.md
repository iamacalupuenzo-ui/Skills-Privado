---
okf_version: "0.2"
id: UXS-NNN
type: UX Design Specification
title: "UXS-NNN — <tema>: especificación de diseño UX/UI"
description: "Especificación consolidada del paquete DSP-NNN: N UXR, N flujos, N pantallas, la exploración y lo construido."
tags: [ux-design-specification, dsp-NNN, ux-ui]
status: draft
generated: {by: "em-ux-especificacion/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: DSP-NNN, resource: /requirements/scope-packs/DSP-NNN-<slug>.md}
  - {id: IB-NNN, resource: /design/explorations/IB-NNN-<slug>.md}
---

# UXS-NNN — <tema>

> Esta especificación indexa y evalúa los artefactos de diseño; no los duplica. El contenido vive en cada artefacto enlazado. Es un borrador para revisión humana.

## 1. Alcance y escenario

- **Producto / iniciativa:** CL2 Flotas, <tema> (paquete DSP-NNN), <plataforma>.
- **Historias en alcance:** HU-NN-NN.
- **Design System:** `@comsatel/ui-components` <versión>.
- **Corte de la entrega:** <N pantallas de N flujos>.
- **Estado de construcción:** <qué está construido y dónde, con rama y commit; o «sin información»>.

## 2. Artefactos del conjunto

| Tipo | ID | Archivo | Estado | Preparación |
|---|---|---|---|---|
| UX Requirement | UXR-NNN | [UXR-NNN-<slug>](../ux-requirements/UXR-NNN-<slug>.md) | draft | <preguntas abiertas> |
| User Flow | FLW-NNN | [FLW-NNN-<slug>](../user-flows/FLW-NNN-<slug>.md) | draft | <estado> |
| Screen | SCR-NNN | [SCR-NNN-<slug>](../screens/SCR-NNN-<slug>.md) | draft | <estado> |
| Intent Brief | IB-NNN | [IB-NNN-<slug>](../explorations/IB-NNN-<slug>.md) | <estado> | <capturas y validación> |

## 3. Resultado de la auditoría

- **Herramientas:** `audit_ux.py --exigir-uxs --paquetes DSP-NNN` y `validar_uxs.py`.

| ID | Hallazgo | Severidad | Artefacto y sección | Skill dueño | Estado |
|---|---|---|---|---|---|
| Q-UXS-1 | <hallazgo con evidencia> | <Mayor, Media o Menor> | <dónde> | <skill o rol> | Abierto |

## 4. Matriz de trazabilidad por pantalla

| SCR | US | UXR | FLW | Estados | Exploración | Construido | ARP | Preguntas abiertas |
|---|---|---|---|---|---|---|---|---|
| SCR-NNN | HU-NN-NN | UXR-NNN | FLW-NNN | <N> | IB-NNN | <sí, dónde, o no> | <ARP-NNN o —> | <IDs> |

## 5. Preguntas abiertas y decisiones humanas pendientes

| ID | Pregunta o decisión | Responsable | Prioridad | Bloquea |
|---|---|---|---|---|
| UXR-NNN-Q1 | <pregunta> | <rol> | <prioridad> | <No o qué> |

## 6. Preparación por consumidor

| Consumidor | Veredicto | Razón y bloqueos | Skill siguiente |
|---|---|---|---|
| Exploración en baja fidelidad (fase 4, antes de la UXS) | **<veredicto>** | <IB con capturas y validación; qué falta> | `em-ux-exploracion` |
| Desarrollo | **<veredicto>** | <qué puede construir y qué queda pospuesto> | `ux-a-desarrollo` |
| QA | **<veredicto>** | <estados definidos; qué falta> | `test-case-generator` |

## 7. Registro de orquestación

| Pasada | Skill | Artefactos | Verificación |
|---|---|---|---|
| 1 | `em-ux-especificacion` | UXS-NNN | `validar_uxs.py` y `audit_ux.py --exigir-uxs` |

## 8. Validación humana

- **Estado:** Pendiente
- **Responsable:** Enzo Macalupu (UX/UI)
- **Fecha:** —
- **Decisión humana requerida:** confirmar que esta consolidación refleja el estado del paquete DSP-NNN.
