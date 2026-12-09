# Flujo «inicia el proyecto X»

Se lee en el modo `INICIAR`. Los pasos van en orden; no se salta ninguno.

## 1. Entender

Reúne: nombre, objetivo, fecha objetivo, hitos y entregables. Si el proyecto viene de un repo
personal, lee su `README` y el `estado.md` de la bitácora
(`bitacora-personal/proyectos/<nombre>/estado.md`). Pregunta solo lo que falte; no inventes fechas
ni entregables.

## 2. Proponer y pedir aprobación

Muestra la tabla de `plantilla-propuesta.md`: espacio Scrum con clave de 2 a 4 letras que no choque
con las existentes, hitos como versiones con fecha, épicas ligadas a su hito (fixVersion), tareas
con prioridad (la etiqueta `agente` solo si un agente puede construirlas sin decisiones de Enzo) y
un Sprint 1 de 2 semanas. **No crees nada hasta la aprobación** (B2). Si Enzo ajusta, vuelve a
mostrar la tabla.

## 3. Crear en este orden

| # | Pieza | Cómo |
|---|---|---|
| 1 | Espacio | `node scripts/jira_admin.mjs crear-scrum <CLAVE> "<nombre>"` (API REST). Luego `activar <CLAVE> jsw.agility.releases` para tener hitos (versiones). Un espacio Kanban existente **no admite sprints** (verificado: «El tablero no admite sprints»); reutiliza con `renombrar` solo uno Scrum. No uses `createProject` del MCP: crea un proyecto de Atlassian, no un espacio de Jira. Si falta `ATLASSIAN_REST_AUTH`, pide a Enzo crear el espacio Scrum en la web |
| 2 | Tablero | `createJiraBoard`, solo si el espacio no trae uno (sin verificar: ver `herramientas-mcp.md`) |
| 3 | Versiones (hitos) | `manageJiraProjectVersion`, acción `create` |
| 4 | Épicas | `createJiraIssue`, tipo Epic, con su versión |
| 5 | Tareas | `createJiraIssue` bajo cada épica |
| 6 | Sprint | `manageJiraSprint`, acción `create`; luego mover las tareas del primero. No iniciarlo sin el sí de Enzo (B2) |

Antes de cada pieza, busca si ya existe (B4). Los tableros y sprints no se han ensayado en un
espacio Scrum: en el primer uso, prueba con una acción pequeña y reporta el resultado antes de seguir.

## 4. Verificar

Relee con JQL acotada (`project = KEY AND …`) y compara con la tabla aprobada: cantidad de épicas,
tareas, versiones y contenido del sprint. Entrega el enlace del tablero. Si algo falta, repórtalo.

## 5. Registrar en la bitácora

Agrega el campo `jira: <URL del espacio>` en el `estado.md` del proyecto, sin otros cambios. Si el
proyecto no está en la bitácora, avisa a Enzo; no lo registres por tu cuenta.
