# Estados y accesibilidad

## Índice

1. Estados requeridos
2. Cómo se describe cada estado
3. Accesibilidad
4. Responsive

## 1. Estados requeridos

`required_states` lleva siempre los cinco base y después los del flujo:

| Base | Qué cubre | Si no aplica |
|---|---|---|
| `default` | La pantalla con datos | Nunca falta |
| `loading` | Mientras carga o guarda | `loading-no-aplica` (por ejemplo, un acceso denegado estático) |
| `empty` | Sin datos la primera vez | `empty-no-aplica` y una línea que diga por qué |
| `error` | Fallo al cargar o al guardar, con reintento | Nunca falta |
| `disabled` | Acción no disponible o en curso (sin doble envío) | `disabled-no-aplica` |

Después, en minúsculas con guiones, los del flujo y del dominio: `unauthorized`,
`funcion-no-habilitada`, `cambio-concurrente`, `permiso-perdido`, `sesion-vencida`,
`salir-con-cambios`, `confirmation`, y los estados del negocio (`heredada`, `parcial`…). Cada rama
del flujo que termina en esta pantalla aparece como estado. No se inventan estados que el flujo
no tiene (B3).

## 2. Cómo se describe cada estado

Tabla `Estado · Qué se ve · Fuente` en la sección de la pantalla. «Qué se ve» dice el mensaje (entre
comillas, provisional), dónde aparece y qué pasa con el foco y con lo escrito. La fuente es la rama
del flujo, el AC o `[Construido]`.

## 3. Accesibilidad

`a11y_requirements` lleva `WCAG-2.2-AA` y `keyboard-nav` siempre, y lo propio de la pantalla:

| Valor | Cuándo |
|---|---|
| `focus-visible` | Siempre que haya controles |
| `accessible-names` | Íconos, botones sin texto, imágenes con significado |
| `status-announcement` | Avisos de éxito o error que no mueven el foco |
| `focus-trap`, `focus-return` | Diálogos |
| `no-drag-only` | Arrastrar y soltar (subir archivos, ordenar) |
| `reflow-320` | Tablas o formularios anchos |

En el cuerpo se dice cómo: foco inicial del diálogo, qué se anuncia, alternativa al arrastre. La
evidencia sobre lo construido la deja `accessibility-reviewer` en el ARP; la SCR declara lo exigido.

## 4. Responsive

`responsive` lista los tamaños que necesitan diseño (`desktop`, `mobile`). En el cuerpo, una línea
por cambio de disposición: qué se apila, qué se oculta en un menú, qué queda siempre al alcance.
