---
name: proyecto-jira
description: >
  Monta y mantiene en Jira Cloud (enzomacalupu.atlassian.net) el entorno de un proyecto
  PERSONAL de Enzo: espacio Scrum, tablero, hitos como versiones, épicas, tareas y sprints.
  Propone la estructura en una tabla corta y pide aprobación antes de crear nada; es
  idempotente (busca antes de crear) y siempre acota las búsquedas por proyecto. Debe usarse
  cuando el usuario diga "inicia el proyecto X", "arma el tablero de X", "crea el sprint",
  "cierra el sprint de X", "qué hay en el sprint de X", "qué hay pendiente en X", "mueve esta
  tarea" o "arma las épicas e hitos de X en Jira". No sirve para proyectos de Comsatel: esos
  se derivan a em-gestion-tareas.
metadata:
  version: "1.0.0"
---

# Proyecto en Jira — entorno de un proyecto personal

Convierte la idea de un proyecto personal en un entorno ordenado dentro de Jira Cloud:
espacio, tablero, hitos, épicas, tareas y sprint. Las tareas personales viven en Jira;
Notion ya no las lleva. Idioma: español neutro latinoamericano con tuteo, sin voseo.

## Límites (léelos primero)

- **Solo proyectos personales.** Nunca crees en este Jira nada de Comsatel. Si el pedido es
  de la empresa (paquetes DSP, clientes, equipos de Comsatel), detente y derívalo a
  `em-gestion-tareas`.
- **El token no se toca.** Vive en la variable `ATLASSIAN_MCP_AUTH`. Nunca lo pidas, lo
  imprimas, lo copies a un archivo ni lo pases por un comando remoto.
- **Nada destructivo sin confirmación explícita**: borrar issues, versiones, sprints o
  espacios, o cambiar el estado de muchos issues a la vez. "Sí" genérico a otra cosa no cuenta.
- **No simules**: si el MCP no responde o una operación falla, dilo con el error real y no
  digas que algo se creó.
- **Pide aprobación antes de crear** (paso 2 del flujo) y antes de iniciar un sprint.

## Antes de empezar

1. Confirma que el MCP `atlassian` está disponible (`atlassianUserInfo` o
   `getAccessibleAtlassianResources`). Si no está, la sesión arrancó antes de que existiera la
   variable `ATLASSIAN_MCP_AUTH`: pide a Enzo reabrir la sesión. Como respaldo parcial, la CLI
   de Orca cubre issues (`orca jira search`, `orca jira create`, `orca jira status set`).
2. Sitio: `enzomacalupu.atlassian.net` (úsalo como cloudId o resuélvelo con
   `getAccessibleAtlassianResources`). Lista los espacios existentes antes de proponer una
   clave; hoy existen `KAN` «Hub Enzo» y un espacio de ejemplo `SAM1`.
3. **JQL siempre acotada por proyecto** (`project = KEY AND …`). Sin acotar, este sitio
   responde 400.

## Flujo «inicia el proyecto X»

### 1. Entender

Reúne: nombre, objetivo, fecha objetivo, hitos y entregables. Si el proyecto viene de un repo
personal, lee su `README` y el `estado.md` de la bitácora
(`bitacora-personal/proyectos/<nombre>/estado.md`). Pregunta solo lo que falte; no inventes
fechas ni entregables.

### 2. Proponer la estructura y pedir aprobación

Muestra una tabla corta (plantilla en `references/plantilla-propuesta.md`) con:

- **Espacio** Scrum con clave de 2 a 4 letras, sin chocar con las existentes.
- **Hitos** como versiones con fecha.
- **Épicas** = entregables grandes, cada una ligada a su hito (fixVersion).
- **Tareas o historias** bajo cada épica, con prioridad; la etiqueta `agente` solo si un
  agente de IA puede construirla sin decisiones de Enzo.
- **Sprint 1** de 2 semanas con lo primero. No se inicia sin el sí de Enzo.

**No crees nada hasta recibir la aprobación.** Si Enzo ajusta, vuelve a mostrar la tabla.

### 3. Crear, en este orden

1. **Espacio.** Si la herramienta de crear espacios de Jira no está disponible (`createProject`
   del MCP crea un proyecto de Atlassian, no un espacio de Jira; no lo uses para esto),
   pide a Enzo que lo cree en la web, **eligiendo la plantilla Scrum**, y espera la clave.
2. **Tablero**, si el espacio no trae uno (`createJiraBoard`).
3. **Versiones** (hitos) con `manageJiraProjectVersion`.
4. **Épicas** (`createJiraIssue`, tipo Epic) ligadas a su versión.
5. **Tareas** bajo cada épica.
6. **Sprint** (`manageJiraSprint`, acción `create`) y mover las tareas del primero.

Cada paso es **idempotente**: busca antes de crear (por nombre y proyecto) para no duplicar si
se repite la orden o se reanuda tras un fallo.

### 4. Verificar

Relee lo creado con JQL acotada y compara con la tabla aprobada: cantidad de épicas, tareas,
versiones y contenido del sprint. Entrega el enlace del tablero. Si algo falta, repórtalo.

### 5. Registrar en la bitácora

Agrega el campo `jira: <URL del espacio>` en el `estado.md` del proyecto, sin otros cambios.
Si el proyecto no está en la bitácora, avisa a Enzo; no lo registres por tu cuenta.

## Otros modos

| Pedido | Qué haces |
|---|---|
| «crea el sprint de X» | Propón nombre, fechas y tareas; crea con aprobación; no lo inicies sin sí |
| «cierra el sprint de X» | Muestra qué queda abierto y adónde irá; con confirmación, cierra y mueve lo pendiente |
| «qué hay en el sprint de X» / «qué hay pendiente en X» | Lectura con JQL acotada; resume por estado |
| «mueve esta tarea» | Transición con `transitionJiraIssue`; confirma el cambio releyendo |

## Reglas firmes

- JQL acotada por proyecto, siempre.
- Idempotente: buscar antes de crear.
- Lee primero, cambia después; muestra lo que cambiarás cuando afecte a más de un issue.
- Las operaciones del MCP que no son de uso común se descubren con `discover` y se ejecutan
  con `executeRead` o `executeWrite` usando el esquema que devuelve; no inventes parámetros.
  Detalle en `references/herramientas-mcp.md`.
- Al terminar, informa en pocas líneas: qué se creó, dónde está (enlaces) y qué queda pendiente
  de Enzo.
