---
okf_version: "0.2"
id: HOF-NNN
type: UX Development Handoff
title: "HOF-NNN — Pase a Desarrollo de DSP-NNN (<nombre del paquete>)"
description: "Qué reciben los desarrolladores de DSP-NNN: <resultado en una frase>."
tags: [ux-ui, handoff, dsp-NNN, <tema>]
status: draft
generated: {by: "em-ux-entrega-a-desarrollo/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: UXS-NNN, resource: /design/specs/UXS-NNN-<slug>.md}
  - {id: SCR-NNN, resource: /design/screens/SCR-NNN-<slug>.md}
handoff:
  package: DSP-NNN
  uxs: UXS-NNN
  screens: [SCR-NNN]
  result: NOT_READY
  blocking: [B1]
  conditions: []
  human_review: {status: pending, reviewer: Enzo Macalupu}
---

# HOF-NNN — Pase a Desarrollo de DSP-NNN

**Antes de leer:** <pregunta cuya respuesta está en el documento>

## En 30 segundos

<Resultado, qué falta y quién lo resuelve, en tres líneas como máximo.>

## Qué se entrega

- **Paquete:** DSP-NNN (<nombre>), historias <HU-…>.
- **Especificación:** [UXS-NNN](../specs/UXS-NNN-<slug>.md). Este documento no la repite: dice qué hacer con ella.
- **Repositorios:** <Shell y micro UI con su rama y commit, o «por construir»>.
- **Design System:** `@comsatel/ui-components` <versión>.

## Prototipo aprobado

| Pantalla | Prototipo y versión | Preparación |
|---|---|---|
| SCR-NNN | <Código: commits y DS, o Figma: archivo, nodo y versión> | <READY, CONDITIONAL o NOT_READY y por qué> |

## Qué construir o conectar

### SCR-NNN — <nombre>

- **Estados:** los `required_states` de la [SCR](../screens/SCR-NNN-<slug>.md); <los que no se vieron en el prototipo>.
- **Componentes del DS:** <lista>. **Brechas:** <entradas de GAPS.md o ninguna>.
- **Datos simulados a reemplazar:** <qué simula el prototipo y qué contrato lo reemplaza, o «lo define Desarrollo»>.
- **Accesibilidad:** [ARP-NNN](../accessibility/ARP-NNN-<slug>.md) <resultado> o «se evalúa sobre lo construido».

## Bloqueos y condiciones

| ID | Qué falta y quién lo resuelve | Efecto |
|---|---|---|
| B1 | <bloqueo con su dueño> | Impide el pase |
| C1 | <condición que Desarrollo atiende al construir> | No impide el pase |

## Decisiones y preguntas abiertas

| ID | Qué dice o qué falta decidir | Responsable |
|---|---|---|
| DEC-NNN | <desvío o decisión que el código debe respetar> | <quién la tomó> |
| UXR-NNN-Q1 | <pregunta que no bloquea> | <PO, Arquitectura…> |

## Revisión humana

- **Estado:** pendiente.
- **Revisa:** Enzo Macalupu (UX/UI). Al aprobar se registra `human_review` con su nombre y la fecha.
