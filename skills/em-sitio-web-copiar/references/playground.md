# Playground: aislar una animación

Un playground es una página mínima de prueba, fuera del sitio, donde se desarrolla un
efecto difícil sin el ruido del resto de la página. Se usa cuando el efecto no sale con
el ciclo normal de CONSTRUIR.

## Cuándo usarlo

| Señal | Ejemplo |
|---|---|
| El efecto se rompe al combinarse con otros | `pin` dentro de una sección con recortes |
| Hay que afinar tiempos y recorridos | Silla que se desplaza y gira |
| No se sabe qué propiedad produce lo que se ve | Panel que entra desde el borde |
| Se necesita comparar contra el original en movimiento | Título por letras |

No hace falta para entradas por scroll, hovers simples ni cambios de estilo.

## Cómo se arma

1. Crear `playground/<efecto>.html` (fuera de `src/`, ignorado por Git si es descartable)
   con solo el marcado del efecto, el CSS necesario y GSAP desde `node_modules`.
2. Reproducir el efecto con los valores medidos en la referencia: duración, `ease`,
   recorrido, puntos de `ScrollTrigger`.
3. Añadir una barra de control mínima: botones para saltar a 0 %, 50 % y 100 % del
   progreso, y un contador de `scrollY`. Facilita capturar los estados intermedios.
4. Abrir el playground y la referencia a la vez; capturar ambos en los mismos estados y
   compararlos.
5. Cuando coincida, mover el código al componente y a `movimiento.ts`, y repetir la
   verificación dentro del sitio real: allí aparecen los problemas de `overflow` y capas.

## Reglas

- El playground prueba el efecto, no el diseño: usar bloques de color simples.
- Anotar en el propio archivo qué valores se midieron y de dónde salieron.
- Borrar el playground al terminar o dejarlo documentado en `docs/` si sirve de ejemplo.
- Un efecto aprobado en el playground no está terminado hasta verificarlo en el sitio.

## Esqueleto mínimo

```html
<!doctype html>
<meta charset="utf-8">
<style>
  body { margin: 0; font-family: sans-serif; }
  .espacio { height: 100vh; background: #f5f4ee; }
  .pin { height: 100vh; display: grid; place-items: center; overflow-x: clip; }
  .caja { width: 40vw; height: 60vh; background: #0a0a0a; }
  .control { position: fixed; top: 8px; right: 8px; z-index: 9; font: 12px monospace; }
</style>
<div class="control"><span id="y">0</span> px</div>
<div class="espacio"></div>
<section class="pin"><div class="caja"></div></section>
<div class="espacio"></div>
<script type="module">
  import gsap from "/node_modules/gsap/index.js";
  import { ScrollTrigger } from "/node_modules/gsap/ScrollTrigger.js";
  gsap.registerPlugin(ScrollTrigger);
  gsap.fromTo(".caja", { x: innerWidth }, {
    x: 0, ease: "none",
    scrollTrigger: { trigger: ".pin", start: "top top", end: "+=1000", scrub: 0.8, pin: true },
  });
  addEventListener("scroll", () => (y.textContent = Math.round(scrollY)));
</script>
```

Se sirve con cualquier servidor estático desde la raíz del proyecto, por ejemplo
`npx serve .` o el propio `astro dev` colocando el archivo en `public/`.
