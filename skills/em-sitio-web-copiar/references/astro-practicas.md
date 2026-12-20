# Astro 7 + Tailwind 4: cómo se construye el sitio

Leer al iniciar la construcción y al estructurar componentes. Es la configuración que
funcionó en el sitio de la barbería.

## Índice

1. Pila y estructura
2. Tokens y estilos
3. Fuentes
4. Imágenes
5. Componentes
6. Responsivo
7. Build, rendimiento y comprobaciones

## 1. Pila y estructura

- Astro 7 (páginas estáticas), Tailwind 4 con `@tailwindcss/vite`, GSAP 3 y fuentes con
  `@fontsource`. Sin framework de UI: componentes `.astro` y un script de movimiento.
- Estructura:

```text
src/
  components/   un componente por sección (Heroe.astro, Historia.astro, Precios.astro…)
  data/         sitio.ts (textos, marca, listas) e imagenes.ts
  scripts/      movimiento.ts (todas las animaciones)
  styles/       global.css (tokens y reglas globales)
  pages/        index.astro (ensambla las secciones en orden)
guia/           guía de diseño y tokens extraídos
referencia/     capturas y fuentes del sitio original (ignorada por Git)
```

- Todo el texto va en `src/data/sitio.ts`: cambiar de cliente es cambiar ese archivo.

## 2. Tokens y estilos

- Volcar los tokens extraídos a `:root` en `global.css` (paleta, familias, escala de espacios,
  tamaños mega): `--color-primario`, `--fuente-titulo`, `--portada-tamano`…
- Escalas fluidas con `clamp()`: `--portada-tamano: clamp(120px, 17vw, 340px)`.
- Puntos de quiebre de la referencia (991, 767, 479). En Tailwind 4 se declaran en
  `@theme`; para reglas finas de un componente usar `<style>` con `@media` en el propio
  `.astro`.
- Reglas globales cuidadosas: `img { max-width: 100% }` rompe imágenes absolutas en
  contenedores de ancho 0; en esos casos `max-width: none`.
- Estilos con `:global()` para elementos generados por `<Image>` dentro de un componente.

## 3. Fuentes

Instalar con `@fontsource/<familia>` e importar los pesos usados. Se sirven locales, sin
Google Fonts. Mostrar con `font-display: swap`. Medir que la fuente cargada coincide con la
de la referencia (mismo ancho de letra) antes de ajustar tamaños.

## 4. Imágenes

- Usar `<Image>` de `astro:assets` con `width`, `height`, `densities` y `loading="lazy"` fuera
  de la portada. El LCP lleva `loading="eager"` y `fetchpriority="high"`.
- Las fotos de la plantilla de referencia son provisionales y solo viven en local
  (`referencia/plantilla/`, ignorada por Git). `src/data/imagenes.ts` ofrece `foto(deBristles,
  respaldo)`: usa la de la plantilla en desarrollo y un marcador propio en cualquier build.
- Marcadores propios generados por script (`scripts/generar-marcadores.py`) para que el build
  nunca dependa de archivos ajenos.
- Antes de publicar: reemplazar todas por fotos del cliente y quitar el aviso «contenido de
  ejemplo».

## 5. Componentes

- Un componente por sección, con su `<style>` incluido y sus atributos `data-*` de
  movimiento. El orden de las secciones lo decide `index.astro`.
- Piezas que se repiten (cinta inclinada, sello, botón con flecha, poste de barbero) son
  componentes propios (`Cinta`, `Poste`, `Letras`) y no se vuelven a escribir.
- Accesibilidad básica: un `h1`, jerarquía de títulos, `alt` real en fotos con contenido,
  `alt=""` y `aria-hidden` en adornos, foco visible, contraste AA en texto sobre color.

## 6. Responsivo

Verificar al menos 1440, 820 y 390 px. Reglas aprendidas:
- A 390 px las grillas pasan a una columna y los títulos mega bajan a un 15–20 % del tamaño
  de escritorio.
- Los efectos de `hover` no existen en táctil: ofrecer un equivalente o desactivarlos.
- Un título que se ve bien a 1440 puede taparse con una cinta a 820: revisar tablet aparte.

## 7. Build, rendimiento y comprobaciones

- `npm run build` sin errores y `npx astro check` sin errores de tipos.
- Lighthouse móvil: vigilar TBT y CLS. Cargar movimiento diferido y fuentes con `swap`.
- Servidor local con `astro dev` (por ejemplo `http://127.0.0.1:4321/`); las capturas se
  toman contra ese servidor.
- Entregable visual para Enzo: HTML local autocontenido (imágenes en base64), nunca un
  artefacto de Claude.
