# Estilo del video web (horizontal)

Se lee al componer (paso 4 del protocolo) y al revisar cuadros. Son decisiones de Enzo
tomadas sobre el video de GEAMEDIC (2026-12-12); no se cambian sin que él lo pida.

## Tono

Suave, sutil y profesional. El sitio es el protagonista: nada de efectos llamativos,
giros de cámara, destellos ni rebotes. Si una animación se nota más que la página, sobra.

## Medidas

| Pieza | Medida | Por qué |
|---|---|---|
| Frase de entrada (`.grande`), si Enzo la pide | 46 px, peso 500, junto al logo | A 92 px parecía un cartel. Por defecto no hay frase: la entrada es «ee │ cliente» |
| Logo de entrada / cierre | 300 px / 340 px de ancho | Acompaña a la frase sin competir |
| Títulos de sección (`.titulo`) | 32 px, arriba a la izquierda | A 54 px tapaban la atención sobre el sitio |
| Selector «Antes / Ahora» | 210 × 46 px, texto de 17 px | Del mismo peso visual que los títulos |
| Ventana del navegador | 1520 × 772 px, centrada, sombra suave | El sitio a un 80 % se lee y deja ver el fondo |

`validar_composicion.py` rechaza la frase por encima de 56 px y los títulos por encima de 36 px.

## Movimiento (estilo Material de Google)

- Textos: entran **palabra por palabra** desde una máscara (`yPercent` 110 → 0), con
  `expo.out` (la desaceleración «emphasized» de Material), 0,75–0,9 s y un desfase de
  50–70 ms entre palabras. Salen hacia arriba con `power2.in` en 0,3–0,4 s.
- Ventana: sube con `expo.out` en 1,3 s y sale hacia abajo con `power3.in` en 0,9 s.
- Desplazamientos de la página: `power3.inOut`, 1,4–2 s. Nunca saltos.
- Barrido antes/ahora: una línea blanca con un círculo y flechas recorre el ancho en
  1,1–1,7 s (`power2.inOut`); el selector cambia a mitad del barrido.
- Cursor dibujado (SVG), no el del sistema: llega en 1 s y «pulsa» con una escala a 0,82.
  El pulso coincide con el cuadro del video en que la página cambia.

## Contenido

- **Fondo de color** liso, tomado de la marca en un tono claro (GEAMEDIC: `#dce8ff`).
  Un tono cálido de transición solo si una sección lo pide (Salario social: `#fff0c7`).
- **Entrada**: lockup «ee │ logo del cliente», sin frase (`marca-y-musica.md`).
- **Comparación**: las secciones que más cambiaron, con ida y vuelta antes/ahora.
- **Traducción**: se muestra en la **portada del Inicio**, que es lo primero que ve el
  cliente, no en una página interna.
- **Páginas nuevas**: mostrar cómo se llega desde el menú y luego recorrerlas.
- **Cierre**: logo del cliente y luego **solo los ojitos de enke**. Sin texto.
- **Música**: pista propia o CC0 según el estilo del encargo (por defecto animada), a volumen moderado y con fundido al final (`marca-y-musica.md`).
- Duración orientativa: 60–70 s.

## Cuidado con el contenido

Si el sitio muestra personas reales, niños o historias personales sin autorización
confirmada, avisar a Enzo antes de enviar el video al cliente.
