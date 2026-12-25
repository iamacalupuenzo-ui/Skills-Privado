# Lecciones del caso Cosapi (sitio corporativo, referencia primes.com.au)

| Qué pasó | Regla |
|---|---|
| Se entregó una página libre en vez de replicar la referencia | EXTRAER y CONSTRUIR sobre capturas (B1) |
| «No está al píxel» pese a verse parecido | Medir cada sección contra la referencia y listar diferencias (B2) |
| Sección «Obras» con nombres y sin obras | Ficha por sección con su medio en PLANEAR (B9) |
| Verificado en 390, cortado en 365 | Cinco anchos con 320 y 365 (B6) |
| Sin desborde, pero blanco sobre acento (2,8:1) y sobre un aro blanco | Contraste y texto sobre formas (B11) |
| El mismo botón en todo, también en tarjetas | Roles de botón (B10) |
| Botones que «no llevan a nada» | Tabla de destinos (B12) |
| Se publicó un build sin `_astro` por lanzarlo desde otra carpeta | Publicar solo con el script (B14) |
| Las capturas salían de un servidor viejo en otro puerto | Confirmar el puerto que anuncia `astro dev` antes de medir |

Método útil: medir con `scripts/medir-secciones.mjs` referencia y propio al mismo ancho, y bajar
a la sección que difiere con `scripts/arbol-seccion.mjs`.
