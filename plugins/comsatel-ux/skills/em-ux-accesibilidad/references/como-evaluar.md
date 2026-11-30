# Cómo evaluar

## Índice

1. Preparar el entorno
2. Qué medir y con qué
3. Estados y anchos
4. Qué no se puede medir aquí
5. Diagnóstico preliminar (modo PRELIMINAR)

## 1. Preparar el entorno

- Levanta Shell y micro UI en local con el simulador de datos del repositorio (por ejemplo,
  `web-flotas` en 4400 y `microui-monitoring` en 4202). Nunca DEV, QA ni backend real.
- Si hace falta un estado que el simulador no da (403, 503, 412), simúlalo en el navegador con el
  mismo contrato del simulador y dilo en el informe.
- Anota `version` antes de medir: `<repo> <commit> + <repo> <commit> (<rama>, local con datos simulados), DS <versión>`.
- Usuario simulado con el rol que pide la SCR; si hay roles distintos (lectura, escritura), uno por rol.

## 2. Qué medir y con qué

| Criterio WCAG 2.2 | Cómo se mide | Requisito de la SCR |
|---|---|---|
| 1.4.3 y 1.4.11 Contraste | axe-core (reglas 2.0, 2.1 y 2.2 A y AA) y color computado | `contrast` |
| 1.4.10 Reflujo | 320 px sin desborde horizontal | `reflow` |
| 1.4.12 Espaciado del texto | CSS de 1.4.12 inyectado | — |
| 2.1.1 y 2.1.2 Teclado y sin trampas | Tab, Shift+Tab, flechas, Enter, Espacio y Escape con `document.activeElement` | `keyboard-nav` |
| 2.4.3 Orden del foco | Recorrido completo; dónde abre y adónde vuelve un diálogo | `focus-trap`, `focus-return` |
| 2.4.7 y 2.4.11 Foco visible y no oculto | Anillo en cada control; nada fijo lo tapa al 200 % | `focus-visible` |
| 2.5.3 Etiqueta en el nombre | Texto visible contenido en el nombre accesible | `accessible-names` |
| 2.5.7 Arrastre | Alternativa sin arrastrar | `no-drag-only` |
| 2.5.8 Tamaño del objetivo | `getBoundingClientRect` ≥ 24 × 24 px | `target-size` |
| 3.3.1 y 3.3.3 Errores | `aria-invalid`, `aria-describedby` y texto que sugiere | `error-identification`, `error-suggestion` |
| 4.1.2 Nombre, función y valor | Roles y atributos ARIA en el árbol de accesibilidad | `accessible-names` |
| 4.1.3 Mensajes de estado | Regiones vivas que anuncian resultado, error y carga | `status-announcement` |
| 1.4.1 Uso del color | El estado no depende solo del color | `not-color-only` |

Herramienta base: Playwright con Chromium a 1440 × 900 y 320 × 700, axe-core y `ariaSnapshot`.
Cada `a11y_requirements` de la SCR debe tener al menos una fila en Criterios evaluados.

## 3. Estados y anchos

- Recorre cada estado de `required_states` que lo construido pueda mostrar; corre axe en cada uno.
- Los diálogos se miden abiertos: foco inicial, encierro, Escape y retorno.
- A 320 px se repite axe y el recorrido por teclado de lo principal.
- Un estado que el front no muestra se anota como no observado, con el motivo.

## 4. Qué no se puede medir aquí

Lector de pantalla real (NVDA, JAWS, VoiceOver), zoom real al 200 % y 400 %, táctil real y alto
contraste forzado suelen quedar fuera. Se escriben en «No evaluado» y, si bloquean el Validado,
como pregunta abierta para la prueba con Enzo.

## 5. Diagnóstico preliminar (modo PRELIMINAR)

Sobre una SCR o un nodo de Figma solo se revisa que los requisitos estén pedidos: estados, nombres,
foco y textos de error. `target: spec` o `figma-node`, `result: inconclusive` (o `fail` si falta
algo pedido). Nunca `pass`: nada de esto prueba lo construido. Cuando haya front, se reevalúa
sobre él en el mismo ARP.
