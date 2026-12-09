---
name: em-proyecto-jira
description: >
  Monta y mantiene en Jira Cloud (enzomacalupu.atlassian.net) el entorno de un proyecto
  PERSONAL de Enzo: espacio Scrum, tablero, hitos como versiones, épicas, tareas y sprints.
  Propone la estructura en una tabla corta y pide aprobación antes de crear nada; es
  idempotente (busca antes de crear) y siempre acota las búsquedas por proyecto. Usar cuando
  pidan "inicia el proyecto X", "arma el tablero de X", "crea el sprint", "cierra el sprint de
  X", "qué hay en el sprint de X", "qué hay pendiente en X", "mueve esta tarea" o "arma las
  épicas e hitos de X en Jira". No sirve para proyectos de Comsatel: esos van a em-gestion-tareas.
metadata:
  version: "1.1.0"
  reemplaza: "proyecto-jira 1.0.0 (renombrado por B16 de em-constructor-de-skills)"
---

# Proyecto en Jira — entorno de un proyecto personal

Convierte la idea de un proyecto personal en un entorno ordenado dentro de Jira Cloud: espacio,
tablero, hitos, épicas, tareas y sprint. Las tareas personales viven en Jira; Notion ya no las
lleva. Idioma: español neutro latinoamericano con tuteo, sin voseo.

## Verificación de arranque

1. **Alcance.** ¿El proyecto es personal? Si es de Comsatel (paquetes DSP, clientes, equipos de
   la empresa), detenerse y derivar a `em-gestion-tareas` (B1).
2. **MCP.** Confirmar que `atlassian` responde (`atlassianUserInfo` o
   `getAccessibleAtlassianResources`). Si no está, la sesión arrancó antes de que existiera
   `ATLASSIAN_MCP_AUTH`: pedir a Enzo reabrirla. Respaldo parcial para issues: `orca jira search`,
   `orca jira create`, `orca jira status set`. No simular lecturas ni cambios (B6).
3. **Sitio y espacios.** Sitio `enzomacalupu.atlassian.net`. Listar los espacios existentes antes
   de proponer una clave (hoy: `KAN` «Hub Enzo» y `SAM1`).
4. **JQL siempre acotada** por proyecto: `project = KEY AND …`. Sin acotar, este sitio da 400 (B3).

## Detección de modo

Declarar el modo en la primera línea. Leer su guía antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `INICIAR` | «inicia el proyecto X», «arma el tablero de X», «arma las épicas e hitos» | `references/flujo-iniciar-proyecto.md` y `references/plantilla-propuesta.md` |
| `SPRINT` | «crea el sprint», «cierra el sprint de X» | `references/otros-modos.md` (sección Sprint) |
| `CONSULTAR` | «qué hay en el sprint de X», «qué hay pendiente en X» | `references/otros-modos.md` (sección Consultar) |
| `MOVER` | «mueve esta tarea» | `references/otros-modos.md` (sección Mover) |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al proponer la estructura | `references/plantilla-propuesta.md` |
| Antes de llamar a una herramienta del MCP, o si falla | `references/herramientas-mcp.md` |
| Al crear el espacio o los tableros (sin verificar aún) | `references/flujo-iniciar-proyecto.md` |

## Cómo se ejecuta

1. **Proponer** la estructura en una tabla corta y **pedir aprobación**. No se crea nada antes.
2. **Crear en orden** (espacio → tablero → versiones → épicas → tareas → sprint), buscando antes
   de crear cada pieza para no duplicar (B4).
3. **Verificar** releyendo con JQL acotada y comparando con lo aprobado; entregar el enlace del tablero.
4. **Registrar** `jira: <URL del espacio>` en el `estado.md` del proyecto en la bitácora, sin otros cambios.

## Validación

Tras crear, comparar contra la tabla aprobada: cantidad de épicas, tareas, versiones y contenido
del sprint. Si algo falta o difiere, reportarlo con el error real; no darlo por hecho.

## Reglas de bloqueo

- **B1** — Nunca crear en este Jira nada de Comsatel. Si el pedido es de la empresa, detenerse y derivar a `em-gestion-tareas`.
- **B2** — No crear nada antes de la aprobación de la estructura; no iniciar un sprint sin el sí de Enzo.
- **B3** — JQL siempre acotada por proyecto. Sin acotar, el sitio responde 400.
- **B4** — Buscar antes de crear (por nombre y proyecto): el flujo debe poder repetirse sin duplicar.
- **B5** — Nada destructivo sin confirmación explícita: borrar issues, versiones, sprints o espacios, o cambiar el estado de muchos issues a la vez.
- **B6** — No simular: si el MCP falla o una operación da error, decirlo con el error real y no afirmar que algo se creó.
- **B7** — Nunca pedir, leer, imprimir ni copiar el token (`ATLASSIAN_MCP_AUTH`). Si Enzo lo pega en el chat, avisar que conviene regenerarlo.

## Cierre

Informar en pocas líneas: qué se creó (con enlaces), qué se verificó y qué queda de Enzo (por
ejemplo, crear el espacio en la web con la plantilla Scrum y dar la clave).
