# Protocolo AJUSTAR: cambios sobre un video existente

1. Leer el `index.html` del proyecto, ubicar el último MP4 y el formato (web horizontal o
   teléfono vertical).
2. Clasificar cada pedido:
   - **Estilo** (tamaños, animación, barra, marca, música): editar la composición según
     `estilo-web.md` o `estilo-telefono.md` y `marca-y-musica.md`. Si el pedido contradice
     un criterio, aplicarlo y proponer actualizar el criterio con el constructor de skills.
   - **Montaje** (velocidad, cortes, pausas): editar `montaje.json`, volver a correr
     `montar_toma.py` e `insertar_toques.py` y mover los tiempos de la composición.
   - **Toma nueva** (otra pantalla, la app cambió): grabar según `grabacion-web.md` o
     `grabacion-telefono.md` y reemplazar la capa.
3. Respaldar el `index.html` (`versiones/index-vN.html`) antes de un cambio amplio: Enzo
   compara versiones y a veces se queda con una anterior.
4. `validar_composicion.py`, `check` y `snapshot` en los instantes afectados; mirar un
   recorte ampliado si el cambio es pequeño (por ejemplo, la barra de estado).
5. Renderizar con el número siguiente (`-v2`, `-v3`), en segundo plano, sin pisar el anterior (B9).
6. Entregar qué cambió y la ruta del MP4 nuevo.
