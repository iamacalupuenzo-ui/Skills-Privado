---
name: em-ux-accesibilidad
description: Evalúa WCAG 2.2 AA sobre lo construido (micro UI, Shell y Design System levantados en local con datos simulados) y deja en la KB de Comsatel un ARP (Accessibility Report) por pantalla o grupo de pantallas, enlazado desde la SCR. Mide con navegador, axe y teclado; dice si cada hallazgo es de la pantalla, del Shell o del Design System y lleva lo del DS a GAPS.md; reevalúa cada versión sin perder el historial y frena el Validado mientras falte evidencia sobre lo implementado. Úsalo cuando pidan «evalúa la accesibilidad», «haz el ARP», «revisa WCAG de esta pantalla» o «reevalúa tras el arreglo», o cuando audit_ux.py avise CONSTRUCCION_SIN_ARP, A11Y_SIN_PASS o VALIDADO_SIN_A11Y_IMPLEMENTADA. Sobre una SCR o Figma solo hace un diagnóstico preliminar, que nunca da pass. No corrige el front (usa ux-a-desarrollo), no cambia el Design System (usa flujo-ds) ni aprueba; la prueba con Enzo en el navegador es humana.
metadata:
  version: "3.0.0"
  origen: "Nació en el catálogo de Ilver; adaptado a la KB de Comsatel el 2026-11-28"
---

# Revisor de accesibilidad

Evalúa lo que Desarrollo construyó, mientras se construye, y deja la evidencia en un ARP que leen
la compuerta G5, el Validado de la SCR y el handoff. Lo que vale es lo medido sobre la versión
construida; la especificación o Figma solo orientan.

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de evaluar.
2. La SCR existe, pasa la compuerta G3 y trae `a11y_requirements` y `required_states`.
3. Lo construido se levanta en local con datos simulados (nunca DEV, QA ni backend real) y se
   anotan los commits de Shell y micro UI y la versión del DS: eso es `version`.
4. Sin SCR, sin requisitos o sin algo que levantar: BLOCKED, y se devuelve al especialista dueño.

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `EVALUAR` | Pantalla en construcción sin ARP; CONSTRUCCION_SIN_ARP | `references/como-evaluar.md` y `references/anatomia-del-arp.md` |
| `REEVALUAR` | Cambió la versión; «ya lo arreglaron»; A11Y_SIN_PASS | `references/reevaluar-y-enlazar.md` |
| `PRELIMINAR` | Solo hay SCR o Figma; «revisa la spec» | `references/como-evaluar.md`, sección 5 |

Declarar el modo, las pantallas y la versión evaluada en la primera línea.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al preparar el entorno y medir | `references/como-evaluar.md` |
| Al escribir el informe | `references/anatomia-del-arp.md` |
| Al clasificar un hallazgo y decidir si bloquea | `references/hallazgos-y-responsables.md` |
| Al reevaluar, enlazar la SCR o pasar compuertas | `references/reevaluar-y-enlazar.md` |
| Antes de escribir en la KB | `references/reglas.md` |

Plantilla en `templates/ARP.plantilla.md`; ejemplo resuelto en `examples/ARP-055-resumido.md`.

## Cómo se valida

```bash
python scripts/validar_arp.py <kb>/design/accessibility/ARP-NNN-*.md --kb <kb>   # forma y enlace con la SCR
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --compuerta G5               # compuerta de construcción
```

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — Se evalúa lo construido, durante la construcción; no se espera al final.
- **B3** — Un diagnóstico de SCR o Figma no da pass ni abre el Validado.
- **B4** — `version` dice exactamente qué se midió: commits de Shell y micro UI y versión del DS.
- **B5** — Lo que no se midió se escribe como no evaluado; no se presume que pasa.
- **B6** — El informe queda en draft o in_review; aprobar y aceptar riesgos es de Enzo.
- **B7** — La evidencia (capturas, salidas de axe) vive en la KB y se enlaza con ruta relativa.
- **B8** — Cada hallazgo nombra su dueño: pantalla, Shell o Design System; lo del DS va a GAPS.md.
- **B9** — Un bloqueante abierto es `fail`; no se baja a observación para pasar la compuerta.
- **B10** — Evaluar no autoriza corregir el front, el Shell ni el DS, ni subir a la KB.

## Cierre

Modo, pantallas y versión; ARP creado o actualizado con su ruta; resultado y bloqueantes con su
dueño; qué quedó sin evaluar; brechas llevadas a GAPS.md; `validation.accessibility` de la SCR
actualizado; resultado de `validar_arp.py --kb` y de `audit_ux.py --compuerta G5`; qué decide
Enzo. Siguiente: corregir con `orquestador-desarrollo` (lo anota `ux-a-desarrollo` en el PRT) y reevaluar, o `em-ux-entrega-a-desarrollo` si pasa.
