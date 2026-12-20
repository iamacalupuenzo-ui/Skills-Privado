# Animaciones con GSAP: de la referencia al código

Leer al construir cualquier efecto de movimiento. Patrones aprendidos en la barbería
(`src/scripts/movimiento.ts`), con las trampas que costaron tiempo.

## Índice

1. Arquitectura: un solo script y atributos de datos
2. Tabla de familias y su receta
3. Efectos firma complejos
4. Rendimiento y accesibilidad
5. Trampas

## 1. Arquitectura: un solo script y atributos de datos

Un único módulo (`src/scripts/movimiento.ts`) registra los plugins (`ScrollTrigger`) y busca
elementos por atributo. Los componentes solo declaran la intención:

| Atributo | Efecto |
|---|---|
| `data-revelar="arriba|abajo|izq|der|zoom"` | Entrada por scroll (opacidad + desplazamiento) |
| `data-letras` | Título que entra letra por letra |
| `data-heroe` | Letras del hero bajan de escala 4 a 1 |
| `data-giro` / `data-zoom` | Tarjetas inclinadas que se enderezan, fotos que escalan |
| `data-bloque` | Bloques con `scrub` |
| `data-filosofia` / `data-filo-negra` | Sección fijada con panel que entra |
| `data-pie` | Texto gigante y silla del pie |

Ventaja: se añade un efecto a un componente sin tocar el script, y el script se puede
revisar en un solo lugar.

## 2. Tabla de familias y su receta

| Familia | Receta |
|---|---|
| Entrada por scroll | `from` con `opacity: 0`, `y: ±50`, `duration: 1.2`, `ease: "power4.out"`, `ScrollTrigger` en `top 80%` |
| Retraso escalonado | `position` en la línea de tiempo: 0.1 s × n (clases `-1` … `-4`) |
| Título por letras | Separar en `<span>` por carácter (o SplitText), escala 0→1 y `y` 100→0, orden aleatorio, 0.05 s de paso |
| Hero al cargar | Letras de escala 4→1 con opacidad, 0.2 s, 0.05 s por letra |
| Marquesina / bucle | `x: 0 → -100%` lineal, `repeat: -1`, 20–30 s |
| Sello que gira | `rotation: 360`, 10 s lineal, `repeat: -1` |
| Hover | CSS (`transition` 0.3 s) cuando es solo color o transform simple; GSAP cuando hay varias piezas |
| Acordeón | Alto 0→auto con `gsap.to` o `grid-template-rows`; «+» gira 90° |
| Fijar y deslizar | `pin: true`, `scrub: 0.8`, `end: "+=<alto>"` |

Cuando el sitio de origen usa Webflow IX, traducir cada definición con sus valores
(duración, `ease`, de→a) en vez de inventar unos parecidos.

## 3. Efectos firma complejos

### Título partido en dos mitades

Dos copias del nombre: una en la portada (mitad superior visible, blanca sobre la foto) y
otra en la sección siguiente (mitad inferior, oscura). El eje queda en el borde inferior
del hero con `overflow: hidden`. Variables CSS compartidas (`--portada-tamano`,
`--portada-mitad`) mantienen ambas copias alineadas. Verificar a varios desplazamientos y
anchos que las mitades coinciden.

### Panel que entra desde el borde de la pantalla

La tarjeta oscura de «Filosofía» se desplaza con `x` desde fuera del viewport hasta su
sitio, con la sección fijada:

```ts
const negra = document.querySelector("[data-filo-negra]")!;
const desde = innerWidth - (negra.getBoundingClientRect().left - Number(gsap.getProperty(negra, "x")));
gsap.fromTo(negra, { x: desde }, {
  x: 0, ease: "none", immediateRender: true,
  scrollTrigger: { trigger: seccion, start: "top top", end: "+=1035", scrub: 0.8, pin: true, invalidateOnRefresh: true },
});
```

El contenedor debe permitir que el panel salga de su caja: recorte horizontal ancho
(`clip-path: inset(0 -100vw 0 -36px)`) y `overflow-x: clip` en la sección para no crear barra
de desplazamiento.

### Elemento que se desplaza y cambia de orientación (silla)

Un elemento con `scrub` que anima `x`, `y` y `rotation` / `scaleX` entre secciones. Se define
el recorrido con dos o tres puntos clave (inicio, medio, fin), cada uno medido en la
referencia con capturas a distintos desplazamientos. El elemento vive fuera del flujo
(`position: fixed` o absoluto dentro de un contenedor alto) con `pointer-events: none`.

## 4. Rendimiento y accesibilidad

- Respetar `prefers-reduced-motion`: usar `gsap.matchMedia()`; sin movimiento, mostrar el
  estado final. Probar con `reducedMotion: "reduce"` en Playwright.
- Armar lo que está bajo la portada en `requestIdleCallback` para no alargar la primera
  tarea larga (TBT en Lighthouse móvil).
- Animar solo `transform` y `opacity`. Evitar animar `width`, `height` o `top` en bucle.
- En móvil, desactivar efectos que dependen de `hover` (`@media (hover: none)`).
- Llamar a `ScrollTrigger.refresh()` después de que carguen las fuentes y las imágenes.

## 5. Trampas

- GSAP escribe `transform`: un `translate` en CSS sobre el mismo elemento se pisa. Mover con
  `left`, `top` o padding.
- `xPercent` mide contra el propio elemento; para «desde el borde de la pantalla» calcular
  píxeles.
- `pin` + `overflow` del padre = recortes inesperados. Revisar el contenedor fijado.
- Un `from` con `immediateRender` falso deja el elemento visible antes de animar.
- `invalidateOnRefresh: true` cuando el valor inicial depende del ancho de la pantalla.
