# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización comprobada al cerrar | Quien especifica no se valida a sí mismo |
| B2 | `flow` declarado y el flujo la lista | Sin eso la pantalla queda huérfana y G2 y G3 fallan |
| B3 | Cinco estados base más los del flujo; `-no-aplica` explícito | QA diseña sus casos con esta lista |
| B4 | `WCAG-2.2-AA` y teclado, más lo propio | La accesibilidad se exige desde la especificación |
| B5 | Solo tokens del sistema | El DS no admite valores sueltos; los tokens cambian por tema |
| B6 | Componentes del DS publicado; brecha si falta | Inventar un componente lo deja fuera del DS y sin mantenimiento |
| B7 | Sin Stitch ni Figma en la SCR, salvo `validation.figma` | La SCR describe la pantalla, no la herramienta; la aprobación de Figma la registra `figma-design-validator` |
| B8 | `research` con INV y DEC, o motivo | La compuerta G3 lo exige; sin eso no se sabe por qué se ve así |
| B9 | Marca en cada afirmación; textos provisionales | Distingue regla, reutilizado, construido y pendiente |
| B10 | IDs permanentes, `draft`, `dsp-NNN`; Validado solo con la prueba de Enzo | Flujo, QA, handoff y UXS citan esos IDs |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «El estado vacío no aplica, no lo pongo» | Escribe `empty-no-aplica` y por qué; si no, parece olvido (B3). |
| «Pongo el hex de la marca para que se vea» | Usa el token o registra la brecha (B5). |
| «No hay componente, describo un div con estilos» | Es brecha: se registra en GAPS.md y se dice qué se usa mientras (B6). |
| «Dejo el enlace de Figma aquí, es más cómodo» | Solo en `validation.figma`, y lo escribe `figma-design-validator` (B7). |
| «No hubo investigación, dejo `research` vacío» | `no-aplica` con el motivo o la DEC reutilizada (B8). |
| «Desarrollo cambió el texto, actualizo el UXR» | Primero la SCR; sube solo si cambia un paso o una regla (`reutilizar-y-actualizar.md`). |
| «Ya está construida y probada, la marco Validado» | Validado exige la prueba de Enzo, la captura y el ARP de esa versión (B10). |

## 3. Señales de alerta

- `required_states` sin `error` o sin `loading` ni su `-no-aplica`.
- Un hex o un `rgb(` en el cuerpo o en `tokens`.
- Un componente en `components` que `adsa-cli search` no encuentra y no tiene brecha.
- `project_ref`, `artifact_ref` o un nodo de Figma en el frontmatter.
- `research.investigation: no-aplica` sin `motivo`.
- Una SCR cuya fecha es anterior al último cambio del front de esa pantalla.
