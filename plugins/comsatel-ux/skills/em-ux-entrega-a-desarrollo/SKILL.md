---
name: em-ux-entrega-a-desarrollo
description: Arma el pase a Desarrollo de un paquete de diseño de Comsatel cuando el prototipo está terminado y deja en la KB un HOF (UX Development Handoff) que enlaza la UXS y dice, por pantalla, qué prototipo se aprobó (código validado o Figma), qué construir o conectar, qué datos simulados reemplazar, qué decisiones respetar y qué falta. Calcula la preparación de cada pantalla desde la SCR (READY, CONDITIONAL o NOT_READY) y no deja pasar un paquete con bloqueos. Úsalo cuando pidan «arma el handoff», «haz el pase a Desarrollo», «¿está listo para desarrollo?» o «cierra el paquete de entrega», o cuando audit_ux.py avise la compuerta G7. No construye ni corrige el prototipo (usa ux-a-desarrollo), no evalúa accesibilidad (usa em-ux-accesibilidad), no valida Figma (usa figma-design-validator) ni aprueba; la aprobación del pase es de Enzo.
metadata:
  version: "3.1.0"
  origen: "Nació en el catálogo de Ilver; adaptado a la KB de Comsatel el 2026-11-28 sin DTM ni Stitch"
---

# Pase a Desarrollo

Cuando el prototipo de un paquete está terminado y aprobado, arma el documento que reciben los
desarrolladores. Calcula si cada pantalla está lista desde lo que dice su SCR, no desde lo que se
espera.

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de armar el pase.
2. El paquete tiene su UXS y sus SCR en la KB; se trabaja en la rama de diseño del paquete.
3. Cada pantalla tiene un prototipo: código con Shell y micro UI, o Figma en alta fidelidad.
4. Sin UXS o sin prototipo: BLOCKED, y se devuelve a `em-ux-especificacion` o a `ux-a-desarrollo`.

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `ARMAR` | «arma el handoff», paquete sin HOF, compuerta G7 | `references/armar-el-pase.md` y `references/anatomia-del-hof.md` |
| `REVISAR` | «¿está listo para desarrollo?», sin escribir | `references/prototipo-aprobado.md` |
| `ACTUALIZAR` | Cambió una pantalla después del pase, nuevo corte | `references/armar-el-pase.md`, sección 5 |

Declarar el modo, el paquete y las pantallas en la primera línea.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al decidir si una pantalla está lista | `references/prototipo-aprobado.md` |
| Al reunir lo que necesita Desarrollo | `references/armar-el-pase.md` |
| Al escribir el HOF | `references/anatomia-del-hof.md` |
| Al ubicar el pase en el flujo o en una compuerta | `references/quien-lo-usa.md` |
| Al mostrar a Desarrollo un cambio de estado (error, corrección, confirmación) | skill `stageshow` (de terceros): una demo animada que se enlaza desde el HOF |
| Antes de escribir en la KB | `references/reglas.md` |

Plantilla en `templates/HOF.plantilla.md`; ejemplo resuelto en `examples/HOF-001-resumido.md`.

## Cómo se valida

```bash
python scripts/validar_hof.py <kb>/design/handoff/HOF-NNN-*.md --kb <kb>   # forma y preparación calculada
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --compuerta G7          # compuerta del pase
```

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — El HOF se arma cuando el prototipo está terminado; no se adelanta.
- **B3** — `result` nunca es mejor que la preparación calculada desde las SCR.
- **B4** — Un bloqueo abierto es NOT_READY, aunque su dueño sea el DS o el Shell.
- **B5** — Se enlaza la UXS y cada SCR; no se copian.
- **B6** — El HOF queda en draft o in_review; aprobar el pase es de Enzo, con nombre y fecha.
- **B7** — Lo que no está en la KB se escribe como «lo define Desarrollo» o como pregunta abierta.
- **B8** — Lo que falta se devuelve a su dueño; el HOF no corrige pantallas ni informes.
- **B9** — Armar el pase no autoriza subir a la KB: GitLab de Comsatel necesita la autorización de Enzo.

## Cierre

Modo, paquete y pantallas; HOF creado o actualizado con su ruta; resultado con la preparación de
cada pantalla; bloqueos y condiciones con su dueño; resultado de `validar_hof.py --kb` y de
`audit_ux.py --compuerta G7`; qué decide Enzo. En CL2 Flotas, la tarea «Paquete de entrega» se
cierra con dos recursos enlazados: este HOF y el pase vivo del paquete
(`traspaso-entre-computadoras`). Siguiente: `orquestador-desarrollo`, o el dueño de cada bloqueo.
