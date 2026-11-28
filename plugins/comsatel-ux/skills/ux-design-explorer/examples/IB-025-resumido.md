---
okf_version: "0.2"
id: IB-025
type: Intent Brief
title: "IB-025 — Exploración en baja fidelidad de FLW-052 y FLW-053 (identidad visual del Cliente y del Producto) en Claude Design"
description: "Exploración en baja fidelidad de SCR-092 a 096 para validar estructura y flujo con la lista de componentes del Design System; registra las brechas que aparecieron."
tags: [exploracion, baja-fidelidad, claude-design, flw-052, flw-053, dsp-009]
status: accepted
approved_by: "Enzo Macalupu (UX/UI)"
approved_on: "2026-11-26"
flow: FLW-052
flows: [FLW-052, FLW-053]
screens: [SCR-092, SCR-093, SCR-094, SCR-095, SCR-096]
tool: Claude Design
generated: {by: "ux-design-explorer/2.0", at: "2026-11-26T22:30:00-05:00"}
sources:
  - {id: FLW-052, resource: /design/user-flows/FLW-052-identidad-visual-cliente.md}
  - {id: SCR-092-094, resource: /design/screens/SCR-092-094-identidad-visual-cliente.md}
  - {id: SCR-095-096, resource: /design/screens/SCR-095-096-identidad-visual-base-producto.md}
  - {id: IB-002, resource: /design/explorations/IB-002-alta-fidelidad-flw-004-identidad-visual.md}
captures:
  - design/explorations/IB-025/01-scr-092-marca-heredada.png
  - design/explorations/IB-025/03-scr-093-retiro.png
  - design/explorations/IB-025/04-scr-094-acceso-no-disponible.png
---

# IB-025 — Exploración en baja fidelidad de la identidad visual del Cliente y del Producto

**Antes de leer:** ¿qué brecha del Design System salió en la exploración que no estaba en la lista de componentes?

## En 30 segundos

Las 5 pantallas se armaron en baja fidelidad con la lista de componentes y los dos flujos se
recorren sin huecos. Salieron dos brechas que ya estaban en GAPS.md pero faltaban en la lista. No
hay brechas nuevas. Es **exploración**, no diseño gobernado.

## 1. Enlaces

| Qué | Dónde | Notas |
|---|---|---|
| Lienzo en Claude Design | Artefacto de Claude | Privado a la cuenta de Enzo hasta que lo comparta |
| Sistema de diseño usado | Comsatel DS publicado | Tokens de `ds-v1.9.1`; componentes contrastados con `ui-components` 1.17.0 |
| Exploración que se reutiliza | [IB-002](IB-002-alta-fidelidad-flw-004-identidad-visual.md) | Editor del Distribuidor |

## 2. Intención

Validar que la estructura y el flujo de SCR-092 a 096 se pueden cumplir con el Design System,
aunque Desarrollo ya construyó: la exploración no se salta. No se evalúa el estilo.

## 3. Cómo se hizo

- Seis pizarras de 1280 × 820, una por pantalla y estado que cambia la estructura.
- Cada bloque nombra en gris su componente; las brechas van con borde punteado y su código.
- Textos de lo construido por Desarrollo, provisionales hasta UX writing.

## 4. Lo que validó

| Punto | Resultado | Pantalla |
|---|---|---|
| FLW-052: heredada → personalizar → guardar o retirar | Se recorre completo | SCR-092, 093 |
| Retirar solo con algo propio (AC-10) | Cabe: aparece bajo el pie solo en «parcial» y «personalizada» | SCR-092 |
| Etiqueta de origen | Va debajo del campo con `cs-tag`; no es brecha | SCR-092 |

## 6. Brechas

| Brecha | Estado en GAPS.md | Qué cambia |
|---|---|---|
| V-06: `cs-tab` sin estado de error | Ya registrada | Se suma a la tabla de SCR-092 y 095 |
| `cs-tabs` no ajusta la lista en móvil | Ya registrada | Se suma a SCR-092 y 095 |

Ninguna brecha nueva: no hace falta `gap:report`.

## 7. Capturas

| Pizarra | Captura |
|---|---|
| SCR-092 · Marca, identidad heredada | [01-scr-092-marca-heredada.png](IB-025/01-scr-092-marca-heredada.png) |
| SCR-093 · Confirmar el retiro | [03-scr-093-retiro.png](IB-025/03-scr-093-retiro.png) |
| SCR-094 · Acceso no disponible | [04-scr-094-acceso-no-disponible.png](IB-025/04-scr-094-acceso-no-disponible.png) |

Tomadas de las pizarras del lienzo el 2026-11-26.

## 8. Validación humana

- **Validada por Enzo Macalupu (UX/UI), 2026-11-26.** La estructura y el flujo se dan por buenos.
- **Ajustes visuales después**, sobre lo construido (por ejemplo, dónde va el nombre visible).

## Comprobación

¿Por qué la etiqueta de origen no se registró como brecha aunque `cs-form-field` no la admite en el label?
