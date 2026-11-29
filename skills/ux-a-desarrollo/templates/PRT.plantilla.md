---
okf_version: "0.2"
id: PRT-NNN
type: Prototype Build Plan
title: "PRT-NNN — Encargo y verificación del prototipo de DSP-NNN (<nombre del paquete>)"
description: "Qué construir en cada pantalla de DSP-NNN con datos simulados y cómo va su verificación contra la SCR."
tags: [ux-ui, prototipo, dsp-NNN, <tema>]
status: draft
generated: {by: "ux-a-desarrollo/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: UXS-NNN, resource: /design/specs/UXS-NNN-<slug>.md}
  - {id: SCR-NNN, resource: /design/screens/SCR-NNN-<slug>.md}
prototype:
  package: DSP-NNN
  uxs: UXS-NNN
  screens: [SCR-NNN]
  ds: "<versión de @comsatel/ui-components>"
  repos:
    - {repo: <shell>, commit: <commit o «por construir»>}
    - {repo: <micro UI>, commit: <commit o «por construir»>}
  open_questions: []
---

# PRT-NNN — Encargo y verificación del prototipo de DSP-NNN

**Antes de leer:** <pregunta cuya respuesta está en el documento>

## En 30 segundos

<Qué se construye, en qué estado está cada pantalla y qué falta, en tres líneas como máximo.>

## Qué construir

Fuente: [UXS-NNN](../specs/UXS-NNN-<slug>.md). Cada pantalla enlaza su SCR; aquí va solo lo que
el constructor necesita.

### SCR-NNN — <nombre>

- **Dónde va:** <micro UI, ruta y lugar en el Shell>.
- **Estados:** <todos los `required_states` de la SCR sin los `-no-aplica`, con cómo se muestra lo no obvio>.
- **Reglas:** <reglas de negocio con su ID>.
- **Componentes del DS:** <lista>. **Brechas:** <entradas de GAPS.md o ninguna>.
- **Textos:** <los de la SCR; los provisionales se marcan aquí, no en la interfaz>.

## Datos simulados

| Pantalla | Qué datos usa | Ruta del mock o contrato |
|---|---|---|
| SCR-NNN | <datos> | <ruta del mock BFF; lo que no existe: «lo define Desarrollo»> |

## Decisiones y preguntas abiertas

| ID | Qué dice o qué falta decidir | Qué hace el constructor |
|---|---|---|
| DEC-NNN | <decisión> | <la respeta, o «mejora futura: no se aplica»> |
| UXR-NNN-Q1 | <pregunta> (responde <PO, Arquitectura…>) | <opción simple y reversible que se construye> |

## Verificación

| Pantalla | Versión probada | Estado y qué falta |
|---|---|---|
| SCR-NNN | <commits y DS, o «—»> | Por construir |

## Cambios devueltos a la documentación

| Cambio en lo construido | Documento actualizado | Skill y validador |
|---|---|---|
| <ninguno todavía> | — | — |
