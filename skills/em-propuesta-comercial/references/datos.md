# Datos de `propuesta.json`

Parte de `examples/propuesta-panaderia.json` (cliente ficticio). Las rutas de imágenes son
relativas al JSON. `**texto**` sale en negrita.

## Campos

| Campo | Contenido |
|---|---|
| `numero`, `version` | `"001"` y 1, 2, 3… |
| `fecha` | `AAAA-MM-DD` |
| `cliente` | `nombre` y, opcional, `logo` |
| `investigacion` | `web`, `terminos`, `revisado` (no sale en el PDF) |
| `portada` | `titulo`, `subtitulo`; opcionales `foto` y `foto_posicion` |
| `propuesta` | `titulo`, `intro`, `bloques` |
| `alcance` | `intro`, `bloques`, `no_incluye` (lista) |
| `etapas` | `intro`, `lista` (`nombre`, `actividad`, `resultado`), `plazo`, `necesitamos` |
| `inversion` | `total`, `fuente_precio`, `conceptos` (textos), `bloques` opcional |
| `condiciones` | `ajustes` (número); opcionales `cuentas`, `propiedad`, `bloques`, `feriados_extra` |
| `anterior` | desde la versión 2: `total` y `cambios` |
| `aprobacion` | solo al firmar: `monto`, `fecha` |

Sin `foto`, la portada usa los ojitos de enke. Sin `logo`, sale el nombre del cliente. Las
fotos deben ser del cliente o con licencia para usarlas.

## Bloques

Cada bloque lleva `titulo` y una de estas claves:

- `texto`: un párrafo.
- `lista`: viñetas en una columna.
- `columnas`: lista en dos columnas.
- `pasos`: hasta cuatro `{ "nombre", "texto" }`.
- `imagen` (con `pie` opcional): un boceto de la solución.

Si una página se desborda, el generador lo dice: acorta el texto, no achiques la letra.
