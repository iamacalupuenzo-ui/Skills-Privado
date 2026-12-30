# Proceso común

1. **Tema y fuentes.** Reunir noticias, fotos y datos; anotar la fuente de cada dato.
2. **Guion o storyboard.** Frases cortas por escena, con duración. Esperar el OK de Enzo.
3. **Voz** (si la ficha lleva voz). Generar varias tomas y revisar en el texto ñ, tildes y comas. Publicar las
   muestras donde Enzo pueda escucharlas si está fuera de la computadora.
4. **Imagen.** Según la ficha. Antes de un render largo, sacar fotogramas de cada escena y
   un aproximado del tiempo.
5. **Montaje.** Intro fija, textos, subtítulos y mezcla. Mantener los fotogramas en bruto:
   un cambio de texto se rehace sin volver a renderizar.
6. **Revisión.** Ver una hoja de fotogramas (encimes, zonas tapadas por la red, errores de
   texto) y correr el validador.
7. **Entrega.** Video, `guion.md` y `nota.md` (plantilla en `templates/nota.md`; ejemplo en
   `examples/nota-talara.md`). Los puntos de mejora se corrigen de uno en uno.

## Medidas comunes

- 9:16; 720x1280 para iterar, 1080x1920 si Enzo pide calidad final. 30 fps.
- Nada importante en el 14 % superior ni en el 22 % inferior (lo tapa la red).
- Audio final cerca de -15 LUFS (`loudnorm=I=-14:TP=-1.5:LRA=11`).
