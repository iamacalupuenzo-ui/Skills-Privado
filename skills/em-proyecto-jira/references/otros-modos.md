# Otros modos

## Índice

1. Sprint
2. Consultar
3. Mover una tarea

Todas las búsquedas llevan JQL acotada por proyecto (B3) y todo cambio se confirma releyendo.

## Sprint

**Crear.** Propón nombre, fechas y tareas; crea con aprobación (B2) con `manageJiraSprint`
(acción `create`), mueve las tareas con la acción `addIssues` y **no lo inicies** sin el sí de Enzo.

**Cerrar.** Antes de cerrar, muestra qué tareas quedan abiertas y adónde irán (siguiente sprint o
backlog). Con la confirmación de Enzo, cierra (`close`) y mueve lo pendiente. Cerrar un sprint con
tareas abiertas cuenta como acción masiva: se confirma (B5).

Tableros y sprints no se han ensayado en un espacio Scrum: en el primer uso, prueba con una acción
pequeña y reporta el resultado antes de seguir.

## Consultar

Para «qué hay en el sprint de X» o «qué hay pendiente en X»: lectura con JQL acotada, por ejemplo
`project = X AND sprint in openSprints()` o `project = X AND statusCategory != Done`. Resume por
estado en pocas líneas, con las claves de las tareas. No cambies nada.

## Mover una tarea

Transición con `transitionJiraIssue`. Lee antes el estado actual y los estados posibles; mueve solo
la tarea pedida y confirma releyéndola. Si el pedido afecta a varias tareas, muestra la lista y
confirma antes (B5).
