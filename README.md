# Skils

Repositorio central de los skills compartidos entre Codex y Claude Code.

## Fuente de verdad

Cada directorio dentro de `skills/` contiene el `SKILL.md` y sus referencias. La rama
principal es la fuente única de verdad: los cambios se revisan y publican aquí antes de
sincronizarlos con las instalaciones locales.

La CLI `skils` instala o actualiza el catálogo en Codex y Claude Code. Consulta la guía
completa en [docs/instalacion.md](docs/instalacion.md).

Para crear o actualizar un skill reutilizable, seguir el
[flujo canónico del catálogo](docs/sistema-skills-notion.md): fuente central, validación,
registro opcional en Notion, publicación explícita e instalación verificada.

La decisión y evidencia que justifican la CLI están documentadas en
[research/2026-09-cli-instalacion-directa-de-skills.md](research/2026-09-cli-instalacion-directa-de-skills.md).

## Skills publicados

| Skill | Estado | Entornos |
| --- | --- | --- |
| `angular-product-builder` | Activo | Codex, Claude Code |
| `product-orchestrator` | Activo | Codex, Claude Code |
| `comsatel-design-system` | Activo | Codex, Claude Code |
| `documentacion-handoff` | Activo | Codex, Claude Code |
| `epica-a-plan-desarrollo` | Activo | Codex, Claude Code |
| `gestion-proyectos` | Activo | Codex, Claude Code |
| `gestor-notion` | Activo | Codex, Claude Code |
| `investigador-de-producto` | Activo | Codex, Claude Code |
| `paridad-diseno-desarrollo` | Activo | Codex, Claude Code |
| `em-constructor-de-skills` | Activo | Codex, Claude Code |
| `orquestador-desarrollo` | Activo | Claude Code |
| `flujo-ds` | Activo | Claude Code |
| `flujo-producto` | Activo | Claude Code |
| `ux-a-desarrollo` | Activo | Claude Code |
| `verificar-calidad` | Activo | Claude Code |
| `traspaso-entre-computadoras` | Activo | Claude Code |
| `em-gestion-tareas` | Activo | Claude Code |
| `em-orquestador-ux` | Activo | Claude Code |
| `em-ux-requisitos` | Activo | Claude Code |
| `em-ux-flujos` | Activo | Claude Code |
| `em-ux-pantallas` | Activo | Claude Code |
| `web-atomic-component-designer` | Activo | Claude Code |
| `em-ux-entrega-a-desarrollo` | Activo | Claude Code |
| `em-ux-exploracion` | Activo | Claude Code |
| `figma-design-validator` | Activo | Claude Code |
| `em-ux-accesibilidad` | Activo | Claude Code |
| `design-qa` | Activo | Claude Code |
| `anatomy` | Activo (de terceros, sin modificar) | Claude Code |
| `micro-interactions` | Activo (de terceros, MIT, sin modificar): microinteracciones, movimiento y haptics | Claude Code |
| `m3-expressive` | Activo (de terceros, MIT, copia parcial de solo texto, sin modificar): Material 3 Expressive | Claude Code |
| `impeccable` | Activo (de terceros, Apache-2.0, sin modificar): diseño, auditoría y pulido de interfaces web | Claude Code |
| `hallmark` | Activo (de terceros, MIT, sin modificar): dirección visual y revisión de páginas nuevas | Claude Code |
| `stageshow` | Activo (de terceros, MIT, sin modificar): demos animadas de producto y verificación de encuadre | Claude Code |

Retirados: `stitch-ui-generator` (2026-11-28, sin uso tras el handoff 2.0.0).

Los skills de terceros llevan su `LICENSE` original, un `LICENSE-UPSTREAM.md` y un `UPSTREAM.json` con el commit del que salieron. Solo se copian los que declaran licencia; los que no la declaran no se vendorizan: ver [`docs/skills-de-terceros-sin-licencia.md`](docs/skills-de-terceros-sin-licencia.md). `impeccable`, `hallmark` y `stageshow` se copian con `npm run sync:terceros`, que fija su commit en `scripts/sync-skills-terceros.mjs`. La evaluación que justificó sumarlos está en [`research/2026-12-skills-diseno-ui-terceros.md`](research/2026-12-skills-diseno-ui-terceros.md).

### Skills de documentación de UX y desarrollo

- `orquestador-desarrollo` orquesta el desarrollo (flujo del DS y de los productos, verificación, publicación y despliegue). Su etapa previa es `em-orquestador-ux`, el orquestador de documentación, que coordina `em-ux-requisitos`, `em-ux-flujos`, `em-ux-pantallas`, `web-atomic-component-designer`, `em-ux-exploracion`, `figma-design-validator`, `em-ux-accesibilidad` y `em-ux-entrega-a-desarrollo`.
- **Fuente única:** los skills de documentación de UX se editan **aquí**, en `skills/<nombre>/`. La carpeta `.claude/skills` del repositorio `kb-ux-uxr` no es una fuente: es una copia instalada y se pisa al actualizar con `skils`. Un cambio hecho solo allí se pierde. Para cambiar uno: editar en este repositorio, correr `npm test`, publicar y reinstalar.
- Los skills nuevos están instalados solo en Claude Code; Codex requiere autorización explícita.

**Origen.** Los especialistas UX nacieron en el catálogo de Ilver (`skillcatalog`) y aquí se reescribieron con nombre propio (`em-ux-*`). `skills-manifest.json` → `origen` guarda, por skill, el repositorio, la ruta y el commit del que se tomaron. Para ver qué cambió allá desde entonces: `git fetch` en el clon y `node bin/skils.js novedades-origen --clon <ruta del clon>`. Las mejoras se traen a mano, revisándolas; nunca con merge. Los validadores aceptan el nombre anterior en `generated.by` de los artefactos que ya están en la KB.

La correspondencia entre los nombres vigentes y los registros históricos de Notion está
en [`notion-registry.md`](notion-registry.md).

## Ciclo obligatorio de producto y diseño

El dueño es `em-orquestador-ux`: su [protocolo canónico](skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) exige verificación previa independiente y sincronización de cierre en cada desarrollo, mejora, análisis o definición. Los consumidores se registran en `skills-manifest.json` → `protocols`; ese registro documenta el contrato, no instala dependencias automáticamente. Resolver el dueño instalado o en la fuente central; si falta, detenerse. El detalle no se copia entre skills.

## Convención de actualización

La paridad estática KB–código es obligatoria en el cierre de front/documentación y antes
del MR: `paridad-diseno-desarrollo`, modo `KB-CODIGO`, mantiene el
[comparador declarativo y su contrato](skills/paridad-diseno-desarrollo/references/paridad-kb-codigo.md).
El ciclo de retroalimentación lo invoca; los consumidores están en `skills-manifest.json`.
Un MATCH cubre las proyecciones declaradas y no reemplaza revisión semántica o visual.

1. Actualizar el skill y sus `references/` en este repositorio.
2. Revisar los cambios y validar que toda referencia citada exista.
3. Publicar el commit en `main`.
4. Sincronizar la versión aprobada en `~/.codex/skills/` y `~/.claude/skills/`.

No mantener copias manuales con nombres alternos o respaldos dentro de los directorios
de skills: el repositorio y su historial Git son el respaldo.

Los directorios que no figuran en `skills-manifest.json` no se distribuyen. Pueden
conservarse temporalmente como material de evaluación, pero no representan una versión
activa ni sustituyen un skill publicado.
