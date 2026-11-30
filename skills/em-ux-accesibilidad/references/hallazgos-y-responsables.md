# Hallazgos y responsables

## Índice

1. Hallazgo u observación
2. Quién es el dueño
3. Cuándo bloquea
4. Cómo se escribe un hallazgo

## 1. Hallazgo u observación

- **H (hallazgo):** un criterio WCAG 2.2 AA no se cumple en lo medido. Va en `blocking`.
- **O (observación):** se cumple, pero hay un riesgo o una mejora (falta `aria-describedby`, un
  anuncio redundante). No bloquea.
- Si no se pudo medir, no es H ni O: va en «No evaluado».

## 2. Quién es el dueño

| Origen | Cómo reconocerlo | Qué se hace |
|---|---|---|
| Pantalla (micro UI) | El defecto está en el template o la lógica de la micro UI | Lo corrige `angular-product-builder` por `orquestador-desarrollo`; `ux-a-desarrollo` lo anota en el PRT y se reevalúa |
| Shell | Se repite en todas las pantallas del producto (menú de la cuenta, salto al contenido) | Se anota el archivo del Shell; lo corrige su equipo |
| Design System | Viene de un componente `cs-*` o de un par de tokens | Se busca en GAPS.md; si no está, `npm run gap:report` en el DS |

Un hallazgo del DS o del Shell que ya bloquea otros ARP se dice con sus números (por ejemplo,
«repite ARP-045-H2 y ARP-051-H1»): así se ve cuánto pesa la brecha.

## 3. Cuándo bloquea

- Todo H abierto bloquea, aunque su dueño sea el DS o el Shell: la pantalla, tal como se entrega,
  no cumple AA. El resultado es `fail`.
- Solo Enzo puede aceptar un H como riesgo conocido. Se registra con su nombre y fecha en el ARP y
  en `validation.accessibility.note` de la SCR. Entonces sale de `blocking` (precedente: ARP-032).
- `pass-with-observations` es un resultado intermedio: todo H está cerrado y quedan O. Para el
  Validado, Enzo acepta las O y el resultado pasa a `pass`.

## 4. Cómo se escribe un hallazgo

Qué control, qué se midió, cuánto da frente a cuánto pide WCAG, qué criterio y quién es el dueño:

> H1 — «Retirar identidad propia» es `cs-button` destructivo: texto blanco sobre
> `--color-background-danger-default`. Contraste 3,62:1; WCAG 1.4.3 pide 4,5:1. Es la brecha de
> GAPS.md del relleno de peligro. **Abierto, del Design System.**
