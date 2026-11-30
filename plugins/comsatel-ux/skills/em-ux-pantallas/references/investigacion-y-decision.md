# Investigación y decisión de la pantalla

## Índice

1. Qué exige la compuerta G3
2. Cuándo hay investigación nueva
3. Cuándo se reutiliza una decisión
4. Dónde viven

## 1. Qué exige la compuerta G3

`audit_ux.py --compuerta G3` revisa `research` de cada SCR:

| Campo | Válido | Falla con `SCR_SIN_INV_DEC` |
|---|---|---|
| `investigation` | `INV-NNN` que existe y cita la pantalla; o `no-aplica` con `motivo` de una frase | Vacío, ID inexistente, INV que no cita la pantalla, o `no-aplica` sin motivo |
| `decision` | `DEC-NNN` que existe y cita la pantalla; o una DEC vigente con `decision_reused: true` y `motivo` | Vacío, `no-aplica` (no se admite), o reutilizada sin motivo |

Regla de Enzo (2026-11-26): no toda pantalla lleva investigación o decisión nueva.

## 2. Cuándo hay investigación nueva

Cuando la pantalla resuelve una elección UX que ni la historia ni una decisión vigente cierran
(cómo mostrar la herencia, cómo confirmar una acción destructiva). La investigación (INV) incluye
benchmarking con al menos dos referencias reconocidas, los componentes disponibles o faltantes del
DS, la micro UI y la ubicación en el shell, y termina en una DEC con fecha y fuentes.

Si lo que se ve ya lo resuelven la historia o una decisión: `investigation: no-aplica` y el motivo
dice cuál («Lo propio del Cliente ya lo decidieron el PO y el analista en HU-01-14 Q2, Q5»).

## 3. Cuándo se reutiliza una decisión

Cuando la pantalla repite otra (el editor del Cliente sobre el del Distribuidor):
`decision: DEC-005`, `decision_reused: true` y el motivo dice qué se reutiliza. La DEC no tiene que
citar la nueva pantalla.

## 4. Dónde viven

INV en `design/` (investigaciones) y DEC en `design/decisiones/` o `decisions/`. Una pregunta UX
estándar que el agente cierra con benchmarking lleva la marca «IA (delegado por Enzo)» en la DEC;
nunca negocio, permisos, datos ni alcance.
