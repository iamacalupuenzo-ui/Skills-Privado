---
name: em-sitio-web-copiar
description: >
  Replica fielmente un sitio web de referencia en código (hoy Astro 7 + Tailwind 4 + GSAP):
  extrae capturas, medidas, tokens y animaciones con Playwright, construye sección por
  sección con contenido propio y verifica cada cambio con capturas y mediciones. Guarda las
  lecciones del caso Bristles (barbería Stand 26). Usar cuando pidan "copia este sitio web",
  "haz el sitio igual que esta plantilla", "replica las animaciones de esta página",
  "extrae los estilos de este sitio" o "compara mi sitio con la referencia". No publica ni
  despliega el sitio y no usa fotos ni marca de la referencia en el resultado final.
metadata:
  version: "1.0.0"
---

# Copiar un sitio web

Lleva un sitio de referencia a código propio que se ve y se mueve igual, con textos, fotos
y marca del cliente. Se avanza por evidencia: capturas y medidas, no resúmenes.

## Verificación de arranque

1. Confirmar la URL de la referencia, el cliente y el framework (por defecto Astro 7).
2. Comprobar que Playwright responde: `npm ls playwright` y Chrome instalado
   (`channel: "chrome"`). Si falta, `npm i -D playwright` y detener solo lo que dependa.
3. Leer `references/lecciones-bristles.md`: es lo que falló la primera vez.
4. Ubicar `referencia/` y `guia/` del proyecto; si no existen, empezar en EXTRAER.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo completo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `EXTRAER` | «extrae», «analiza esta plantilla», «saca los estilos y animaciones» | `references/protocolo-extraer.md` |
| `CONSTRUIR` | «construye», «copia esta sección», «implementa la animación» | `references/protocolo-construir.md` |
| `VERIFICAR` | «compara con la referencia», «revisa», «¿se parece?» | `references/protocolo-verificar.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al escribir un efecto de movimiento | `references/animaciones-gsap.md` |
| Al estructurar el proyecto Astro | `references/astro-practicas.md` |
| Un efecto no sale a la primera | `references/playground.md` |

Scripts: `scripts/capturar-secciones.mjs` y `scripts/capturar-scroll.mjs`
(`node scripts/<script>.mjs` sin argumentos muestra el uso).

## Reglas de bloqueo

Detalle y ejemplos en `references/lecciones-bristles.md`.

- **B1** — No construir sin `referencia/` (capturas y medidas): los tokens solos no transmiten composición ni movimiento.
- **B2** — No declarar «listo» ni «igual» sin captura vista y, si hay alineación, medida con `getBoundingClientRect`.
- **B3** — Un cambio, una verificación: nada de acumular cambios y mirar después.
- **B4** — Los efectos con `pin`, scrub o entrada se verifican en inicio, mitad y final, no solo al final.
- **B5** — No copiar fotos, ilustraciones, textos ni marca de la referencia al resultado publicado.
- **B6** — Verificar 1440, 820 y 390 px, `prefers-reduced-motion` y que no haya scroll horizontal.
- **B7** — Sin `npm run build` y `npx astro check` en verde no se cierra un bloque.
- **B8** — El entregable visual para la persona es un HTML local autocontenido, nunca un artefacto de Claude.

## Cierre

Reportar corto: qué se verificó (capturas y medidas), qué quedó igual, qué difiere y qué
no se pudo verificar. Actualizar `estado.md` con qué se hizo, qué sigue y qué se necesita de
la persona. Añadir a `references/lecciones-bristles.md` todo error nuevo y su corrección.
