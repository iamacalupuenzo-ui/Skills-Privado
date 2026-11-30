# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización al cerrar | Quien consolida no se valida a sí mismo |
| B2 | Pantallas del paquete etiquetadas | Sin SCR no hay qué consolidar |
| B3 | Exploración antes; si falta, hallazgo visible | Enzo, 2026-11-26: la UXS agrupa la exploración, no la reemplaza |
| B4 | Lo construido y el responsable los dice una persona | La UXS afirma estados que otros van a leer |
| B5 | Una UXS por paquete; fusionar, no sobrescribir | Lo curado no se regenera |
| B6 | `draft` y validación pendiente | Aprobar es de una persona con nombre y rol |
| B7 | No adivinar el paquete de un artefacto | Las historias se comparten entre paquetes |
| B8 | Veredicto con razón; CONDITIONAL con pregunta, responsable y lo pospuesto | Una etiqueta sola no dice qué hacer |
| B9 | Ningún hallazgo escondido | Un READY falso llega a QA y Desarrollo |
| B10 | Armar no autoriza subir | La KB es GitLab de Comsatel |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «Ya lo construimos, la UXS sobra» | La vía directa también se cierra con la UXS: es lo que leen QA y quien continúe (B2). |
| «Hago la UXS y la exploración la dejo para después» | La exploración va antes; si falta, la UXS lo muestra como Mayor (B3). |
| «Regenero con --actualizar y listo» | Regenera en `--salida` y fusiona por sección (B5). |
| «Pongo CONDITIONAL y listo» | Sin pregunta, responsable y lo pospuesto no sirve (B8). |
| «La armo a mano, es más rápido» | Usa el script y edita después; a mano se pierden filas que lee el cargador de Notion. |
| «Lo construido lo sé yo» | Pregúntalo o verifícalo en el código: la UXS lo afirma (B4). |

## 3. Señales de alerta

- Una UXS sin la fila de la exploración o con la exploración READY sin capturas.
- Un veredicto READY con preguntas abiertas que cambian textos.
- `status: approved` o una validación con fecha y sin nombre.
- Una segunda UXS para el mismo paquete.
- Una decisión llamada DD: en la KB es DEC.
