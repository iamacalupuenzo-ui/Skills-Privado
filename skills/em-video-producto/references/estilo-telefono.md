# Estilo del video vertical en el teléfono

Se lee al componer y al revisar cuadros (pasos 5 y 6 de `protocolo-telefono.md`). Son
decisiones de Enzo sobre el video de C-Flotas (2026-12-13); no se cambian sin que él lo pida.

## Índice

1. Formato y tono
2. Montaje: que no se vea mecánico
3. El teléfono
4. La barra de estado
5. Toques y acercamientos
6. Títulos, huella y marca

## 1. Formato y tono

1080 × 1920 a 60 fps, para Instagram y el estado de WhatsApp. Fondo claro con degradado
suave (`#f6f8fd` → `#e9eef8`). La app es la protagonista; el movimiento es Material de
Google: suave, sin rebotes ni giros. Duración: lo que pida el flujo a velocidad real
(C-Flotas, 82 s); si hay que acortar, se recortan pausas, no se acelera.

## 2. Montaje: que no se vea mecánico

Lo que hizo que C-Flotas se sintiera fluido (Enzo: «la fluidez está realmente increíble»):

| Decisión | Valor |
|---|---|
| Velocidad por tramo | 1,0–1,35× (`montar_toma.py` rechaza más). A 2–4× el texto aparece de golpe |
| Entre tramos | Fundido de 0,35 s (`xfade`), nunca corte seco |
| Pausas congeladas | 1,4 s donde va la tarjeta de huella |
| Toma | Ritmo humano (`grabacion-telefono.md`, sección 4) |

## 3. El teléfono

- **Marco real** de Android Studio: `<Android Studio>/plugins/android/resources/device-art-resources/<modelo>/back.webp`,
  convertido a PNG (`ffmpeg -i back.webp marco.png`). Para un teléfono de 20:9 (1080 × 2400)
  usar `pixel_10_pro` (pantalla 1280 × 2856, misma proporción, no recorta). No se copia al
  repositorio: se toma de la instalación local.
- No usar un iPhone para una app Android: la huella y los gestos de Android no calzan (B16).
- Medidas en la plantilla: marco 705 × 1484 px en (187,5; 290); pantalla 640 × 1428 en
  (217; 320), radio 50; sombra suave debajo.
- Entra subiendo desde abajo con `expo.out` en 1,3 s y sale hacia abajo con `power3.in`.

## 4. La barra de estado

La barra real del teléfono de pruebas trae íconos de notificaciones; se tapa con una propia:

- **Sin fondo propio** (B17). Un desenfoque sin color borra los íconos reales y la barra
  toma el color de lo que hay debajo. Solo cambia el color de la hora y los íconos.
- Modos (`barra(modo, t)`):

| Modo | Cuándo | Íconos |
|---|---|---|
| `video` | Portada con video, y hojas que suben sobre un fondo oscurecido (acceso, confirmar contraseña con mapa detrás) | Blancos con sombra suave |
| `claro` | Páginas blancas que llegan hasta arriba (términos, perfil, documentos) | Oscuros; velo blanco 0,7 que borra restos |
| `mapa` | El mapa llega hasta arriba | Oscuros, sin velo |

- Hora a la izquierda (72 px) y señal/batería a la derecha (64 px), lejos de las esquinas
  curvas y centradas con la cámara (top 36 px). Enzo probó subirlas y subir el contenido
  32 px, y prefirió esta versión por el espaciado bajo la cámara.

## 5. Toques y acercamientos

- **Círculo en cada toque**: 74 px, gris translúcido con borde blanco; aparece 0,2 s antes,
  se aprieta a 0,88 y se desvanece en 0,35 s. En los deslizamientos acompaña al dedo.
  Se insertan desde el registro con `scripts/insertar_toques.py`.
- **Acercamientos** a los componentes clave (campos, casilla validada, avisos, botones de
  ingreso): escala 1,5–1,75, `power2.inOut`, 1,2 s de ida y 1 s de vuelta. Soltar antes de
  la tarjeta de huella. Un acercamiento por momento importante, no en cada toque.
- Los títulos pueden quedar tapados al acercar: es intencional
  (`data-layout-allow-occlusion`).

## 6. Títulos, huella y marca

- Arriba: nombre del producto en versalitas de 22 px y el título del tramo en 36 px,
  palabra por palabra desde una máscara (`expo.out`, 0,75 s).
- Tarjeta «Huella reconocida» sobre la pausa congelada, con onda que se expande; 1,15 s.
- Marca: ver `marca-y-musica.md`.
