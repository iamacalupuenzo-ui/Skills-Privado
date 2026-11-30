# Capturas y validación

## Índice

1. Capturas
2. Estados de la IB
3. La validación de Enzo
4. Cuando algo cambia después

## 1. Capturas

- Una por pizarra, al tamaño de la pizarra, tomadas del lienzo con el navegador.
- Nombre `NN-scr-NNN-<estado>.png` en `design/explorations/IB-NNN/`, en el orden del recorrido.
- Se listan en `captures` (frontmatter) y en la tabla de la sección Capturas con la fecha.
- Toda exploración las tiene, en cualquier herramienta: sin ellas la compuerta G4 falla con
  `EXPLORACION_SIN_CAPTURA` (B7).

## 2. Estados de la IB

| Estado | Cuándo |
|---|---|
| `draft` | Brief escrito; lienzo en curso |
| `in_review` | Lienzo y capturas listos; esperando a Enzo |
| `in_construction` | El front de estas pantallas se está construyendo |
| `accepted` | Enzo validó estructura y flujo: `approved_by`, `approved_on` y capturas |

El agente propone el estado; `accepted` solo con la validación de Enzo (B8).

## 3. La validación de Enzo

Se le muestra el lienzo o las capturas con la pregunta concreta: «¿la estructura y el flujo
están bien?». Se registra en la sección Validación humana: quién, cuándo, qué dio por bueno y qué
ajustes visuales quedan para después (y sobre qué: lo construido, si existe).

## 4. Cuando algo cambia después

La IB es el registro de lo que se exploró; no se rehace. Si lo construido o una decisión la supera:

- se agrega una nota al inicio «Superada en <qué> por DEC-NNN, AAAA-MM-DD» y se enlaza el DEC;
- si cambia la estructura de una pantalla (un paso nuevo, una pantalla nueva), se agrega una
  pizarra y su captura, con fecha, y la IB vuelve a `in_review`.

Es el segundo eslabón del orden de propagación (SCR → nota en la IB → FLW → UXR → UXS).
