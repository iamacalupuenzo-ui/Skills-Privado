# Grabación del sitio en el computador

Se lee en los pasos 2 y 3 del protocolo. Resume lo que funcionó y lo que falló al
grabar GEAMEDIC (Chrome del usuario) e Ivendario (Chrome sin interfaz) en Windows.

## Índice

1. Qué se graba y con qué
2. El «antes»: sitio publicado
3. El «ahora»: versión nueva en el Chrome del usuario
4. Pasos de grabar_ventana.ps1
5. Sincronizar el clic con el video
6. Lo que no funciona
7. Sin pantalla: grabar_sitio.mjs

## 1. Qué se graba y con qué

| Toma | Herramienta | Resultado |
|---|---|---|
| Página antigua completa | `scripts/fotografiar_sitio.mjs` (Playwright con el Chrome instalado) | Tramos `antes-NN-Y.png` |
| Página nueva completa | `scripts/grabar_ventana.ps1` con `paso` | Tramos `ahora-NN-Y.png` |
| Animaciones, menú, cambio de idioma | `scripts/grabar_ventana.ps1` con `graba` | `NOMBRE.mp4` a 60 fps |
| Sitio publicado, recorrido o animaciones | `scripts/grabar_sitio.mjs` (sin interfaz, sección 7) | `NOMBRE.mp4` a 60 fps y registro |
| Página larga en una imagen | `scripts/unir_tramos.mjs` | `antes.jpg`, `ahora.jpg` |

Las dos versiones deben tener **el mismo ancho de vista** (en GEAMEDIC, 1904 × 910) para
que el barrido compare lo mismo. `fotografiar_sitio.mjs` recibe ancho y alto.

## 2. El «antes»: sitio publicado

Se fotografía **antes de publicar** la versión nueva; después ya no existe. Si ya se
publicó, buscar una copia (respaldo del cliente, archive.org) o avisar a Enzo.

```bash
node scripts/fotografiar_sitio.mjs https://sitio.com tomas 1904 910 antes
node scripts/unir_tramos.mjs tomas antes assets/antes.jpg 77   # 77 = alto del menú fijo
```

El último argumento recorta el menú fijo de cada tramo, salvo el primero, para que no se
repita en la imagen larga. Medirlo en el primer tramo.

## 3. El «ahora»: versión nueva en el Chrome del usuario

La versión nueva suele estar en borrador (vista previa de Framer, staging), con la sesión
del usuario. Por eso se graba **su** Chrome, no un navegador automatizado. Si la versión
nueva ya tiene una URL pública, usar la sección 7: no ocupa la pantalla de Enzo.

1. Pedir a Enzo que deje **visible la pestaña** de la vista previa y no use el mouse
   mientras dura la toma (unos segundos por toma). Anunciar que Chrome pasará al frente.
2. Pasar a `-Titulo` un texto único del título de la pestaña (por ejemplo «GEAMEDIC 2026»).
3. El script se detiene solo si la pestaña cambia o el usuario activa otra ventana, y al
   final devuelve el foco a la ventana que estaba activa.

## 4. Pasos de grabar_ventana.ps1

Coordenadas relativas a la página (0,0 = esquina superior izquierda de la vista).

| Paso | Hace |
|---|---|
| `pct N` | Salta al N % del alto. Solo para posicionar antes de grabar |
| `rueda N` | Desplaza N px con la rueda, suave. Para grabar desplazamientos |
| `ir X Y` / `desliza X0 Y0 X1 Y1` / `clic` | Puntero y clic reales |
| `espera MS` | Pausa |
| `foto NOMBRE` | Captura de la vista |
| `graba NOMBRE SEG` | Empieza a grabar y sigue con los pasos siguientes |
| `fin` | Espera a que termine la grabación |
| `paso PREFIJO MS` | Toda la página por tramos, con MS de espera para que carguen las animaciones |

