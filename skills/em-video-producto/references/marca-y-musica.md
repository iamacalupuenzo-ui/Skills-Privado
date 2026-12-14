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

| Opción | Cuándo | Cómo |
|---|---|---|
| Pista propia animada (por defecto) | Videos de producto y de cliente | `node scripts/componer_musica_animada.mjs musica.wav <segundos> <graves-desde> <graves-hasta>` |
| Pista calma propia | Si Enzo pide algo más tranquilo | `node scripts/componer_musica.mjs musica.wav <segundos>` |
| Biblioteca CC0 | Si Enzo elige una pista | `E:\Recursos\Musica` (SoundKit y FreePD, con `LEEME.md` de licencias) |

- Sin graves en los primeros segundos: un zumbido de entrada molesta (los graves empiezan
  después de la entrada de la marca y terminan antes del cierre).
- Evitar Pixabay: no es CC0 y algunas pistas tienen Content ID (reclamos en YouTube o
  Meta). Incompetech exige crédito. No crear cuentas para conseguir música (B7).
- Masterizar a la duración exacta del video:

```bash
ffmpeg -i musica.wav -af "acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,alimiter=limit=0.4:level=disabled,loudnorm=I=-21:TP=-9:LRA=7" -ar 48000 -c:a aac -b:a 192k assets/audio/musica.m4a
```

- Revisión: `ffmpeg -i video.mp4 -af volumedetect -vn -f null -` → media cerca de −23 dB y
  pico bajo −9 dB. No se puede escuchar desde el agente: pedir a Enzo que lo escuche.
