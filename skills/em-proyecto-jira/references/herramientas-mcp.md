# Herramientas del MCP de Atlassian para este skill

Verificadas contra el MCP `atlassian` v2 (endpoint `https://mcp.atlassian.com/v2/mcp`, token de
API con alcances, cabecera `Authorization: Basic …` tomada de `ATLASSIAN_MCP_AUTH`). Algunas
operaciones se usan directamente y otras se descubren con `discover` y se ejecutan con
`executeRead` o `executeWrite`. Si una operación cambia de nombre o de esquema, manda lo que
devuelve `discover`, no esta lista.

## Uso directo

| Para | Herramienta |
|---|---|
| Buscar issues (JQL) | `searchJiraIssuesUsingJql` — siempre `project = KEY …` |
| Leer un issue | `getJiraIssue` |
| Crear un issue o una épica | `createJiraIssue` (tipo Epic para épicas) |
| Editar un issue | `editJiraIssue` |
| Cambiar estado | `transitionJiraIssue` |
| Comentar | `addOrEditJiraIssueComment`, `listJiraIssueComments` |
| Ver espacios accesibles | `getAccessibleAtlassianResources`, `atlassianUserInfo` |

## Vía `discover` + `executeRead` / `executeWrite`

| Para | Operación (nombre al descubrirla) |
|---|---|
| Listar espacios | `listJiraProjects` |
| Tipos de issue de un espacio | `listJiraProjectIssueTypesMetadata` |
| Listar tableros | `listJiraBoards`, `getJiraBoardConfig`, `getJiraBoardIssueData` |
| Crear un tablero Scrum | `createJiraBoard` |
| Listar sprints / datos del sprint | `listJiraBoardSprints`, `getJiraBoardSprintData` |
| Crear, poblar, iniciar, actualizar o cerrar un sprint | `manageJiraSprint` (`action`: `create`, `addIssues`, `start`, `update`, `close`) |
| Versiones (hitos) | `getJiraProjectVersions`, `manageJiraProjectVersion` (`action`: `create`, `update`, `release`, `archive`) |

## Sin verificar todavía

Tableros y sprints (`createJiraBoard`, `listJiraBoardSprints`, `getJiraBoardSprintData`, `manageJiraSprint`) aparecen en `discover` pero **no se han ensayado**: el único espacio probado, KAN, parece Kanban. Trátalos como **sin verificar** hasta el primer espacio Scrum real; en ese primer uso, ensaya con una acción pequeña y reporta el resultado antes de seguir.

## Lo que NO hace el MCP hoy

- **Crear un espacio de Jira.** La operación `createProject` que aparece en `discover` es
  «Create an Atlassian Project» (un proyecto de Atlassian), no un espacio de Jira. Hasta que
  exista una operación verificada para crear espacios de Jira, este paso lo hace Enzo en la web
  (eligiendo la plantilla Scrum) y entrega la clave.
- **Épicas como herramienta propia.** No hay operación dedicada: se crean como issues de tipo
  Epic y se filtran con JQL (`parent = KEY-1`).
- **JQL sin acotar.** Responde 400 en este sitio.

## Respaldo con la CLI de Orca

Si el MCP no está disponible en la sesión, la CLI de Orca cubre lo básico de issues:
`orca jira search`, `orca jira create`, `orca jira status set`. No cubre tableros, sprints ni
versiones.

## Seguridad

El token vive solo en `ATLASSIAN_MCP_AUTH`. El skill no lo lee, no lo imprime y no lo incluye en
ningún comando ni mensaje. Si Enzo lo pega en el chat por error, avísale que conviene
regenerarlo.
