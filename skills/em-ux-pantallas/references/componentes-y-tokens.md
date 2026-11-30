# Componentes, tokens y brechas

## Índice

1. Buscar el componente
2. El inventario del Design System (fase 3b)
3. Tokens
4. Brechas
5. Qué reemplazó al contrato anterior

## 1. Buscar el componente

El Design System es `@comsatel/ui-components` en la versión que usa el producto (mirar su
`package.json`). Antes de nombrar un componente:

```bash
npx adsa-cli search "<lo que hace falta>"
npx adsa-cli docs <componente>
```

En `components` del frontmatter van los nombres del catálogo (`PageHeader`, `FormField`, `Modal`);
en el inventario, el selector (`cs-page-header`). No se usan nombres de otras librerías (MUI,
shadcn, Material).

## 2. El inventario del Design System (fase 3b)

Sección `## Inventario del Design System y brechas`, una fila por pieza visible de las pantallas:

| Pieza | Componente del DS | Estado |
|---|---|---|
| Encabezado y migas | `cs-page-header` | Existe |
| Selector de color | — | Brecha C16 `cs-color-picker`: selector local del producto |

- La primera línea dice la versión del DS y el repo del que se tomó.
- «Estado» es `Existe`, `Existe. Brecha <ID>: <qué le falta>` o `Brecha <ID>: <qué se usa en su lugar>`.
- Si el front ya está construido, se contrasta con el código: el componente usado de verdad, con
  archivo si es local.

## 3. Tokens

`tokens` lista los semánticos que la pantalla usa: color (`--color-text-base-default`), espacio
(`--layout-gap-lg`), elevación (`--elevation-surface-overlay`). Salen de
`guidelines/design-tokens.md` del DS. Nunca un hex, un `rgb()` ni un valor en píxeles (B5). Si no
existe el token, es brecha.

## 4. Brechas

Una pieza sin componente, o un componente al que le falta algo, es una brecha del DS:

1. Buscar si ya está en `GAPS.md` del DS (rama `develop`); si está, se cita su ID.
2. Si es nueva, registrarla en el repo del DS con
   `npm run gap:report -- "Qué falta" "Qué usar en su lugar" "Por qué o estado"`, en una rama
   `feature/gaps-<tema>`. Subirla y abrir el MR siguen las reglas de GitLab de Comsatel
   (`flujo-ds`).
3. En la SCR, la fila dice la brecha y qué se usa mientras tanto. No se inventa un envoltorio
   propio ni se aproxima con un `div` sin decirlo.

## 5. Qué reemplazó al contrato anterior

La versión 1.x pedía una sección «Implementation Requirements» con inventario por campo
(`@gf/ui`, Material Design 3), checklist y handoff a Desarrollo. En Comsatel la reemplazan el
inventario del DS (sección 2) y el handoff de `em-ux-entrega-a-desarrollo`; las SCR antiguas que la
tienen se conservan, no se borra.
