# Reutilizar y actualizar

## Índice

1. Reutilizar una pantalla base
2. Cuando lo construido difiere (primer eslabón)
3. Cuando cambia el flujo, el UXR o una decisión
4. Historial

## 1. Reutilizar una pantalla base

Si otra SCR resuelve lo mismo en otro nivel o producto, la nueva la cita como base
(`[Reutiliza SCR-011, D3 a D6]`) y escribe solo una tabla «Lo que cambia frente a SCR-NNN»
(`Elemento · Esta pantalla · Fuente`). No copia su jerarquía ni sus estados iguales.

## 2. Cuando lo construido difiere (primer eslabón)

Orden aprobado por Enzo (2026-11-28): el cambio sube desde lo más cercano al código y se detiene
en el primer nivel que ya no cambia.

| Lo que cambió | Qué hace este skill | Después |
|---|---|---|
| Un texto o un componente | Actualiza la SCR (estado, texto, inventario) con `[Construido]` | Nada más |
| Un paso, una rama o una pantalla nueva | Actualiza la SCR | `user-flow-designer` actualiza el FLW |
| Una capacidad o una regla | Actualiza la SCR | FLW y `ux-requirements-analyzer` el UXR; si es negocio, pregunta al PO |

En todos los casos:
- Si la pantalla tiene exploración (IB), se le agrega una nota «superada por DEC-NNN, AAAA-MM-DD»;
  la IB no se rehace.
- La UXS se actualiza al final (`ux-context-builder`).
- La historia (HU) no se edita.

## 3. Cuando cambia el flujo, el UXR o una decisión

Se actualiza la SCR en su lugar: los IDs de pantalla y de los estados no cambian; lo que ya no
aplica se fecha («retirado el AAAA-MM-DD por DEC-NNN»). Si cambia `screens` del flujo, se crea o
se retira la pantalla en coordinación con `user-flow-designer`. Si el paquete está en desarrollo,
el hook de `ux-a-desarrollo` avisará el cambio al iniciar la sesión siguiente.

## 4. Historial

Cada cambio agrega una fila en `# Historial` (fecha, qué cambió, de dónde vino: DEC, construido,
respuesta del PO). `generated.at` se actualiza; `status` sigue en `draft` hasta la validación de
Enzo.
