# Lo aprendido de la API de Framer

Se lee antes del primer `framer:exec` de la sesión. Complementa, no reemplaza, las guías
oficiales que trae el MCP: las instrucciones de `framer:open_project`, `framer:read_docs`
y `api.guides`. Aprendido en GEAMEDIC 2026 (2026-12-12).

## Índice

1. Sesión y documentación
2. Leer el árbol sin gastar
3. Editar: patch, insert y réplicas
4. Páginas, inicio y enlaces
5. Textos e idiomas
6. Componentes de código
7. Capturas
8. Funciones que el plan o el MCP no permiten

## 1. Sesión y documentación

- `framer:open_project` devuelve una sesión (`nG7hXP`, por ejemplo). Si caduca, volver a
  abrir el proyecto; no reintentar el `exec`.
- Las guías oficiales se leen con `framer:read_docs` por ruta. Rutas útiles:
  `references/script/tree-api/part-1.md`, `references/script/node-properties/part-1.md`,
  `references/project/replicas/part-1.md`, `references/project/localization/part-1.md`,
  `references/project/rich-text/part-1.md`, `references/project/links/part-1.md`,
  `references/project/hosting/part-1.md`, `skills/code-components.md`.
  Leer solo la que pide el paso, y una sola vez por sesión.
- Cada `exec` lleva un comentario `// @step <qué hace>` al inicio y devuelve solo lo
  necesario (ids y conteos, no nodos serializados enteros).

## 2. Leer el árbol sin gastar

- `tree.getNodesOfTypes("WebPageNode")` lista páginas con `path`. Contarlas antes y
  después de cualquier cambio estructural.
- `tree.walk(id)` recorre; `tree.get(id)` trae el nodo; `tree.getInnerText(id)` el texto.
- Filtrar en el script y devolver una línea por nodo (`id|nombre|tipo|ancho`).
- `tree.serialize` y las capturas son lo más caro: usarlos solo sobre la sección en curso.

## 3. Editar: patch, insert y réplicas

- `tree.patch(id, {...})` cambia propiedades; `tree.insert(tipo, clave, {parent, ...})`
  crea nodos y devuelve el nodo (usar `.id`).
- `tree.move`, `tree.get`, `tree.changeHomePage` y similares exigen un id en texto o un
  nodo con `id`. Pasar `undefined` rompe el script **después** de aplicar lo anterior:
  validar ids antes de editar, porque «Updates may have partially applied».
- **Réplicas** (tablet, celular): el id de un nodo en una réplica es el prefijo del punto
  de corte más el id del nodo original (`spDf4kAMg` + `abc` → nodo en tablet). Un cambio
  en el original se hereda; para cambiar solo un tamaño, parchear el id con prefijo.
- `tree.createVariant(id, clave, {gesture: null | "hover" | "pressed", ...})` crea puntos
  de corte o variantes; `gesture` solo acepta esos valores.
- **Ocultar** con `{visible: false}` en lugar de `tree.remove`. Quitar una página borra
  también las que cuelgan de su ruta (`/home` arrastró `/home/en` y sus hijas).
- En páginas con posiciones absolutas, cambiar una altura mueve lo anclado abajo o al
  centro: comparar con el sitio publicado.

## 4. Páginas, inicio y enlaces

- `tree.changeHomePage({newPage: "<id>"})` recibe un objeto, no el id suelto.
- Los enlaces apuntan a la **página**, no a la ruta: al cambiar el inicio hay que corregir
  los enlaces que iban a la página anterior (en GEAMEDIC fueron 124).
- El plan sin redirecciones deja en 404 las rutas que desaparecen; anotarlas.

## 5. Textos e idiomas

- Texto enriquecido: `RichTextNode` → bloques → `TextRun`. Cambiar el texto en cada
  `TextRun` con `tree.patch(run.id, {text})`. Para cambiar todo el texto,
  `tree.replaceText` cuando existe.
- Los textos dentro de componentes viven en `$control__<nombre>` de la instancia.
- Traducción: `tree.patch(id, {translations: {en: {text: "..."}}})` en cada texto, y
  `localeConfig: {en: "include"}` en la página traducida (las demás en `"fallback"`).
- Al traducir, los fragmentos en negrita del original pueden salir más pequeños en
  inglés: revisar los `TextRun` y ponerles `bold: false` si no debían serlo
  (en GEAMEDIC fueron 69).
- El editor puede mostrar «Locale limit exceeded (1/0)»: el plan no incluye otro idioma
  al publicar. Avisar antes de prometer el sitio traducido.

## 6. Componentes de código

- Se crean con `api.files.create` / `api.files.write` (archivos `.tsx`) y se insertan como
  `ComponentInstanceNode` con `component: "codeFile/<id>:default"`.
- Las propiedades se configuran con `$control__<prop>`. No nombrar una propiedad `height`
  ni `width`: chocan con el tamaño del nodo (se usó `photoHeight`).
- Un archivo que no exporta un componente por defecto da «did not export a code component».
- Probarlos fuera de Framer con un HTML local antes de insertarlos si tienen lógica
  (carruseles, arrastre, diálogos).

## 7. Capturas

- `tree.screenshot(id)` sobre la sección, no la página entera. Esperar 2–4 s después de
  editar (`await new Promise(r => setTimeout(r, 3000))`) para que cargue.
- Una captura por tamaño (escritorio, tablet, celular) al final del cambio, no en cada paso.

## 8. Funciones que el plan o el MCP no permiten

| Función | Respuesta | Qué hacer |
|---|---|---|
| Ramas (`createBranch`) | «Branching is not included in this project's plan» | Trabajar en páginas en borrador |
| Historial (`tree.history.*`) | Requiere el experimento `agentVersionHistory` | No se puede restaurar por el MCP: ocultar antes de borrar |
| `api.project.get` | Requiere `agentLiveSiteSettings` | Leer ajustes desde el editor |
| `api.videos.sheet` | Requiere `agentVideoVision` | Revisar videos fuera de Framer |
| Staging | Desactivado en el plan | Publicar va directo a producción |
