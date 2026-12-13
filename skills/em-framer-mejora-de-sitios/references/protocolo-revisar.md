# Protocolo REVISAR: diagnóstico del sitio

1. Abrir el proyecto con `framer:open_project` y contar las páginas (`WebPageNode`).
2. Revisar por página, sin capturas al inicio: header y footer, stacks y alturas fijas,
   elementos que se salen del ancho, textos encimados en celular, textos de plantilla,
   erratas, enlaces rotos, idiomas, título y descripción para Google, texto alternativo.
3. Comparar con el sitio publicado cuando haya dudas (Playwright o el navegador).
4. Escribir o actualizar la lista de trabajo desde `templates/lista-de-trabajo.md`, en el
   repositorio del sitio. Separar lo que ya estaba mal publicado de lo que causó un cambio.
5. Validar con `scripts/validar_lista.py` y presentar a Enzo las prioridades, sin editar.
