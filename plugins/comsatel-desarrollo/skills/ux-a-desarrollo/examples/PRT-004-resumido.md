---
okf_version: "0.2"
id: PRT-004
type: Prototype Build Plan
title: "PRT-004 — Encargo y verificación del prototipo de DSP-009 (Identidad visual del Cliente y del Producto)"
description: "Qué se construyó en las cinco pantallas de identidad visual con datos simulados y qué falta para el Validado. Ejemplo resumido con datos reales de la KB al 2026-11-28."
tags: [ux-ui, prototipo, dsp-009, identidad-visual]
status: active
generated: {by: "ux-a-desarrollo/2.0", at: "2026-11-28T22:00:00-05:00"}
sources:
  - {id: UXS-007, resource: /design/specs/UXS-007-dsp-009-identidad-visual-cliente-producto.md}
  - {id: SCR-092-094, resource: /design/screens/SCR-092-094-identidad-visual-cliente.md}
  - {id: SCR-095-096, resource: /design/screens/SCR-095-096-identidad-visual-base-producto.md}
  - {id: ARP-055, resource: /design/accessibility/ARP-055-scr-092-094-identidad-visual-cliente.md}
  - {id: ARP-056, resource: /design/accessibility/ARP-056-scr-095-096-identidad-visual-base-producto.md}
  - {id: DEC-103, resource: /decisions/ux-ui/decisiones/DEC-103-boton-retirar-identidad-no-destructivo-2026-11-26.md}
prototype:
  package: DSP-009
  uxs: UXS-007
  screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]
  ds: "1.17.0"
  repos:
    - {repo: web-flotas, commit: c1b7b9a}
    - {repo: microui-monitoring, commit: 7d8cfc8}
    - {repo: web-backoffice, commit: a4c3289}
    - {repo: microui-bo-tenants, commit: 67d1d4b}
  open_questions: [UXR-140-Q1]
---

# PRT-004 — Encargo y verificación del prototipo de DSP-009

**Antes de leer:** ¿por qué ninguna de las cinco pantallas está en Validado si el front ya está construido?

## En 30 segundos

Las cinco pantallas están construidas con datos simulados (Web Cliente y BackOffice, DS 1.17.0).
Las cinco quedan **Por validar**: los dos ARP fallan y falta la prueba de Enzo en el navegador.
Lo que falla del botón rojo es del Design System; lo demás se corrige en las micro UI y el Shell.

## Qué construir

Fuente: [UXS-007](../specs/UXS-007-dsp-009-identidad-visual-cliente-producto.md), historias HU-01-14
(Cliente) y HU-01-16 (Producto).

### SCR-092 — Editor de identidad del Cliente

- **Dónde va:** `microui-monitoring`, montada en el Shell de Web Cliente (`web-flotas`).
- **Estados:** default, loading, error, disabled, heredada, parcial, personalizada,
  sin-elemento-propio, contraste-insuficiente (bloquea el guardado y lo anuncia), cambio-concurrente,
  permiso-perdido, sesion-vencida y salir-con-cambios (guarda de salida).
- **Reglas:** herencia por elemento desde el Distribuidor (PA-DSP-009-03).
- **Componentes del DS:** `cs-page-header`, `cs-tabs`, `cs-form-field`, `cs-input`, `cs-color-picker`,
  `cs-contrast-meter`, `cs-file-dropzone`, `cs-file-item`, `cs-banner`, `cs-button`, `cs-tag`.
- **Textos:** los de la SCR; los del retiro siguen provisionales hasta UXR-140-Q1.

### SCR-093 — Retirar la identidad propia

- **Dónde va:** `cs-modal` sobre SCR-092.
- **Estados:** default, loading, error, disabled, confirmation y con-cambios-sin-guardar.
- **Reglas:** solo existe con identidad propia; vuelve a la heredada.

### SCR-094 — Sin acceso a la identidad del Cliente

- **Estados:** default, error, unauthorized y funcion-no-habilitada, con `cs-empty-state`.

### SCR-095 — Editor de la identidad base del Producto

- **Dónde va:** `microui-bo-tenants`, montada en el Shell de BackOffice (`web-backoffice`).
- **Estados:** default, loading, error, disabled, contraste-insuficiente, cambio-concurrente,
  permiso-perdido, sesion-vencida y salir-con-cambios.
- **Reglas:** la base del Producto no tiene retiro (HU-01-16 AC-5, BR-260).

### SCR-096 — Sin acceso a la identidad base

- **Estados:** default, error y unauthorized.

## Datos simulados

| Pantalla | Qué datos usa | Ruta del mock o contrato |
|---|---|---|
| SCR-092 a SCR-094 | Identidad del Cliente y la heredada del Distribuidor | Mock BFF del Shell de Web Cliente; el contrato real lo define Desarrollo |
| SCR-095 y SCR-096 | Identidad base del Producto | Mock BFF del Shell de BackOffice; el contrato real lo define Desarrollo |

## Decisiones y preguntas abiertas

| ID | Qué dice o qué falta decidir | Qué hace el constructor |
|---|---|---|
| DEC-103 | «Retirar identidad propia» pasa de botón destructivo a secundario | Mejora futura: no se aplica en este corte |
| UXR-140-Q1 | Textos finales del retiro (responde el PO) | Construye con los textos provisionales de la SCR |

## Verificación

| Pantalla | Versión probada | Estado y qué falta |
|---|---|---|
| SCR-092, SCR-093, SCR-094 | web-flotas c1b7b9a + microui-monitoring 7d8cfc8, DS 1.17.0 | Por validar: ARP-055 en fail (H1 contraste del botón, del DS; nombre del menú de la cuenta, del Shell) y falta la prueba de Enzo |
| SCR-095, SCR-096 | web-backoffice a4c3289 + microui-bo-tenants 67d1d4b, DS 1.17.0 | Por validar: ARP-056 en fail (H1 a H5: error de nombre no anunciado, borde del campo, mensajes contradictorios, título que no es encabezado, menú de la cuenta) y falta la prueba de Enzo |

## Cambios devueltos a la documentación

| Cambio en lo construido | Documento actualizado | Skill y validador |
|---|---|---|
| El retiro no es una acción peligrosa | DEC-103 (2026-11-26), mejora futura | `ux-a-desarrollo`, modo REGISTRAR |
| Paridad de documentos y código del paquete | `design/paridad/DSP-009/paridad-kb-codigo.json` (2026-11-27) | `paridad-diseno-desarrollo` |
