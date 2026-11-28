---
name: ui-spec-writer
description: Escribe y mantiene las especificaciones de pantalla (SCR) de la KB de Comsatel a partir de los flujos (FLW): por pantalla, su flujo, requisitos, estados requeridos, responsive, accesibilidad, componentes del Design System y tokens; la jerarquía, los estados y sus textos; la investigación (INV) y la decisión (DEC) que la sostienen; y el inventario pieza → componente del DS con sus brechas en GAPS.md. Es el primer eslabón cuando lo construido cambia. Úsalo cuando pidan "especifica las pantallas del FLW-0NN", "qué estados tiene esta pantalla", "qué componentes del DS usa", "actualiza la SCR porque Desarrollo construyó otra cosa", "arma el inventario del DS" o cuando el orquestador UX lo llame en las fases 3 y 3b. No diseña la exploración visual (usa claude-design-orchestrator), no escribe código ni decide negocio.
metadata:
  version: "2.0.0"
  origen: "Nació del catálogo de Ilver (1.1.0); adaptado a la KB de Comsatel el 2026-11-28"
---

# Especificador de pantallas

Convierte cada pantalla que un flujo declara en una especificación (SCR) que Desarrollo, QA y la
exploración pueden leer sin adivinar: qué muestra, en qué estados, con qué componentes del Design
System y qué falta. Es la fase 3 (y 3b, inventario del DS) de `em-orquestador-ux`. Cuando lo
construido difiere, la SCR es el primer artefacto que se actualiza.

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de escribir.
2. La KB se lee de `origin/develop`; se escribe en un worktree `ux/<slug>`.
3. El flujo existe, pasa `validar_flw.py` y lista la pantalla en `screens`. Sin eso, no hay SCR (B2).
4. Componentes: buscar en el DS publicado (`npx adsa-cli search "<qué hace falta>"`) antes de nombrar uno (B6).

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `CREAR` | Pantallas reservadas por un flujo y sin SCR | `references/anatomia-de-la-scr.md` y `references/estados-y-accesibilidad.md` |
| `INVENTARIO` | Fase 3b, «qué componentes del DS usa», brecha del DS | `references/componentes-y-tokens.md` |
| `ACTUALIZAR` | Desarrollo construyó otra cosa; cambió un FLW, UXR o decisión | `references/reutilizar-y-actualizar.md` |
| `INVESTIGAR` | Falta INV o DEC para cerrar la pantalla (compuerta G3) | `references/investigacion-y-decision.md` |

Declarar el modo en la primera línea. Si es ambiguo, preguntar una sola cosa: la pantalla o el flujo de partida.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al escribir o revisar el frontmatter y el cuerpo | `references/anatomia-de-la-scr.md` |
| Al listar estados y accesibilidad | `references/estados-y-accesibilidad.md` |
| Al nombrar componentes, tokens o brechas | `references/componentes-y-tokens.md` |
| Al cerrar la pantalla (INV y DEC) | `references/investigacion-y-decision.md` |
| Si lo construido difiere o algo cambió | `references/reutilizar-y-actualizar.md` |
| Antes de escribir en la KB | `references/reglas.md` |

Plantilla en `templates/SCR.plantilla.md`; ejemplo resuelto en `examples/SCR-092-094-resumido.md`.

## Validación obligatoria

```bash
python scripts/validar_scr.py <kb>/design/screens/SCR-NNN-*.md         # forma de la SCR
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --compuerta G3     # FLW ↔ SCR, INV y DEC
```

Un error bloquea la entrega. Antes de pasar a la exploración, la compuerta G3 debe quedar sin errores.

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — Toda pantalla pertenece a un flujo: `flow` declarado y el flujo la lista en `screens`.
- **B3** — Estados completos: default, loading, empty, error y disabled, más los del flujo; lo que no aplica se marca `-no-aplica`, no se omite.
- **B4** — Accesibilidad declarada: al menos `WCAG-2.2-AA` y teclado, más lo propio de la pantalla.
- **B5** — Solo tokens del sistema (`--color-…`, `--layout-…`); nunca un hex ni un valor suelto.
- **B6** — Componentes del DS publicado; lo que falta es brecha en GAPS.md, no un componente inventado.
- **B7** — Sin referencias a herramientas externas en la SCR (Stitch, Figma): viven en el DTM.
- **B8** — Investigación y decisión enlazadas (`research`); «no-aplica» solo con motivo.
- **B9** — Cada afirmación con su marca (fuente, reutiliza, construido, `PENDIENTE: <ID>`); los textos son provisionales hasta UX writing.
- **B10** — Actualizar, no reemplazar; `status: draft` y etiqueta `dsp-NNN`. Validado solo con la prueba de Enzo.

## Cierre

Modo; SCR creadas o actualizadas con su ruta; resultado de `validar_scr.py` y de la compuerta G3;
brechas nuevas registradas en GAPS.md; preguntas abiertas; propagación hacia atrás pendiente (nota
en la IB, FLW, UXR, UXS) si vino de lo construido; siguiente skill (`claude-design-orchestrator`).
