# Anatomía de la especificación de pantalla (SCR)

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Cuerpo, en orden
4. Qué no va en una SCR

## 1. Dónde vive y cómo se llama

`design/screens/SCR-NNN-<slug>.md` para una pantalla, o `SCR-NNN-MMM-<slug>.md` cuando el archivo
agrupa las pantallas de un mismo flujo (editor, confirmación, acceso denegado). Los IDs son los
que el flujo reservó en `screens`; no se toman otros.

## 2. Frontmatter

```yaml
okf_version: "0.2"
id: "SCR-092-094"              # o SCR-NNN si es una sola
type: Screen
title: "SCR-092 a SCR-094 — <qué resuelven>"
description: "<una frase por pantalla>"
tags: [ux-ui, screen, dsp-NNN, <tema>, <plataforma>]
status: draft
generated: {by: "ui-spec-writer/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: FLW-NNN, resource: /design/user-flows/FLW-NNN-<slug>.md}
research:
  investigation: INV-NNN        # o no-aplica, con motivo
  decision: DEC-NNN
  decision_reused: false        # true si reutiliza una DEC vigente de otra pantalla
  motivo: "<obligatorio con no-aplica o decision_reused>"
screens:
  - id: SCR-092
    flow: FLW-NNN
    requirements: [HU-NN-NN, AC-1, UXR-NNN]
    required_states: [default, loading, empty-no-aplica, error, disabled, <del flujo>]
    responsive: [desktop, mobile]
    a11y_requirements: [WCAG-2.2-AA, keyboard-nav, focus-visible]
    components: [PageHeader, FormField, Button]
    tokens: [--color-text-base-default, --layout-gap-lg]
```

- Una sola pantalla puede escribir los campos de `screens[0]` directamente en la raíz.
- `validation` (accesibilidad sobre lo implementado, iteración) lo agregan `accessibility-reviewer`
  y `ux-a-desarrollo`; este skill no lo inventa.
- Nunca `project_ref`, `artifact_ref` ni nodos de Figma en la especificación (B7). La única excepción es `validation.figma`, que escribe `figma-design-validator` cuando Enzo aprueba un prototipo en Figma.

## 3. Cuerpo, en orden

| Sección | Qué lleva |
|---|---|
| `**Antes de leer:**` y `## En 30 segundos` | Pregunta guía y la diferencia clave de estas pantallas |
| `> Leyenda` | Marcas usadas y que los textos son provisionales hasta UX writing |
| `## SCR-NNN — <nombre>` (una por pantalla) | Actor y entrada; jerarquía; tabla de lo que cambia frente a la base si reutiliza; tabla de estados (`Estado · Qué se ve · Fuente`); responsive; requisitos no visibles (auditoría, permisos) |
| `## Decisiones abiertas` | IDs de las preguntas (viven en el UXR) y si bloquean |
| `## Inventario del Design System y brechas` | Tabla `Pieza · Componente del DS · Estado` (`componentes-y-tokens.md`) |
| Enlace a la exploración | `Exploración en baja fidelidad: IB-NNN` cuando existe |
| `# Historial` | Tabla `Fecha · Cambio`, la más reciente arriba |

## 4. Qué no va en una SCR

- Hex, píxeles o valores sueltos: el token, o la brecha si no existe (B5).
- Componentes que no están en el DS publicado presentados como si existieran (B6).
- Referencias de Stitch o Figma (B7).
- Decisiones de negocio: van como pregunta en su UXR, con `[PENDIENTE: ID]` en la SCR.
