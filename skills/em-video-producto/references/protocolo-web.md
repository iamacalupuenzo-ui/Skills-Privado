# Protocolo WEB: video de antes y después de un sitio (horizontal)

## Índice

1. Datos de partida
2. Capturar el «antes»
3. Capturar el «ahora»
4. Componer
5. Música
6. Revisar
7. Render y entrega

## 1. Datos de partida

Reunir, sin preguntar lo que ya esté en la conversación:

- URL publicada (el «antes») y dónde vive la versión nueva (vista previa, staging).
- Qué mostrar: secciones que más cambiaron, traducción, páginas nuevas.
- Logo del cliente (PNG), color de marca, fuente (woff2) y dominio para la barra del navegador.
- Los ojitos de enke (`E:\Empresa\Logos`) para la entrada «ee │ cliente» y el cierre.
- Carpeta del proyecto: la que indique el encargo o, por defecto, `E:\Videos\<CLIENTE>\antes-despues` con `assets/` y `tomas/` (B18).

Crear el proyecto con `npx hyperframes init` (skill `hyperframes-cli`) y copiar
`templates/composicion-web.html` como `index.html`. Copiar `gsap.min.js` a `assets/`.

## 2. Capturar el «antes»

Guía del paso (ver SKILL.md): `references/grabacion-web.md`, secciones 1 y 2. Si la versión nueva ya se publicó y no
hay copia del sitio antiguo, detenerse y avisar (B2).

## 3. Capturar el «ahora»

Guía del paso (ver SKILL.md): `references/grabacion-web.md`, secciones 3 a 5. Pedir a Enzo la pestaña visible antes de
la primera toma (B3). Revisar cada toma con un mosaico de cuadros
(`ffmpeg -i toma.mp4 -vf "fps=1,scale=380:-1,tile=4x2" -frames:v 1 mosaico.png`) antes de usarla.

## 4. Componer

Guía del paso (ver SKILL.md): `references/estilo-web.md` y `references/marca-y-musica.md`. Reemplazar los marcadores de la plantilla,
agregar un bloque por sección (capa, título y tramo de la línea de tiempo) y seguir el
skill `hyperframes` para el contrato de render. Los textos con clase `palabras` se dividen
solos en palabras.

## 5. Música

Guía del paso (ver SKILL.md): `references/marca-y-musica.md`.

## 6. Revisar

```bash
python scripts/validar_composicion.py index.html
npx hyperframes check --json
npx hyperframes snapshot --at 1.6,4.4,11.3,<cierre> --json
```

Mirar los cuadros: textos legibles y pequeños, el barrido muestra ambas versiones, el
cursor pulsa en el lugar correcto y el cierre tiene solo los logos. Con `DO_NOT_TRACK=1`.

## 7. Render y entrega

```bash
npx hyperframes render -q delivery -f 30 -o "../<CLIENTE>-antes-y-ahora-v1.mp4"
```

Comprobar con `ffprobe` duración, pista de audio y tamaño, y medir el volumen. Entregar
la ruta del MP4, qué muestra y qué falta revisar (audio, contenido sensible).
