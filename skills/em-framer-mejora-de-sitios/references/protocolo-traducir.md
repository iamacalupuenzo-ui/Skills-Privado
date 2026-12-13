# Protocolo TRADUCIR: otro idioma

1. Confirmar los idiomas con Enzo y revisar si el plan de Framer permite publicarlos
   («Locale limit exceeded» = no).
2. Juntar los textos de la página (textos sueltos y `$control__` de componentes) en un
   diccionario `original → traducción`. Mantener términos del rubro consistentes y
   listarlos para que el cliente los valide.
3. Aplicar con `translations` y poner `localeConfig: include` en la página.
4. Revisar negritas que se achican (`bold: false`), cortes de línea y títulos de dos colores.
5. Si se perdieron páginas antiguas en otro idioma, buscar sus textos en el respaldo del
   repositorio antes de traducir de cero.
6. Actualizar la lista de trabajo con la página traducida y los términos por validar.
