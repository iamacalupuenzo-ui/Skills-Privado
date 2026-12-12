# Música

Se lee en el paso 5 del protocolo.

## Qué se usa

Por defecto, la pista propia de `scripts/componer_musica.mjs`: piano y fondo ambiental
sobre Cmaj9–Am9–Fmaj7–Gadd9 a 72 BPM, con entrada y salida en fundido. No tiene derechos
de terceros ni requiere cuentas.

```bash
node scripts/componer_musica.mjs musica.wav 67
ffmpeg -i musica.wav -af loudnorm=I=-20:TP=-2 -c:a aac -b:a 192k assets/audio/musica.m4a
```

La duración debe ser la del video. En la composición:
`<audio id="musica" class="clip" data-start="0" data-duration="67" data-volume="0.9" data-fade-out="3">`.

## Alternativas

| Fuente | Condición |
|---|---|
| Catálogo de HeyGen (skill `media-use`) | Exige iniciar sesión en HeyGen; preguntar a Enzo antes de crear o usar una cuenta |
| Pista que entregue el cliente o Enzo | Confirmar que tiene licencia para uso comercial |
| Bibliotecas libres (Pixabay, YouTube Audio Library) | Descarga manual de Enzo; revisar la licencia de cada pista |

## Revisión

No se puede escuchar desde el agente. Medir con
`ffmpeg -i video.mp4 -af volumedetect -vn -f null -` (media cerca de −22 dB, pico bajo −10 dB)
y pedir a Enzo que lo escuche antes de enviarlo.
