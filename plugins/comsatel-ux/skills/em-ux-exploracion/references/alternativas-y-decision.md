# Alternativas y decisión

## Índice

1. Cuándo hay alternativas
2. Cómo se presentan
3. La decisión (DEC)
4. Figma

## 1. Cuándo hay alternativas

Solo cuando la SCR deja una elección UX abierta que la historia ni una decisión vigente cierran
(dónde vive la ficha de la unidad: panel flotante o lateral). Si la SCR ya la cerró, o el front
construido la resolvió, no se abren alternativas (B3).

## 2. Cómo se presentan

- Dos o tres alternativas, con la letra de la opción (A, B) en la pizarra.
- Para cada una: qué resuelve, contra qué criterios se evalúa (los del UXR, que el mapa no sea la
  única forma de llegar a un dato, densidad, costo con los componentes del DS y sus brechas).
- Una recomendación del agente con su razón, apoyada en benchmarking con al menos dos referencias
  reconocidas cuando es una pregunta UX estándar.

## 3. La decisión (DEC)

- La elección es de Enzo (B8). Se registra en un DEC en `decisions/ux-ui/decisiones/` con fecha,
  quién decidió, qué alternativa y por qué, y las pantallas que afecta.
- Una pregunta UX estándar que Enzo delegó (textos, vacíos, mensajes, patrones) la puede cerrar el
  agente con benchmarking; el DEC lo dice: «IA (delegado por Enzo)». Negocio, permisos, datos y
  alcance nunca se delegan.
- La SCR afectada cita el DEC en `research.decision` y en la fila que cambia.
- Los skills antiguos llaman «DD» (Design Decision) a esta decisión; en la KB de Comsatel es el
  DEC. `design/database/DD-*` es diseño de base de datos, no esto.

## 4. Figma

Hoy no se usa en el flujo del equipo (Stitch tampoco: su skill se retiró el 2026-11-28). Si Figma
vuelve y difiere de la SCR, la elección se cierra con un DEC humano y la valida
`figma-design-validator`; este skill no escribe referencias de Figma.
