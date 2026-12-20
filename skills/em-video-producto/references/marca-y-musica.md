# Marca y música

Se lee al componer la entrada y el cierre y al poner la música, en los dos formatos.

## Marca de enke

Los logos están en `E:\Empresa\Logos` (en otro equipo, preguntar la ruta). Decisiones de
Enzo (2026-12-12 y 2026-12-13):

| Pieza | Web (cliente) | Teléfono |
|---|---|---|
| Entrada | Lockup «ee │ logo del cliente» | Solo los ojitos «ee», ~128 px de ancho, centrados |
| Cierre | Logo del cliente y luego solo los ojitos | Solo los ojitos |
| Prohibido | Frases como «Tu sitio web, antes y ahora», corchetes, palabra «enke» | La palabra «enke» bajo los ojitos (se ve grande y sobra) |

Los ojitos suben desde una máscara con `expo.out` (0,8–0,9 s); a Enzo le gusta esta entrada.
Videos de otra empresa (por ejemplo, Comsatel) no se publican como de enke sin que Enzo lo diga.

## Música

El estilo musical **no es fijo**: depende del tipo de video y de lo que pida el encargo.
Si el encargo no especifica género, aplica el valor por defecto de cada modo:

- **`WEB`, `RECORRIDO` y `TELÉFONO`:** pista propia animada (`componer_musica_animada.mjs`).
- **`TUTORIAL`:** pista calma muy baja bajo la voz (`componer_musica.mjs`, `loudnorm=I=-30` y `data-volume` 0,3 según `protocolo-tutorial.md`; no cambiar).

| Opción | Cuándo | Cómo |
|---|---|---|
| Pista propia animada (100 BPM) | Por defecto en `WEB`, `RECORRIDO` y `TELÉFONO` | `node scripts/componer_musica_animada.mjs musica.wav <segundos> <graves-desde> <graves-hasta>` |
| Pista propia dembow / reggaetón (92 BPM) | Marcas urbanas, barberías o cuando el encargo pida dembow/reggaetón | `node scripts/componer_musica_dembow.mjs musica.wav <segundos> <graves-desde> <graves-hasta>` |
| Pista calma propia | Por defecto en `TUTORIAL` (bajo la voz) o si el encargo pide algo tranquilo | `node scripts/componer_musica.mjs musica.wav <segundos>` |
| Otro estilo propio o biblioteca CC0 | Si el encargo pide otro género (lo-fi, acústico, etc.) o elige pista CC0 | Generar pista propia sin derechos o elegir de `E:\Recursos\Musica` (SoundKit y FreePD, con `LEEME.md`) |
| Pista aportada por el encargo | Si Enzo entrega un archivo concreto (por ejemplo, desde `E:\Recursos\Musica y Videos\`) | Copiar/convertir a `assets/audio/` con `-vn` y `loudnorm=I=-21:TP=-9:LRA=7`; avisar al cierre sobre derechos si es comercial |

- Nunca usar canciones comerciales por iniciativa propia ni crear cuentas para conseguir música (B7). Si Enzo entrega una pista externa, usarla localmente en `assets/audio/` (V5) y recordar verificar permisos si el video saldrá de uso interno.
- **Entrada diferida (sin música en la entrada de marca):** si el encargo pide que la música empiece recién cuando aparece el sitio (por ejemplo en `t = 3 s`), recortar el audio a `<duración_total - 3>` s con un fundido corto de entrada (`afade=t=in:st=0:d=0.4`) y poner en la composición `data-start="3" data-duration="<duración_total - 3>" data-fade-out="3"` (sin duplicar el fundido de salida en FFmpeg).
- Sin graves en los primeros segundos (cuando la pista propia arranca en `0 s`): un zumbido de entrada molesta (los graves empiezan
  después de la entrada de la marca y terminan antes del cierre).
- Evitar Pixabay: no es CC0 y algunas pistas tienen Content ID (reclamos en YouTube o
  Meta). Incompetech exige crédito.
- Masterizar a la duración exacta del video (para `WEB`, `RECORRIDO` y `TELÉFONO`; en `TUTORIAL` usar el nivel bajo de `protocolo-tutorial.md`):

```bash
ffmpeg -i musica.wav -af "acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,alimiter=limit=0.4:level=disabled,loudnorm=I=-21:TP=-9:LRA=7" -ar 48000 -c:a aac -b:a 192k assets/audio/musica.m4a
```

- Revisión: `ffmpeg -i video.mp4 -af volumedetect -vn -f null -` → media cerca de −23 dB y
  pico bajo −9 dB. No se puede escuchar desde el agente: pedir a Enzo que lo escuche.
