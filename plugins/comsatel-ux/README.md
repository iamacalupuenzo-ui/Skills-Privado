# comsatel-ux

Documentación de UX/UI de CL2 Flotas para Claude Code. `em-orquestador-ux` coordina a los demás skills y delega en `em-ux-especificacion` la consolidación de la especificación de diseño (UXS), con un veredicto de preparación por etapa y por consumidor.

| Skill | Produce |
|---|---|
| `em-orquestador-ux` | Orquestador. Diagnóstico, plan por fases, auditoría y el control de cierre de paquete |
| `em-ux-requisitos` | Requisitos UX (UXR) y preguntas abiertas |
| `em-ux-flujos` | Flujos (FLW) |
| `em-ux-pantallas` | Pantallas (SCR), componentes y tokens |
| `em-ux-especificacion` | La UXS (UX Context Pack) de un paquete DSP-NNN: veredicto por consumidor, hallazgos y preguntas abiertas |
| `em-ux-exploracion` | Exploración en baja fidelidad (IB) y alternativas en Claude Design |
| `em-ux-accesibilidad` | Informe WCAG 2.2 AA (ARP) sobre lo construido |
| `em-ux-entrega-a-desarrollo` | Pase a Desarrollo (HOF) cuando el prototipo está aprobado |

Son 1 orquestador y 7 especialistas. Supera en uno los 6 del estándar a propósito: el handoff cierra el paquete con todos los recursos validados (ver `pack.yaml`). `web-atomic-component-designer` y `figma-design-validator` quedaron fuera del plugin el 2026-11-28; `stitch-ui-generator` se retiró del catálogo ese mismo día. Los especialistas se renombraron a `em-ux-*` el 2026-11-30; los nombres anteriores siguen aceptados en `generated.by` de la KB.

## Controles que trae

| Control | Qué hace | Dónde está |
|---|---|---|
| **Auditoría de cierre** | `audit_ux.py --exigir-uxs` marca como error un paquete con pantallas especificadas y sin UXS (`PAQUETE_SIN_UXS`) y avisa de artefactos que la UXS no indexa (`UXS_NO_INDEXA`) | `em-orquestador-ux/scripts/audit_ux.py` |
| **Guardia de la UXS (hook)** | Frena el `git push` de una rama `ux/*` que toca un paquete sin UXS. Solo actúa en repositorios de diseño (con `design/specs` y `design/ux-requirements`) | `hooks/hooks.json` y `em-orquestador-ux/hooks/guardia-uxs.mjs` |
| **Compuerta GU** | La consolidación es una compuerta del pack, también en la vía directa a front end | `pack.yaml` |

El guardia necesita Node y Python 3. Se prueba con `node skills/em-orquestador-ux/hooks/probar-guardia-uxs.mjs`. Su modo lo fija la persona (no el agente) con la variable de entorno `COMSATEL_UX_GUARDIA`: `bloquea` (por defecto), `aviso` (pide confirmar) u `off`.

## Instalar

```
/plugin marketplace add <ruta o URL de este repositorio>
/plugin install comsatel-ux@comsatel-skills
```

Abre una sesión nueva para que cargue. Los skills se invocan como `comsatel-ux:<skill>`.

## Qué necesita en cada equipo

- **Python 3** en el PATH: cada especialista trae su validador en `scripts/` (por ejemplo `validar_hof.py`) y el orquestador usa `scripts/audit_ux.py`. En Windows suele ser `py -3`; si `python` no funciona, el agente debe usar ese.
- **Un repositorio `knowledge-base`** con la carpeta `knowledge-base/design/`: ahí se escriben los UXR, flujos y pantallas.
- **Entrada:** historias y reglas de `af-requirements-orchestrator` (otro grupo de skills, que no viaja en este plugin). Sin historias el orquestador no arranca.

## Qué no incluye

- El módulo personal de Notion de `em-orquestador-ux`: la copia se genera sin él.
- La etapa siguiente: `comsatel-desarrollo` (`orquestador-desarrollo` deriva aquí cuando falta documentación de UX).

## Si ya tenías estos skills en `.claude/skills`

El repositorio `knowledge-base` ya los trae en `.claude/skills`. No instales el plugin y esa carpeta a la vez en el mismo proyecto: podrían aparecer dos veces (`em-orquestador-ux` y `comsatel-ux:em-orquestador-ux`).

## Mantenimiento

La fuente de los skills es `skills/<nombre>/` en la raíz del repositorio. La carpeta `skills/` de este plugin es una copia generada: no se edita a mano. Tres ajustes se aplican al generarla (las rutas `.claude/skills/...` pasan a `${CLAUDE_SKILL_DIR}` y se corrige una verificación del worktree) y están listados en `scripts/construir-plugin.mjs`.

```
npm run construir-plugin -- ux   # regenera la copia
npm test                         # falla si la copia difiere de lo que genera la fuente
```
