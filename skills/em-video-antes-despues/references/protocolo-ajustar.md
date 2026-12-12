# Protocolo AJUSTAR: cambios sobre un video existente

1. Leer el `index.html` del proyecto y ubicar la versión anterior del MP4.
2. Clasificar cada pedido:
   - **Estilo** (tamaños, animación, cierre, música): editar la composición siguiendo
     `references/criterios-de-estilo.md`. Si el pedido contradice un criterio, aplicarlo
     y proponer actualizar el criterio con el constructor de skills.
   - **Toma nueva** (otra sección, otro idioma): grabar según `references/grabacion.md`
     y reemplazar la capa; volver a sincronizar el cursor.
3. Correr `scripts/validar_composicion.py`, `check` y `snapshot` solo en los instantes
   afectados.
4. Renderizar con un nombre nuevo (`-v2`, `-v3`) para no pisar la versión anterior.
5. Entregar qué cambió y la ruta del MP4 nuevo.
