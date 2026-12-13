---
name: em-framer-mejora-de-sitios
description: >
  Mejora sitios web hechos en Framer a través de su MCP: diagnostica el sitio y arma la
  lista de trabajo, edita una sección a la vez en borrador, traduce a otro idioma y publica
  solo cuando se pide. Guarda lo aprendido de la API (réplicas, textos, idiomas, componentes
  de código, límites del plan) y los criterios de diseño aprobados. Usar cuando pidan
  "revisa el sitio de Framer", "mejora esta sección en Framer", "traduce la página al
  inglés", "corrige el header en todas las páginas" o "publica el sitio". No graba el video
  de antes y después (usa em-video-antes-despues).
metadata:
  version: "1.0.0"
---

# Mejora de sitios en Framer

Lleva un sitio de Framer de lo publicado a una versión mejorada sin romper lo que ya
funciona: una sección a la vez, en borrador, con la lista de trabajo al día y sin publicar
hasta que Enzo lo pida.

## Verificación de arranque

1. `framer:open_project` abre el proyecto y devuelve una sesión; si falla, pedir a Enzo
   que autorice el MCP (`https://mcp.framer.com/mcp`) y detener la edición.
2. Leer las instrucciones que devuelve `open_project`: son la guía oficial del MCP.
3. Ubicar la lista de trabajo del sitio en su repositorio; si no existe, empezar en REVISAR.
4. Contar las páginas (`WebPageNode`) y anotar el número.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `REVISAR` | «revisa el sitio», «qué le falta», sin lista de trabajo | `references/protocolo-revisar.md` |
| `EDITAR` | «mejora esta sección», «corrige», «agrega», «cambia el header» | `references/protocolo-editar.md` |
| `TRADUCIR` | «tradúcelo al inglés», «activa otro idioma» | `references/protocolo-traducir.md` |
| `PUBLICAR` | «publica», «sube los cambios al sitio» | `references/protocolo-publicar.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Antes del primer `framer:exec` de la sesión | `references/api-aprendida.md` |
| Antes de editar o proponer una sección | `references/criterios-de-diseno.md` |
| Al planificar cambios en varias páginas | `references/consumo-de-tokens.md` |
| Ante un atajo dudoso | `references/reglas.md` |

Plantilla en `templates/lista-de-trabajo.md`; ejemplo en `examples/lista-de-trabajo-geamedic.md`.

## Validación

```bash
python scripts/validar_lista.py <lista-de-trabajo.md>
```

En Windows, `py -3`. Pruebas: `py -3 -m unittest discover -s tests`.

## Reglas de bloqueo

Detalle en `references/reglas.md`.

- **B1** — No publicar sin pedido explícito: no hay staging y sale todo lo hecho.
- **B2** — Ocultar antes de borrar; quitar una página arrastra sus subpáginas y el MCP no restaura.
- **B3** — Contar páginas antes y después de cada cambio estructural.
- **B4** — Una página por `exec`; avisar antes de una tarea de gasto alto.
- **B5** — Rediseñar solo lo acordado; lo demás se propone.
- **B6** — Lo nuevo se prueba en páginas en borrador; el plan no tiene ramas.
- **B7** — Capturas de la sección cambiada, al final, una por tamaño.
- **B8** — Fotos de personas o niños y testimonios necesitan autorización antes de publicar.
- **B9** — Cada cambio queda en la lista de trabajo con su fecha.
- **B10** — Revisar el límite de idiomas del plan antes de prometer el sitio traducido.

## Cierre

Qué se cambió y en qué página, captura revisada, páginas contadas, lista de trabajo
actualizada y validada, y qué necesita aprobar Enzo. Nada publicado salvo pedido.
