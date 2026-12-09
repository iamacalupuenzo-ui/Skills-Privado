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

`listJiraBoardSprints` verificado en PE (tablero 3): lista «PE Sprint 1». Siguen sin ensayar `createJiraBoard` y las acciones de `manageJiraSprint` (create, addIssues, start): en su primer uso, ensaya una acción pequeña y reporta antes de seguir.

## Lo que NO hace el MCP hoy

- **Administrar espacios** (crear, renombrar, activar sprints, borrar). `createProject` de
  `discover` es «Create an Atlassian Project», no un espacio de Jira. Usa la API REST (abajo).
- **Épicas como herramienta propia.** No hay operación dedicada: se crean como issues de tipo
  Epic y se filtran con JQL (`parent = KEY-1`).
- **JQL sin acotar.** Responde 400 en este sitio.

## API REST para administrar espacios (`scripts/jira_admin.mjs`)

El MCP no crea ni renombra espacios, no activa funciones y no borra. Para eso, el script usa la API REST
con `ATLASSIAN_REST_AUTH` = base64(correo:token clásico). El token con scopes del MCP da 401 en la API REST.

| Para | Orden |
|---|---|
| Listar espacios (clave, nombre, estilo) | `espacios` |
| Ver y activar funciones (p. ej. hitos) | `funciones <CLAVE>`, `activar <CLAVE> jsw.agility.releases` |
| Renombrar o cambiar la clave | `renombrar <CLAVE> --nombre "…" [--clave NUEVA]` |
| Crear espacio Scrum (administrado por el equipo) | `crear-scrum <CLAVE> "<nombre>"` |
| Borrar issue o versión (B5: solo tras confirmación de Enzo) | `borrar-issue <KEY> --confirmo`, `borrar-version <id> --confirmo` |

Verificado el 2026-12-09: `crear-scrum` creó PE con su tablero y «PE Sprint 1»; `activar … jsw.agility.releases` funcionó. Un espacio Scrum administrado por el equipo trae los sprints sin función que activar; uno Kanban no los admite. `renombrar` y `borrar-*` siguen sin verificar.

## Respaldo con la CLI de Orca

Si el MCP no está disponible en la sesión, la CLI de Orca cubre lo básico de issues:
`orca jira search`, `orca jira create`, `orca jira status set`. No cubre tableros, sprints ni
versiones.

## Seguridad

Los tokens viven solo en `ATLASSIAN_MCP_AUTH` y `ATLASSIAN_REST_AUTH`. El skill no lo lee, no lo imprime y no lo incluye en
ningún comando ni mensaje. Si Enzo lo pega en el chat por error, avísale que conviene
regenerarlo.
