---
name: ux-context-builder
description: Arma y mantiene la UXS (Especificación UX, el «UX Context Pack») de un paquete DSP-NNN desde los artefactos reales de la KB de Comsatel. Indexa sus UXR, flujos, pantallas, exploración y decisiones; calcula con evidencia el veredicto por consumidor (exploración, Desarrollo, QA, Stitch, Figma); lista las preguntas abiertas con su responsable y deja la validación humana pendiente. Es el cierre del diseño de un paquete y va después de la exploración, porque la agrupa. Úsalo cuando pidan «arma la UXS», «consolida el paquete», «el UX context pack», «cierra el paquete de diseño», «actualiza la UXS», cuando `audit_ux.py` avise PAQUETE_SIN_UXS o UXS_NO_INDEXA, o cuando el hook de la UXS frene el push de una rama `ux/*`. No redacta UXR, flujos ni pantallas (usa ux-requirements-analyzer, user-flow-designer y ui-spec-writer), no explora (usa ux-design-explorer) ni aprueba nada: la UXS nace en draft.
metadata:
  version: "2.1.0"
  origen: "Nació en el catálogo de Ilver; adaptado a la KB de Comsatel el 2026-11-28"
---

# Constructor de la UXS

Consolida un paquete de diseño en una UXS que leen Desarrollo, QA y quien continúe el paquete: qué
artefactos hay, qué falta, quién responde cada pregunta y si cada consumidor puede avanzar. Es la
fase 4b de `em-orquestador-ux` (compuerta GU) y el último eslabón del orden de propagación.

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de armar.
2. La KB se lee de `origin/develop`; se escribe en un worktree `ux/<slug>`.
3. El paquete tiene scope pack y artefactos con la etiqueta `dsp-NNN`; las SCR pasan la compuerta G3.
4. La exploración (IB) va antes: si falta, la UXS lo dice como hallazgo Mayor; no se arma en su lugar (B3).

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `CREAR` | Paquete sin UXS; PAQUETE_SIN_UXS; el hook frenó el push | `references/anatomia-de-la-uxs.md` y `references/criterios-de-veredicto.md` |
| `ACTUALIZAR` | Cambió un artefacto del paquete; UXS_NO_INDEXA; lo construido difiere | `references/actualizar-sin-perder.md` |
| `REVISAR` | «¿Está lista la UXS?», «¿qué falta para cerrar el paquete?» | `references/criterios-de-veredicto.md` |

Declarar el modo y el paquete en la primera línea.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al armar o revisar las secciones | `references/anatomia-de-la-uxs.md` |
| Al decidir o comprobar un veredicto | `references/criterios-de-veredicto.md` |
| Si la UXS ya existe | `references/actualizar-sin-perder.md` |
| Antes de escribir en la KB | `references/reglas.md` |

Plantilla en `templates/UXS.plantilla.md`; ejemplo resuelto en `examples/UXS-007-resumido.md`.

## Cómo se arma

```bash
python scripts/build_uxs.py <kb> --paquete DSP-NNN --dry-run                       # en seco: conteos y veredictos
python scripts/build_uxs.py <kb> --paquete DSP-NNN --construido "<qué y dónde>" --responsable "<rol>"
python scripts/build_uxs.py <kb> --paquete DSP-NNN --actualizar --salida <tmp>      # regenerar para fusionar
python scripts/validar_uxs.py <kb>/design/specs/UXS-NNN-*.md                       # forma
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --exigir-uxs --paquetes DSP-NNN
```

Lo que el script no puede saber (qué está construido y dónde, quién valida) lo dice una persona;
sin ese dato queda «sin información» (B4). `--actualizar` nunca sobrescribe la UXS de la KB.

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — Sin pantallas del paquete no hay UXS; no se rellena con UXR sueltos.
- **B3** — La exploración va antes; si falta o no tiene capturas, la UXS lo muestra, no lo tapa.
- **B4** — No se inventa: lo construido, el responsable y el corte los dice una persona.
- **B5** — Una UXS por paquete; actualizar fusiona por sección y conserva lo curado.
- **B6** — Nace en `draft` con la validación humana pendiente; nunca `approved` ni `verified`.
- **B7** — Los artefactos sin etiqueta `dsp-NNN` no se adivinan; se pide etiquetarlos.
- **B8** — Cada veredicto lleva su razón; un CONDITIONAL dice qué pregunta, quién responde y qué se pospone.
- **B9** — No se esconde un hallazgo para mejorar un veredicto.
- **B10** — Armar no autoriza subir: push y MR en la KB siguen las reglas de GitLab de Comsatel.

## Cierre

Paquete y modo; UXS creada o actualizada con su ruta; conteos; veredictos por consumidor con su
razón; hallazgos abiertos (Q-UXS); resultado de `validar_uxs.py` y de `audit_ux.py --exigir-uxs`;
qué decide quién. Siguiente: `accessibility-reviewer` sobre lo construido o `ux-development-handoff`.
