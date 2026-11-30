# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización al cerrar | Quien explora no se valida a sí mismo |
| B2 | SCR válidas y su flujo; se leen las SCR, no la UXS | La UXS agrupa la exploración; leerla antes invierte el orden (Enzo, 2026-11-26) |
| B3 | Con front construido manda el front | Enzo, IB-025: los ajustes visuales van sobre lo construido |
| B4 | Baja fidelidad con componentes nombrados | Se valida que el DS alcanza, no un estilo |
| B5 | Nada inventado; lo abierto se rotula | La exploración no puede fijar reglas que nadie decidió |
| B6 | Brechas a la SCR y a GAPS.md | Si no se registra en los dos lados, Desarrollo no la ve |
| B7 | Capturas en la KB y en `captures` | La compuerta G4 las exige; el lienzo es privado |
| B8 | Elección y validación de Enzo | El agente transcribe; no aprueba |
| B9 | Exploración ≠ diseño gobernado | Desarrollo construye desde la SCR y la UXS, no desde la pizarra |
| B10 | IDs sin choques; actualizar, no reemplazar | IB-016 a 024 viven en Notion y chocaron en DSP-009 |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «Desarrollo ya lo construyó, me salto la exploración» | No se salta; valida estructura y flujo sobre lo construido (Enzo, 2026-11-26). |
| «Uso la UXS como contexto del lienzo» | La exploración lee las SCR; la UXS va después (B2). |
| «Lo hago en alta fidelidad para que se vea mejor» | Es baja fidelidad; el estilo lo da el front y el DS (B4). |
| «Un HTML que imite los `cs-*` sirve de prototipo» | No: o el lienzo de baja fidelidad o un prototipo Angular con el DS. |
| «Las capturas están en el lienzo» | El lienzo es privado; van a la KB y a `captures` (B7). |
| «Enzo dijo que le gustaba, la marco accepted» | Registra quién, cuándo y qué validó; sin eso sigue `in_review` (B8). |
| «Rehago la IB con lo construido» | Se anota como superada por un DEC; no se rehace. |

## 3. Señales de alerta

- Una IB sin `captures` o con rutas que no existen.
- `status: accepted` sin `approved_by` o sin `approved_on`.
- Un valor hexadecimal en el cuerpo: el color sale de los tokens.
- Un `DD-` como decisión de diseño: en la KB es DEC.
- Una regla o un campo que aparece en la pizarra y no en la SCR.