Ejemplo: cambio de idioma en la portada.

```powershell
powershell -File scripts/grabar_ventana.ps1 -Titulo "GEAMEDIC 2026" -Salida tomas `
  -Pasos "pct 0;espera 1500;graba vivo 8;espera 2600;ir 1371 38;clic;ir 1850 600;fin"
```

## 5. Sincronizar el clic con el video

1. Ubicar el cuadro del cambio con detección de escena sobre la zona que cambia:
   `ffmpeg -i vivo.mp4 -vf "crop=500:70:1000:0,select='gt(scene,0.03)',showinfo" -f null -`
2. Recodificar a 30 fps con GOP corto para que HyperFrames pueda saltar dentro del video:
   `ffmpeg -i vivo.mp4 -r 30 -c:v libx264 -crf 16 -g 15 -pix_fmt yuv420p assets/vivo.mp4`
3. Extraer el primer cuadro usado como `vivo-0.jpg` (imagen bajo el video).
4. Ajustar `data-start` y `data-media-start` para que el instante del cambio caiga justo
   después del pulso del cursor (`pulsa(t)`), unos 0,2 s.

## 6. Lo que no funciona
7. Sin pantalla: grabar_sitio.mjs

- **Chrome en segundo plano** (con `grabar_ventana.ps1`): deja de repintar y la toma sale congelada. Siempre al frente.
- **Chrome en modo `--app`**: no expone la página desplazable a UI Automation y el script
  no la encuentra. Tampoco sirve si hay dos ventanas con el mismo título: toma la primera.
- **`SetScrollPercent` mientras se graba**: salta de golpe. Usar `rueda`.
- **Captura por `gfxcapture`**: no entrega cuadros. Usar `ddagrab` (lo hace el script).
- **Clics por coordenadas en otras apps en segundo plano**: no llegan. El script activa Chrome.
- **Pantalla con escala distinta de 100 %**: revisar la línea `vista:` que imprime el script;
  si el tamaño no coincide con lo esperado, ajustar las coordenadas.

## 7. Sin pantalla: grabar_sitio.mjs

Chrome sin interfaz (Playwright) con captura por CDP (`Page.startScreencast`): el sitio
anima aunque nadie lo mire, no abre ventanas ni mueve el mouse de Enzo, y entrega ~50 fps
reales que el script vuelve 60 fps constantes. Lo prefiere Enzo cuando el sitio está publicado.

- Copiarlo a la carpeta del proyecto con `npm i playwright-core`; guion y pasos en su cabecera.
- Oculta el sello «Made in Framer», la barra de edición de Framer y la barra de desplazamiento,
  y dibuja el cursor dentro de la página (pulsa a 0,82 al hacer clic): no hace falta
  sincronizarlo después. Decirle a Enzo que el sello se ocultó solo en la grabación.
- Vista por defecto 1424 × 744 con nitidez 1,5×; salida de 1520 px de ancho.
- `rueda` tarda cerca del doble de lo indicado; el registro trae los tiempos reales.
- Las pausas estáticas al final (`espera`) se conservan con su duración real en el MP4 (el último cuadro no se recorta a 0,5 s cuando la página deja de repintar).
- En sitios con `ScrollTrigger` fijado (`pin: true`), si una pestaña arriba cambia el alto de la página sin refrescar `ScrollTrigger`, volver a la pestaña original antes de bajar y terminar `rueda` justo en el `start` del anclaje para evitar rebotes.
- Si `iratexto` busca una palabra que también existe en el menú superior, usará la primera coincidencia (fuera de vista): medir con Playwright y usar `ir X Y`.
- Para algo con tiempo propio (carrusel, contador), medir su ciclo antes con un script corto
  de Playwright y esperar un ciclo completo.
- Al revisar tiras con `ffmpeg` y `tile`, usar alto par en `scale` (por ejemplo `scale=480:250`) para evitar desalineaciones en la grilla.
