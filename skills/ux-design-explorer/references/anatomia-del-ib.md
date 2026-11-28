# Anatomía del Intent Brief (IB)

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Cuerpo, en orden
4. IB antiguas

## 1. Dónde vive y cómo se llama

`design/explorations/IB-NNN-<baja-fidelidad>-flw-NNN-<tema>.md`, con sus capturas en
`design/explorations/IB-NNN/`. El número es el siguiente libre entre todas las ramas remotas de la
KB y la base de Notion (B10).

## 2. Frontmatter

```yaml
okf_version: "0.2"
id: IB-NNN
type: Intent Brief
title: "IB-NNN — Exploración en baja fidelidad de FLW-NNN (<tema>) en Claude Design"
description: "<qué pantallas y para qué>"
tags: [exploracion, baja-fidelidad, claude-design, flw-NNN, dsp-NNN]
status: in_review               # draft → in_review → accepted (con Enzo)
flow: FLW-NNN
flows: [FLW-NNN, FLW-MMM]       # si cubre más de un flujo
screens: [SCR-NNN, SCR-MMM]
tool: Claude Design
generated: {by: "ux-design-explorer/2.0", at: "AAAA-MM-DDTHH:MM:SS-05:00"}
sources:
  - {id: FLW-NNN, resource: /design/user-flows/FLW-NNN-<slug>.md}
  - {id: SCR-NNN-MMM, resource: /design/screens/SCR-NNN-MMM-<slug>.md}
captures:
  - design/explorations/IB-NNN/01-scr-NNN-<estado>.png
approved_by: "Enzo Macalupu (UX/UI)"   # solo cuando Enzo valida
approved_on: "AAAA-MM-DD"
```

`captures` lleva rutas relativas a la raíz de la KB y es lo que revisa la compuerta G4 (B7).

## 3. Cuerpo, en orden

| Sección | Qué lleva |
|---|---|
| `**Antes de leer:**` y `## En 30 segundos` | Pregunta guía; qué validó, brechas nuevas o no, y «es exploración, no diseño gobernado» |
| `## 1. Enlaces` | Lienzo, sistema de diseño usado (versión), exploración que reutiliza |
| `## 2. Intención` | Qué se valida y qué no (estilo fuera) |
| `## 3. Cómo se hizo` | Pizarras, tamaño, convención de nombres y brechas, de dónde salen los textos |
| `## 4. Lo que validó` | Tabla `Punto · Resultado · Pantalla` |
| `## 5. Alternativas` (opcional) | Solo si hubo elección: opciones, criterios, recomendación y DEC |
| `## 6. Brechas` | Tabla `Brecha · Estado en GAPS.md · Qué cambia` |
| `## 7. Capturas` | Tabla `Pizarra · Captura` con enlaces relativos, y cuándo se tomaron |
| `## 8. Validación humana` | Quién validó, cuándo, qué ajustes quedan para después |
| `## Comprobación` | Una pregunta |

## 4. IB antiguas

IB-001 a IB-015 son briefs previos a la exploración (alcance, qué se explora, límites, estados,
cómo se evalúa) y ninguna tiene `captures`. Se conservan; cuando se toquen se completan con las
secciones de resultado, las capturas y el campo `captures`.
