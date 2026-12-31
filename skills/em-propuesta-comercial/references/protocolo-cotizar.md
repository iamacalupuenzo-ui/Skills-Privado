# Modo COTIZAR

1. **Pedido.** Anota qué pide el cliente, con sus palabras. Pregunta solo lo que cambie el
   alcance o el precio.
2. **Leer al cliente (B1).** Abre su web y sus términos. Anota qué tiene (plataforma,
   carrito, pasarela), qué falta y qué condiciones suyas afectan la propuesta. Si no publica
   términos, escríbelo así en `investigacion.terminos`.
3. **Alcance.** Lista lo que entra, lo que no entra, las etapas, el plazo, lo que se necesita
   del cliente, las rondas de ajustes y los días de soporte.
4. **Precio (B2).** Busca en `references/tarifas.md`. Si no hay una tarifa que aplique, muestra
   el alcance a Enzo y pide el total. Anota su respuesta en `inversion.fuente_precio`.
5. **Datos.** Arma `propuesta.json` en la carpeta del cliente (`references/datos.md`).
   Numera: el siguiente número de tres dígitos sin usar en la carpeta de propuestas.
6. **Generar.**

   ```bash
   py -3 scripts/validar_propuesta.py <carpeta>/propuesta.json
   py -3 scripts/generar_propuesta.py <carpeta>/propuesta.json --contacto <contacto.json> --salida <carpeta>
   ```

7. **Revisar (B7).** Abre las seis imágenes de `revision-NNN/`. Mira logos, cortes de línea,
   textos que se montan y páginas demasiado vacías. Corrige el JSON y repite con `--reemplazar`
   mientras no se haya enviado.
8. **Entregar (B8).** Ruta del PDF y mensaje de `references/mensajes.md`.
