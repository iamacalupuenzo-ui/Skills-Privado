# Protocolo RECORRIDO: el home de un sitio de arriba abajo (horizontal)

Variante del modo WEB cuando no hay «antes»: se muestra un sitio ya publicado, con sus
animaciones, hovers y clics, en una sola toma continua. Salió del video de Ivendario
(2026-12-17, 70,5 s).

## Índice

1. En qué cambia respecto de WEB
2. Datos de partida
3. Ensayo
4. Toma
5. Montaje
6. Componer, revisar y entregar

## 1. En qué cambia respecto de WEB

| Pieza | WEB (antes y después) | RECORRIDO |
|---|---|---|
| Captura | Fotos por tramos + barrido | Una toma continua en video |
| Grabación | `grabar_ventana.ps1`, Chrome de Enzo al frente | `grabar_sitio.mjs`, Chrome sin interfaz, en segundo plano |
| Selector Antes/Ahora y B2 | Sí | No aplican |
| Cursor | SVG en la composición | SVG dibujado dentro de la página: queda sincronizado solo |
| Plantilla | `composicion-web.html` | `composicion-recorrido.html` |

Se usa `grabar_sitio.mjs` siempre que el sitio esté publicado (o tenga una URL pública
de prueba). A Enzo no le gusta que le abran ventanas mientras trabaja: no se le pide la
pestaña ni dejar el mouse, y B1 no aplica.

## 2. Datos de partida

URL publicada, secciones en orden (y cuáles están ocultas o no deben salir), animaciones
y hovers que hay que mostrar, logo del cliente, colores, fuente y cifras sin confirmar.
Las cifras sin confirmar pasan de largo: sin pausa ni acercamiento.

Copiar `scripts/grabar_sitio.mjs` a la carpeta del proyecto y correr `npm i playwright-core`
allí (el script busca el paquete junto a sí mismo). Comprobar el `<title>` del sitio: si
quedó el de la plantilla de Framer, avisar a Enzo.

## 3. Ensayo

Guion de ensayo con `foto` cada 600–800 px y `node grabar_sitio.mjs <url> ensayo.txt ensayo/e ensayo`.
Con las fotos en un mosaico se decide dónde parar. Medir aparte, con un script corto de
Playwright, lo que tiene tiempo propio:

- **Carruseles:** duración de cada estado (Ivendario: 4 s por estado, ciclo de 12 s).
  La pausa dura un ciclo completo, con el bloque **entero** en la vista bajo el menú fijo.
  Enzo lo pidió así: los teléfonos del hero eran lo más llamativo y en la v1 se veían cortados.
- **Elementos de abajo** (chips de un chat, botones): que queden dentro de la vista antes de
  `iratexto`; el script avisa si están fuera.

## 4. Toma

Vista de 1424 × 744 (cabe en el marco de 1520 × 839 a escala 1,067). Ritmo de persona:
`rueda` de 400–900 px, `espera` de 1–2 s por sección, `iratexto` de 0,8–1,1 s para los
hovers y estacionar el puntero en el borde derecho (`ir 1385 430`) para que no toque
enlaces al bajar. `rueda` tarda unas dos veces lo indicado: la duración real está en el
registro. Revisar cada toma con un mosaico (`fps=1/3,tile=4x6`); suelen hacer falta 2 o 3.

## 5. Montaje

`montar_toma.py` con `"fundido": 0`: tramos seguidos de la misma toma, sin cortes, solo
cambia la velocidad. Hovers y clics a 1×, el resto a 1,1–1,35× (B13). Los tiempos se
toman del registro (en Ivendario, video ≈ registro). Recodificar a 30 fps con GOP 15
para HyperFrames y extraer el primer cuadro como imagen bajo el video.

## 6. Componer, revisar y entregar

`templates/composicion-recorrido.html`: entrada «ee │ logo», ventana que sube con el
preloader del sitio, un título de 32 px por sección (Portada, Funciones, Planes,
Preguntas), cierre con el logo del cliente y luego solo los ojitos. El título entra
cuando la sección ya llena la vista, no mientras sale la anterior. Música a la duración exacta según el estilo del encargo (por defecto animada, ver
`marca-y-musica.md`). Revisión, render y entrega como en `protocolo-web.md` (pasos 6 y 7),
con un primer corte para Enzo antes de copiar a la carpeta de entrega (por defecto
`E:\Videos\Entregables`, B18).
Ejemplo real: `examples/ivendario/`.
