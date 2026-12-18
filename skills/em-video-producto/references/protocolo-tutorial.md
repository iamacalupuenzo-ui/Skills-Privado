# Protocolo TUTORIAL: videos de guía paso a paso de una plataforma web (horizontal)

Videos para enseñar a usar una plataforma (estudiantes, docentes, personal): cada clic o
dato se señala, la voz explica y la música casi no se oye. Salió de la tanda 1 de la
Plataforma Virtual IESTP (2026-12-17/18: video 0 y E1 a E5, 2 a 5 min cada uno).

## Índice

1. En qué cambia respecto de RECORRIDO
2. Datos de partida y plantilla del proyecto
3. Guion de grabación, ensayo y toma
4. Voz
5. Montaje, video.json y armado
6. Revisar y entregar
7. Lo que falló en la tanda 1

## 1. En qué cambia respecto de RECORRIDO

| Pieza | RECORRIDO | TUTORIAL |
|---|---|---|
| Para qué | Mostrar un sitio (marca) | Enseñar una tarea (guía) |
| Grabación | `grabar_sitio.mjs` | `grabar_tutorial.mjs`: escribe, hace clic por texto, sube archivos, entra con cuentas |
| Composición | Marco con la marca de enke | Ventana de 1824 × 953 casi a pantalla completa, sin enke |
| Señalar | Puntero y acercamientos | Recuadro dorado numerado en cada botón o campo que nombra la voz, más acercamientos |
| Pasos | No | Píldora «Paso N» con el título de la escena; sale entera al final |
| Voz | No | Kokoro `ef_dora`, adelantada 0,5 s respecto de la acción |
| Música | Protagonista | Unos 23 dB bajo la voz, o sin música |

## 2. Datos de partida y plantilla del proyecto

Antes de grabar se necesita: el guion de cada video (columnas En pantalla, Acción y Voz),
las cuentas Demo en un archivo local fuera de git (tabla `usuario | nombre | clave | papel`)
y qué acciones **gastan datos** (enviar una solicitud o una tarea, aceptar una política,
cambiar una contraseña). Lo que gasta datos se graba **una sola vez**; si falla, se pide al
dueño de la plataforma que lo reponga.

Plantilla del proyecto (fija, para todas las tandas), por ejemplo `E:\Videos\<proyecto>\plantilla`:
`grabar_tutorial.mjs`, `voz_kokoro.mjs`, `armar_tutorial.mjs`, `composicion-tutorial.html`,
`validar_composicion.py`, `package.json` con `playwright-core`, la música propia
(`componer_musica.mjs`) y `assets/` con gsap, Public Sans (OFL), el emblema y la marca **del cliente**.
Deja un LEEME con las reglas del proyecto: los workers de otras tandas lo leen primero.

## 3. Guion de grabación, ensayo y toma

- Una `marca escena-N` al empezar cada escena; `clictexto`, `clicampo` o `resaltatexto` en
  todo lo que la voz nombra: el registro anota su caja y de ahí salen los recuadros.
- **Ensayo** (`… ensayo`): solo fotos, avisa lo que no encuentra. Revisa la foto antes de
  cualquier paso que gasta datos: el ensayo se detiene **antes** de pulsar Enviar o Aceptar.
- **Toma:** vista de 1424 × 744, `SALIDA_ANCHO=1824`. Contraseñas con `clave MS cuenta:USUARIO`
  (lee `$CUENTAS` en el momento) o `clave MS nueva`; nunca en el guion ni en el registro.
  `SESION_SALE` / `SESION_ENTRA` evitan repetir el ingreso; borra los `sesion*.json` al terminar.
- Después de una acción que gasta datos, `espera_texto` del resultado («Borrador», «Enviado
  para calificar»); si no aparece, se detiene y se avisa, sin repetir.
- Revisa cada toma con un mosaico (`fps=1/3,tile=4x6`).

## 4. Voz

`node voz_kokoro.mjs tomas/frases.txt assets/voz` (una frase por escena, `NN texto`). Kokoro
`ef_dora` es local y sin cuenta; Camila (es-PE) se descartó porque leía la «y» como «i
griega». Escucha cada frase y reescribe la que lea mal. La voz dice **lo que se ve en
pantalla**: si la plataforma cambia un texto, cambia la frase.

## 5. Montaje, video.json y armado

1. Recorta la carga inicial y lleva cada toma a 30 fps, GOP 15 y `setsar=1`:
   `ffmpeg -ss <inicio> -i toma.mp4 -vf "scale=1824:952,setsar=1" -r 30 -c:v libx264 -crf 16 -g 15 -pix_fmt yuv420p -an`.
   Varias tomas: `montar_toma.py` con `"fundido": 0`, y los tiempos de cada registro se pasan al
   video unido sumando el desfase de su tramo.
2. `video.json` (formato en la cabecera de `armar_tutorial.mjs`): pasos, resaltados (`caja`
   del registro), acercamientos y voz, en segundos de la toma montada. El `inicio` de cada
   frase va en la marca de la acción que nombra; `armar_tutorial.mjs` la adelanta 0,5 s sin
   pisar la anterior (`"adelanto_voz"` lo cambia).
3. `node armar_tutorial.mjs <carpeta-del-video> <carpeta-de-la-plantilla>`. Valida huecos y
   solapes de pasos, resaltados y voz. Escribe `video.json` **en UTF-8**; en Python,
   `open(..., encoding='utf-8')`. Si no, los títulos salen como «pol?tica».
4. Música: la pista propia recortada con `loudnorm=I=-30:TP=-9:LRA=7` y `data-volume` 0,3.

## 6. Revisar y entregar

- B10: `validar_composicion.py`, `npx hyperframes check` y `snapshot`.
- **Mosaico del MP4 final** (`fps=1/5,tile=6x6`) mirado entero: textos viejos de la
  plataforma, datos que confunden (una tarea «retrasada»), el nombre de una persona real y
  el recuadro que cae fuera de su elemento. Mira también **las transiciones**: una toma
  vieja puede asomarse unos segundos.
- `volumedetect`: la voz cerca de −19 a −23 dB y la música sola por debajo de −38 dB.
- Render `-q delivery -f 30`, con un número nuevo por ajuste (B9). Se copia como
  `<código> - <título>.mp4` a la carpeta de entrega solo después de revisarlo.

## 7. Lo que falló en la tanda 1

| Falla | Causa | Qué hacer |
|---|---|---|
| La toma de un envío no llegó a «Enviado» | El guion se saltó «Enviar tarea» (la actividad guarda borradores) | Conocer el flujo exacto antes de grabar; `espera_texto` del estado intermedio |
| La casilla «Acepto» no se marcó | Clic en el `input` con estilo propio | `clictexto` en la etiqueta y foto de ensayo antes de enviar |
| `espera_texto` se agotaba con el texto nuevo | El texto era un *placeholder* | Esperar un texto visible (la etiqueta o un enlace) |
| La plataforma cambió sus textos a mitad de tanda | Textos de idioma instalados después de grabar | Revisar cada entregado contra la pantalla actual y regrabar solo las tomas de lectura |
| La voz llegaba tarde | Frases puestas al final de la acción | Adelanto de 0,5 s en `armar_tutorial.mjs` |
| Barra de políticas sobre el ingreso | Aviso para visitantes sin sesión | Cerrarla antes del tramo útil o pedir que se quite |
