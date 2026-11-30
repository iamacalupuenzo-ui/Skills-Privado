# Anatomía de la UXS

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Las ocho secciones
4. Qué genera el script y qué completa una persona

## 1. Dónde vive y cómo se llama

`design/specs/UXS-NNN-dsp-NNN-<tema>.md`, una por paquete, con su fila en `index.md` y su entrada en
`changelog.md`. El número es el siguiente libre; al regenerar se conserva.

## 2. Frontmatter

```yaml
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
  - {id: DEC-NNN, resource: /decisions/ux-ui/decisiones/DEC-NNN-<slug>.md}
  - {id: IB-NNN, resource: /design/explorations/IB-NNN-<slug>.md}
```

## 3. Las ocho secciones

| Sección | Qué lleva | Lo lee |
|---|---|---|
| `## 1. Alcance y escenario` | Paquete, historias, Design System y versión, corte, estado de construcción | Todos |
| `## 2. Artefactos del conjunto` | Tabla `Tipo · ID · Archivo · Estado · Preparación`: UXR, FLW, SCR, IB, DEC, ARP | El cargador de Notion |
| `## 3. Resultado de la auditoría` | Herramientas corridas y hallazgos `Q-UXS-n` con severidad, dueño y estado | Quien cierra el paquete |
| `## 4. Matriz de trazabilidad por pantalla` | `SCR · US · UXR · FLW · Estados · Exploración · Construido · ARP · Preguntas` | QA y Desarrollo |
| `## 5. Preguntas abiertas y decisiones humanas` | `ID · Pregunta · Responsable · Prioridad · Bloquea` | Cada responsable |
| `## 6. Preparación por consumidor` | `Consumidor · Veredicto · Razón · Skill siguiente` | El cargador de Notion |
| `## 7. Registro de orquestación` | Pasadas: skill, artefactos, verificación y MR | Quien retoma |
| `## 8. Validación humana` | Estado, responsable, fecha y qué decide | Enzo |

La UXS indexa: no copia el contenido de los artefactos, enlaza a ellos.

## 4. Qué genera el script y qué completa una persona

| Lo genera `build_uxs.py` | Lo completa el agente o una persona |
|---|---|
| Tablas de las secciones 2, 4, 5 y 6 desde el frontmatter | Estado de construcción con ramas y commits (sección 1) |
| Hallazgos que la evidencia sostiene | Hallazgos de juicio: lo observado en local, lo diferido por el PO |
| Veredictos con su razón | Registro de orquestación con MR y verificaciones reales |
| Validación humana pendiente | Quién validó y cuándo, solo cuando ocurre |

Lo segundo es lo que `--actualizar` no debe perder (`actualizar-sin-perder.md`).
