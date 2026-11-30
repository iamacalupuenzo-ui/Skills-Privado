---
name: em-ux-exploracion
description: Explora en baja fidelidad las pantallas (SCR) de un flujo en Claude Design y deja la exploración registrada en la KB de Comsatel como Intent Brief (IB): qué se valida, las pizarras por pantalla y estado con los componentes del Design System nombrados, lo que validó de estructura y flujo, las brechas nuevas (a la SCR y a GAPS.md), las capturas y la validación de Enzo. Si hay alternativas, la elección humana queda en un DEC. Úsalo cuando pidan "explora las pantallas del FLW-0NN", "arma la exploración en baja fidelidad", "haz el IB del paquete", "compara estas dos alternativas", "registra la exploración con sus capturas" o cuando el orquestador UX lo llame en la fase 4. No especifica pantallas (usa em-ux-pantallas), no consolida la UXS (usa em-ux-especificacion) y no aprueba por Enzo.
metadata:
  version: "3.0.0"
  origen: "Nació del catálogo de Ilver (1.1.0); adaptado a la KB de Comsatel el 2026-11-28"
---

# Exploración en Claude Design

Comprueba, antes de construir o sobre lo ya construido, que las pantallas especificadas se pueden
cumplir con el Design System: la estructura y el flujo, no el estilo. Es la fase 4 de
`em-orquestador-ux` y no se salta, aunque Desarrollo ya haya construido (Enzo, 2026-11-26).

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de explorar.
2. Las SCR existen, pasan `validar_scr.py` y la compuerta G3. La exploración lee las SCR y su
   inventario, **no la UXS** (la UXS va después y agrupa la exploración) (B2).
3. ¿Hay front construido? Entonces el diseño se guía por el front: la exploración solo valida
   estructura y flujo, y los ajustes visuales van después sobre lo construido (B3).
4. El siguiente ID de IB sale del máximo entre todas las ramas remotas de la KB y la base de Notion (B10).

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `EXPLORAR` | Fase 4, «explora las pantallas», SCR sin IB | `references/explorar-en-claude-design.md` |
| `ALTERNATIVAS` | Hay una elección UX abierta entre dos o más formas | `references/alternativas-y-decision.md` |
| `REGISTRAR` | Lienzo hecho; falta el IB, las capturas o la validación | `references/anatomia-del-ib.md` y `references/capturas-y-validacion.md` |
| `ACTUALIZAR` | Cambió una SCR o lo construido después de validar la IB | `references/capturas-y-validacion.md`, sección 4 |

Declarar el modo en la primera línea. Si es ambiguo, preguntar una sola cosa: el flujo o las pantallas.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al armar el lienzo y las pizarras | `references/explorar-en-claude-design.md` |
| Si hay alternativas o una elección humana | `references/alternativas-y-decision.md` |
| Al escribir o revisar el IB | `references/anatomia-del-ib.md` |
| Al guardar capturas y pedir la validación | `references/capturas-y-validacion.md` |
| Antes de escribir en la KB | `references/reglas.md` |

Plantilla en `templates/IB.plantilla.md`; ejemplo resuelto en `examples/IB-025-resumido.md`.

## Validación obligatoria

```bash
python scripts/validar_ib.py <kb>/design/explorations/IB-NNN-*.md      # forma, capturas y validación
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --compuerta G4     # exploración con capturas
```

Un error bloquea la entrega. Sin la compuerta G4 en verde no se pasa a la UXS (fase 4b).

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — Toda exploración cuelga de SCR válidas y de su flujo; lee las SCR, no la UXS.
- **B3** — Con front construido, manda el front: se valida estructura y flujo, no se rediseña.
- **B4** — Baja fidelidad: cada bloque nombra su componente del DS; nada de estilo final ni HTML que imite los `cs-*` como entregable.
- **B5** — No inventa: campos, permisos, textos y cifras salen de la SCR; lo que falta se rotula con su pregunta.
- **B6** — Una brecha nueva va a la tabla de la SCR y a GAPS.md; una ya registrada se cita por su ID.
- **B7** — Toda exploración guarda capturas en la KB y las lista en `captures` (compuerta G4).
- **B8** — La elección entre alternativas y la validación son de Enzo; el agente las transcribe, no las decide.
- **B9** — Exploración no es diseño gobernado: la IB no se entrega a Desarrollo como diseño aprobado.
- **B10** — IDs permanentes y sin choques; actualizar, no reemplazar.

## Cierre

Modo; IB creada o actualizada con su ruta; enlace del lienzo; capturas guardadas; resultado de
`validar_ib.py` y de la compuerta G4; brechas nuevas (SCR y GAPS.md); DEC si hubo elección;
validación de Enzo pendiente o registrada; siguiente skill (`em-ux-especificacion`).
