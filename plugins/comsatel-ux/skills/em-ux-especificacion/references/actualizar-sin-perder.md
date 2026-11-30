# Actualizar sin perder

## Índice

1. Por qué no se sobrescribe
2. Cómo se fusiona
3. Cuándo se actualiza
4. Historial

## 1. Por qué no se sobrescribe

Una UXS viva tiene contenido que ningún script puede regenerar: los hallazgos observados en local,
lo que el PO difirió, los commits de lo construido y las pasadas del registro. En DSP-009, regenerar
la UXS-007 desde cero habría borrado seis hallazgos curados y la pasada de validación en local.
Por eso `build_uxs.py --actualizar` exige `--salida` y nunca escribe en `design/specs/` (B5).

## 2. Cómo se fusiona

1. Regenerar en una carpeta temporal:
   `python scripts/build_uxs.py <kb> --paquete DSP-NNN --actualizar --salida <tmp>`.
2. Comparar sección por sección con la UXS de la KB:

| Sección | Qué se toma de la regenerada | Qué se conserva de la vigente |
|---|---|---|
| 1. Alcance | Conteos y corte | Estado de construcción con ramas y commits |
| 2. Artefactos | Filas nuevas o con estado cambiado | Notas de preparación escritas a mano |
| 3. Auditoría | Hallazgos nuevos de la evidencia | Hallazgos de juicio y su estado; se renumera solo lo nuevo |
| 4. Matriz | Estados, exploración, preguntas | Columna «Construido» con lo verificado |
| 5. Preguntas | Abiertas nuevas; cerradas que salen | Responsables y prioridades corregidas a mano |
| 6. Consumidores | Veredicto si la evidencia cambió | Razones con contexto del paquete |
| 7. Registro | — | Todo; se agrega una pasada nueva |
| 8. Validación | — | Todo; si el cambio es material, vuelve a «Pendiente» |

3. Escribir la fusión en la UXS vigente, correr `validar_uxs.py` y la auditoría.

## 3. Cuándo se actualiza

- El hook de `ux-a-desarrollo` avisó cambios en UXR, FLW, SCR o DEC del paquete.
- Una pregunta se cerró o se abrió.
- Lo construido cambió algo y ya subió por SCR, nota en la IB, FLW y UXR: la UXS es el último
  eslabón del orden de propagación (Enzo, 2026-11-28).
- Se hizo o se validó la exploración, o se creó el ARP.

## 4. Historial

Cada actualización agrega una pasada al registro de orquestación (sección 7) con qué cambió y de
dónde vino. `generated.at` se actualiza; `status` sigue en `draft`.
