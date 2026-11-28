---
okf_version: "0.2"
id: ARP-055
type: Accessibility Report
title: "ARP-055 — Informe de accesibilidad de SCR-092 a SCR-094 (Identidad visual del Cliente en Web Cliente)"
description: "Evaluación WCAG 2.2 AA del front construido, levantado en local con datos simulados: el contraste de los colores elegidos cumple; falla el contraste del botón destructivo del Design System y el nombre del menú de la cuenta del Shell."
tags: [ux-ui, accessibility, dsp-009, identidad-visual, cliente, web-cliente]
status: draft
generated: {by: "accessibility-reviewer/2.0", at: "2026-11-26T19:45:00-05:00"}
sources:
  - {id: SCR-092-094, resource: /design/screens/SCR-092-094-identidad-visual-cliente.md}
  - {id: FLW-052, resource: /design/user-flows/FLW-052-identidad-visual-cliente.md}
  - {id: UXR-140, resource: /design/ux-requirements/UXR-140-personalizar-identidad-visual-cliente.md}
a11y_review:
  screen: [SCR-092, SCR-093, SCR-094]
  target: implemented
  result: fail
  blocking: [H1, H2]
  version: "web-flotas c1b7b9a + microui-monitoring 7d8cfc8 (integration, local con datos simulados), DS 1.17.0"
  requirements_checked: [WCAG-2.2-AA, keyboard-nav, focus-visible, focus-trap, focus-return, accessible-names, status-announcement, no-drag-only, contrast, reflow, target-size]
---

# ARP-055 — Informe de accesibilidad de SCR-092 a SCR-094

> Ejemplo resumido del informe real del paquete DSP-009 (Identidad visual del Cliente y base del Producto). Frente al original cambian tres cosas: `screen` va como lista, `generated.by` es 2.0 y H2 queda en `blocking`, porque un hallazgo abierto bloquea aunque su dueño sea el Shell (B9).

**Antes de leer:** ¿qué falla de contraste en esta pantalla, y es culpa de los colores que elige el Cliente?

## En 30 segundos

El control de contraste de los colores elegidos funciona: bloquea el guardado y lo anuncia. Falla el botón rojo «Retirar identidad propia» (3,62:1, pide 4,5:1), que viene del Design System, y el nombre del menú de la cuenta, que viene del Shell.

## Alcance y método

> Revisión de lo implementado en local, no certificación. Nada se marca `verified` ni `approved`.

- **Entorno:** Shell `web-flotas` en `http://localhost:4400/identidad-visual` con `microui-monitoring` en 4202 y el usuario simulado `cliente-home@acme.test`. GET, PUT, DELETE, 403 y 503 de `/api/customer/branding` simulados en el navegador con el contrato del simulador.
- **Medición:** Chrome con Playwright a 1440 × 900 y 320 × 700; axe-core 4.14.1; Tab, flechas, Enter y Escape con `document.activeElement`.
- **Estados medidos con axe:** heredada, Colores, contraste insuficiente, personalizada guardada, SCR-093, SCR-094 (403), error (503) y 320 px.
- **Capturas:** [contraste insuficiente](../evidence/identidad-cliente-2026-11-26/01-contraste-insuficiente-1440.png) y [confirmación del retiro](../evidence/identidad-cliente-2026-11-26/02-scr-093-confirmar-retiro-1440.png).
- **No evaluado:** lector de pantalla real, zoom al 200 % y 400 %, táctil real y la carga real del logotipo.

## Hallazgos

| ID | Hallazgo | Estado |
|---|---|---|
| H1 | «Retirar identidad propia» es `cs-button` destructivo: texto blanco sobre `--color-background-danger-default`. 3,62:1 frente a 4,5:1 (WCAG 1.4.3). Brecha ya registrada en GAPS.md; repite ARP-045-H2, ARP-047-H2 y ARP-051-H1. | **Abierto, del Design System** |
| H2 | El disparador del menú de la cuenta muestra «CA» y se llama «Menú de la cuenta»: el texto visible no está en el nombre (WCAG 2.5.3). `web-flotas`, `shell-layout.component.ts`. | **Abierto, del Shell** |
| O1 | El diálogo de SCR-093 no tiene `aria-describedby`. Brecha conocida de `cs-modal`. | Observación |

## Criterios evaluados

| Criterio WCAG 2.2 | Resultado | Evidencia |
|---|---|---|
| 1.4.3 Contraste (AA) | **fail** | H1 |
| 1.4.3 / 1.4.11 Colores elegidos | pass | Con #FFE066 el campo lleva `aria-invalid` y el guardado se deshabilita; con #7A2E0E se anuncia 9,43:1. |
| 1.4.10 Reflujo (AA) | pass | Sin desborde a 320 px. |
| 2.1.1 Teclado (A) | pass | Pestañas con flechas; diálogo con Enter y Escape. |
| 2.4.3 Orden del foco (A) | pass | SCR-093 abre en «Cancelar» y al cerrar vuelve al disparador. |
| 2.5.3 Etiqueta en el nombre (A) | **fail** | H2 |
| 2.5.7 Arrastre (AA) | inconclusive | Carga del logotipo no probada con datos reales. |
| 4.1.3 Mensajes de estado (AA) | pass | El retiro y el guardado se anuncian. |

## Móvil (320 px)

| Prueba | Resultado |
|---|---|
| Página sin desborde horizontal | pass |
| axe a 320 px | sin hallazgos nuevos |
| Táctil real | no evaluado |

## Siguiente paso

H1 lo corrige el Design System y H2 el Shell; la pantalla no necesita cambios propios. Después se reevalúa en este mismo ARP. Falta la prueba con Enzo en el navegador, el lector de pantalla y el zoom antes del Validado.
