# Skills de terceros sin licencia: no se copian aquí

Tres skills de diseño que usamos no declaran ninguna licencia en su repositorio de origen. Sin licencia,
los derechos quedan reservados al autor: **no se copian a este repositorio** (a diferencia de `anatomy`,
`micro-interactions`, `m3-expressive`, `hallmark` y `stageshow`, que son MIT, e `impeccable`, que es Apache-2.0, y viajan con su `LICENSE`). Cada persona los instala desde
su origen, en local, siguiendo esta nota.

Estado verificado el 25-nov-2026 (`motion`, el 13-dic-2026): los tres repositorios son públicos y no tienen archivo `LICENSE` en la raíz ni
licencia declarada en GitHub.

| Skill | Origen | Commit revisado | Qué es |
| --- | --- | --- | --- |
| `apple-design` | https://github.com/dickwu/apple-design-skill | `91e15664896f6f27e75dcf1414d1226cb95fa167` | Revisor de UI multiplataforma basado en las Human Interface Guidelines de Apple (123 páginas). Sirve también para Flutter y React Native |
| `mobile-app-ui-design` | https://github.com/ceorkm/mobile-app-ui-design | `0ad61f025fc647417d4b8fb0ca786cb493c5156a` | Diseño de pantallas, flujos y componentes móviles |
| `motion` | https://github.com/motiondivision/ai-kit | `293de53a125d2f1626a5a315fe33d99b0b5349a6` | Punto de entrada de Motion para animación web: no trae las guías, las pide al servidor MCP `motion` |

## Cómo instalarlos en local (sin ejecutar nada de terceros)

1. Descarga solo los archivos `.md` del commit indicado (no clones ni ejecutes `npx`, `npm` ni scripts del
   repositorio). En `apple-design` el repositorio trae además `scripts/pull-hig.mjs`: **no se copia ni se ejecuta**.
2. Copia `SKILL.md` y la carpeta `references/` a `~/.claude/skills/<nombre>/`.
3. Revisa el texto antes de usarlo. El 25-nov se buscaron comandos de descarga, `eval`, instrucciones ocultas y
   rutas de claves en los dos, y no apareció nada sospechoso.
4. No se republican en este repositorio, ni en knowledge-base, ni en ningún otro, mientras no declaren licencia.

Si el autor agrega una licencia que lo permita, se vendorizan como los demás (copia sin modificar, `LICENSE`
original, `LICENSE-UPSTREAM.md` y `UPSTREAM.json`).

## Motion: por qué se maneja distinto

El skill `motion` (`plugins/motion/skills/motion/SKILL.md` en el origen) es un enrutador de 30 líneas: busca la guía que
corresponde en el servidor MCP `motion` y la sigue. Sin ese servidor no tiene contenido propio. Por eso, aunque el autor
agregue una licencia, copiarlo aquí no basta: hay que conectar su servidor MCP según la guía oficial
(https://motion.dev/docs/ai-kit), en local y con permiso de quien lo use. La prueba del 13-dic-2026 está resumida en
[`research/2026-12-skills-diseno-ui-terceros.md`](../research/2026-12-skills-diseno-ui-terceros.md).
