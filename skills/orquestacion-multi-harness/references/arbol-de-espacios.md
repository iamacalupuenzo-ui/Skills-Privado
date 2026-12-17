# Árbol de espacios: Jarvis, worker principal y subworker

**¿Por qué una segunda vuelta va al mismo subworker y no a uno nuevo?**

## Índice

- En 30 segundos
- Cómo se delega
- Lo que aprendimos (2026-12-16 y 17)

## En 30 segundos

Jarvis (el maestro, en la bitácora personal) le delega a un proyecto, y el proyecto abre un subworker hijo por cada punto, con título y descripción. Enzo le responde directo al subworker. Una segunda vuelta va al mismo subworker: su agente ya tiene el contexto. La regla completa está en el `CLAUDE.md` global, en la sección «Trabajo en Orca».

## Cómo se delega

1. **Crear el hijo con su agente** en un solo paso:
   `orca worktree create --repo <proyecto> --name <corto> --parent-worktree <proyecto> --comment "<objetivo; entregable>" --agent claude --surface terminal --setup skip --prompt "<encargo completo>"`
2. **Título y pestaña**: `orca worktree set --worktree <hijo> --display-name "Proyecto · Frente · Punto" --workspace-status in-progress` y `orca terminal rename --terminal <handle> --title "<Frente · Punto>"`. El handle sale de `orca terminal list`.
3. **El encargo va completo en el prompt**: qué entregar, dónde, las pruebas que tienen que pasar y a quién se reporta. El hijo no debe tener que preguntarle al padre lo que el padre ya sabía.
4. **Al recibir el reporte**, el padre lo verifica (PR fusionado, plugin cargado, archivo en su lugar), marca el hijo con `--workspace-status completed` y le reporta a Jarvis en pocas líneas.

## Lo que aprendimos (2026-12-16 y 17)

- **Segunda vuelta, mismo subworker.** Se vuelve a marcar `in-progress` y se le manda el pedido con `orca orchestration send --to <su terminal>`. Así se conserva todo lo que el agente ya sabía del trabajo.
- **El handle de la terminal cambia** cuando una sesión se reinicia. Antes de enviar algo, búscalo en `orca worktree ps`, que muestra el agente y su terminal de cada espacio.
- **Los proyectos no se cuelgan de Jarvis.** Se probó y lo convertía en una carpeta de todo, incluso de repos de la empresa. Jarvis los ve en vivo.
- **Un subworker puede apartarse del encargo si tiene evidencia.** El del Visor de agentes no instaló el hook pedido, porque Orca ya pasaba esos eventos a los plugins. El padre revisa que la razón se sostenga y la reporta tal cual.
