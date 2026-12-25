---
name: em-sitio-web-copiar
description: >
  Planea y construye sitios web, también corporativos de varias secciones y páginas, a partir
  de un sitio de referencia (hoy Astro 7 + Tailwind 4 + GSAP): define arquitectura y flujos,
  extrae capturas, medidas y animaciones con Playwright, construye sección por sección con
  contenido propio y verifica contraste, móvil desde 320 px y enlaces. Usar cuando pidan
  "copia este sitio web", "haz la web de esta empresa como esta referencia", "planea el sitio",
  "replica estas animaciones" o "compara mi sitio con la referencia". Publica solo si se pide
  y no usa fotos ni marca de la referencia.
metadata:
  version: "2.0.0"
---

# Copiar un sitio web

Lleva un sitio de referencia a código propio que se ve y se mueve igual, con textos, fotos
y marca del cliente. Se avanza por evidencia: capturas y medidas, no resúmenes.

## Verificación de arranque

1. Confirmar la URL de la referencia, el cliente y el framework (por defecto Astro 7).
2. Comprobar que Playwright responde: `npm ls playwright` y Chrome instalado
   (`channel: "chrome"`). Si falta, `npm i -D playwright` y detener solo lo que dependa.
3. Leer `references/lecciones-bristles.md` y `references/lecciones-cosapi.md`: lo que ya falló.
4. Ubicar `referencia/` y `guia/` del proyecto; si no hay `guia/arquitectura.md`, empezar en PLANEAR.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo completo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `PLANEAR` | «planea el sitio», «arquitectura», «flujos», sitio nuevo o rediseño | `references/protocolo-planear.md` |
| `EXTRAER` | «extrae», «analiza esta plantilla», «saca los estilos y animaciones» | `references/protocolo-extraer.md` |
| `CONSTRUIR` | «construye», «copia esta sección», «implementa la animación» | `references/protocolo-construir.md` |
| `VERIFICAR` | «compara con la referencia», «revisa», «¿se parece?» | `references/protocolo-verificar.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al escribir un efecto de movimiento | `references/animaciones-gsap.md` |
| Al estructurar el proyecto Astro | `references/astro-practicas.md` |
| Un efecto no sale a la primera | `references/playground.md` |
| Al pedir o integrar imágenes o video generados | `references/medios-generados.md` |

Scripts (sin argumentos muestran el uso): `scripts/capturar-secciones.mjs`,
`scripts/capturar-scroll.mjs`, `scripts/medir-secciones.mjs`, `scripts/arbol-seccion.mjs`,
`scripts/revisar-responsive.mjs` y `scripts/publicar-pages.sh`.

## Reglas de bloqueo

Detalle y ejemplos en `references/lecciones-bristles.md` y `references/lecciones-cosapi.md`.

- **B1** — No construir sin `referencia/` (capturas y medidas): los tokens solos no transmiten composición ni movimiento.
- **B2** — No declarar «listo» ni «igual» sin captura vista y, si hay alineación, medida con `getBoundingClientRect`.
- **B3** — Un cambio, una verificación: nada de acumular cambios y mirar después.
- **B4** — Los efectos con `pin`, scrub o entrada se verifican en inicio, mitad y final, no solo al final.
- **B5** — No copiar fotos, ilustraciones, textos ni marca de la referencia al resultado publicado.
- **B6** — Verificar 320, 365, 390, 820 y 1440 px recorriendo toda la página, `prefers-reduced-motion` y que nada se corte.
- **B7** — Sin `npm run build` y `npx astro check` en verde no se cierra un bloque.
- **B8** — El entregable visual para la persona es un HTML local autocontenido, nunca un artefacto de Claude.
- **B9** — No construir un sitio nuevo sin `guia/arquitectura.md` aprobada: tipo de sitio, secciones, medios, destinos y flujos.
- **B10** — Botones por rol (principal, secundario, enlace de texto); prohibido un mismo estilo para todo.
- **B11** — No decir «listo» con `revisar-responsive.mjs` en rojo ni sin mirar sus capturas y su lista «texto sobre imagen».
- **B12** — Ningún enlace o botón sin destino; lo que no existe se declara «pendiente» y se le dice a la persona.
- **B13** — Medios generados: encargo escrito, revisión pieza por pieza y aviso de ilustrativo.
- **B14** — Publicar solo si lo piden, con `publicar-pages.sh` o equivalente, y comprobar la URL en vivo.

## Cierre

Reportar corto: qué se verificó (capturas y medidas), qué quedó igual, qué difiere y qué
no se pudo verificar. Actualizar `estado.md` con qué se hizo, qué sigue y qué se necesita de
la persona. Añadir a las lecciones todo error nuevo y su corrección.
