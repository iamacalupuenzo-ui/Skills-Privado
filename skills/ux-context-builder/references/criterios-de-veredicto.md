# Criterios de veredicto de la UXS

La UXS emite un veredicto por consumidor para que se sepa si ya se puede ejecutar la etapa siguiente. El script `build_uxs.py` aplica estas reglas
con la evidencia del KB; quien revisa lo generado las comprueba y completa lo que el script no puede saber. El veredicto aplica a las pantallas del
**paquete**, no a todo el repositorio.

## Contenido
- Regla general
- Exploración en baja fidelidad
- Stitch
- Figma
- Desarrollo
- QA
- Hallazgos (Q-UXS-n)
- Cómo redactar un CONDITIONAL

## Regla general

- **READY:** se cumplen los mínimos del consumidor y nada afecta su alcance.
- **CONDITIONAL:** los mínimos están, pero hay preguntas abiertas o decisiones en borrador que cambian parte del trabajo.
- **NOT READY:** falta un mínimo o hay un bloqueante en su alcance.

## Exploración en baja fidelidad (fase 4, antes de la UXS), skill `ux-design-explorer`

La exploración no consume la UXS: va antes y la UXS la agrupa (Enzo, 2026-11-26). La fila dice si está hecha.
- **NOT READY** si algún SCR está incompleto o no hay ninguna IB de los flujos del paquete.
- **CONDITIONAL** si hay IB pero le faltan las capturas en `captures` (compuerta G4) o la validación de estructura y flujo.
- **READY** si la IB recorrió los flujos, tiene sus capturas y la validación de Enzo (`accepted`).
La fila se llamaba «Claude Design (exploración visual)»; el cargador de Notion acepta las dos.

## Stitch, skill `stitch-ui-generator`

Por defecto **NOT READY, «no se usa»** (el equipo explora en Claude Design). Stitch es solo exploración: nunca da un prototipo aprobado.

## Figma, skill `figma-design-validator`

**READY** solo si todas las pantallas del paquete tienen `validation.figma` aprobado por Enzo en su SCR
(`ux-development-handoff/references/prototipo-aprobado.md`). Si no, **NOT READY**.

## Desarrollo

El prototipo aprobado de cada pantalla viene de una de dos fuentes:
1. **Código**: la pantalla tiene el Validado (prueba de Enzo en el navegador, captura y ARP pass de la misma versión).
2. **Figma**: `validation.figma` aprobado por Enzo en la SCR.

**READY** si todas las pantallas tienen prototipo aprobado y no hay preguntas que bloqueen; es cuando se arma el HOF. **CONDITIONAL**
si las SCR, la INV y la DEC están completas y no hay preguntas bloqueantes, pero falta el Validado: se puede construir directo.
**NOT READY** si falta algo de eso. Una rama fusionada en `integration` no es un prototipo aprobado.

## QA, skill `test-case-generator`

**CONDITIONAL** si hay preguntas abiertas (los textos son provisionales); **READY** si no las hay. Los casos de accesibilidad se derivan del contrato de
accesibilidad de cada componente del Design System; lo propio de cada pantalla (orden de foco, mensajes, nombres accesibles) se verifica al validar lo construido.

## Hallazgos (Q-UXS-n)

El script emite los que la evidencia sostiene y deja la decisión de qué hacer a la persona:

| Hallazgo | Cuándo aparece | Severidad |
|---|---|---|
| Sin exploración en baja fidelidad | Ningún IB menciona los flujos del paquete | Mayor |
| Exploración sin capturas | Una IB del paquete no lista `captures` existentes (G4) | Menor |
| Exploración sin validar | Una IB del paquete no está `accepted` | Menor |
| `HU-NN-NN` que no resuelven | `validar_scr.py` o la auditoría no la resuelven (las historias declaran `id: CL2-US-NNN` y `legacy_id: HU-NN-NN`) | Mayor |
| Accesibilidad apoyada en el Design System | Siempre (no hay ARP por pantalla) | Menor |
| Sin prototipo aprobado | La pantalla no está validada en código ni tiene `validation.figma` aprobado | Mayor |
| Decisiones en borrador | Algún DEC del paquete no está `accepted` | Menor |
| Preguntas abiertas | Siempre que existan; Mayor si alguna bloquea el backend | Menor o Mayor |

## Cómo redactar un CONDITIONAL

No basta con la etiqueta. Cada CONDITIONAL lleva: qué mínimo no se cumple del todo, qué preguntas (con ID) lo causan, quién debe responder y qué
parte del trabajo del consumidor queda pospuesta si se avanza igual.
