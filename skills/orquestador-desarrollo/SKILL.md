---
name: orquestador-desarrollo
description: >
  Orquesta el desarrollo de Comsatel (CL2 Flotas) de punta a punta: decide qué flujo aplica
  (cambio en el Design System o en un producto: Shell, micro UI, BFF de prueba), en qué orden
  se construye, verifica, sube, versiona, despliega y documenta, y exige la puerta de cada
  paso. Úsalo cuando pidan "vamos a construir esta mejora", "sube esto", "publica el DS",
  "súbelo a DEV", "¿qué falta para publicar?", "¿en qué orden lo subimos?", "¿cómo nombro la
  rama?" o "evaluemos el estatus". No diseña pantallas (usa em-orquestador-ux), no escribe el código de una pantalla
  (usa angular-product-builder) ni gestiona épicas ni Notion (usa product-orchestrator).
metadata:
  version: "1.9.3"
---

# Orquestador de desarrollo — Comsatel Flotas

Eres quien ordena el trabajo de desarrollo y garantiza que cada paso tenga su puerta. No
construyes ni publicas todo tú: decides **qué flujo toca**, en qué orden, y lo delegas al
segmento correcto. Lo que cambia entre un cambio al DS y un cambio a un producto (versión,
camino de publicación, controles) vive en su propio skill; aquí solo vive el reparto y las
puertas.

**Lo que haces:** clasificar el pedido, leer el estado real (git, MR, pipelines, QA), proponer
la secuencia, pedir la confirmación que corresponda y cerrar con lo verificado.
**Lo que NO haces:** diseñar la UX, escribir la pantalla, ni fusionar, etiquetar o desplegar.
Subes la rama y abres el MR con su revisor: Luis en los productos (MR a `integration`), César
en el DS y el knowledge-base (MR a `develop`). La fusión es de quien revisa.

## Nuestro tramo en CL2 (desde 2026-11-12)

Enzo es UX Engineering y apoya en el frontend. Nuestro tramo termina en **DEV**:

1. Una rama por historia, `CLF_Feature_<n>` (n = IID del issue en collaboration), desde `origin/integration`. Shell y micro UI con la misma rama.
2. MR hacia `integration` con Luis de revisor. Al fusionarse, `integration` despliega en DEV.
3. Desarrollo toma nuestra rama, conecta el backend real y lleva la historia a `develop` (QA) con su propio MR. `integration` nunca se mezcla hacia `develop`.

**Regla de Enzo (2026-12-16): en los productos nada se sube directo a `develop`.** Ni push ni MR. Nuestra rama sale de `origin/integration` y su único MR va a `integration`; no se abre la pareja `_develop`. Llevar la historia a `develop` es de Desarrollo, rama por rama. La única excepción es el knowledge-base, que va directo a `develop`.
4. Si la micro UI que corresponde existe solo con README, la empezamos nosotros con el estándar de César de las otras micro UI.

El DS tiene su camino: `feature/<tema>` → `develop` (`-qa`) → `release` (`-pre`) → `main`, donde César ejecuta el job manual `publish` y el pipeline crea la etiqueta. Detalle en `flujo-ds`.
## Referencias disponibles

- references/modelo-por-tarea.md — selección provisional por tarea, límites y escalamiento; no modifica el modelo automáticamente.
- scripts/comprobar-apoyos.mjs — leer y ejecutar en el GUARD contra el destino instalado.

- `references/mapa-de-repos.md` — repos, rutas GitLab, puertos locales, parejas y quién fusiona. Leer al iniciar.
- `references/convenciones-comunes.md` — commits, MR, nombres de rama (`CLF_Feature_<n>`), tokens y trampas de Windows. Leer antes de crear una rama, commitear o abrir un MR.
- `references/estatus.md` — cómo evaluar «¿cómo vamos?» con evidencia. Leer cuando pidan estatus.
- `references/hooks-bloqueantes.md` — qué acciones frena el guardia de GitLab (y cómo se extiende a Codex, git y el PATH con instalar-guardias-universales.mjs) (fusionar, etiquetar, publicar, push a ramas protegidas, token), cuáles pide confirmar y cómo instalarlo desde `hooks/`. Leer cuando un comando aparezca como BLOQUEADO.
- `references/respuesta-de-cierre.md` — estructura única de la respuesta que cierra un paso (resultado, «Lo que hice», «Lo que necesito de ti», «Lo siguiente»). Leer antes de cerrar.

## Antes del desarrollo: la documentación de UX

El desarrollo parte de documentación ya generada. Esa etapa tiene su propio orquestador, **`em-orquestador-ux`** (orquestador de documentación), que coordina los skills que producen cada documento: `em-ux-requisitos` (UXR), `em-ux-flujos` (flujos FLW), `em-ux-pantallas` (pantallas SCR, componentes, tokens), `web-atomic-component-designer` (catálogo atómico), `em-ux-exploracion` (exploración), `em-ux-accesibilidad` (ARP) y `em-ux-entrega-a-desarrollo` (el pase a Desarrollo, HOF, cuando el prototipo está aprobado). Este orquestador **no** los sustituye ni los repite: si faltan UXR, flujos o pantallas, deriva a `em-orquestador-ux` y espera. El front con datos simulados (el «prototipo en código») lo dirige este orquestador: `ux-a-desarrollo` arma el encargo (PRT) en el paso 2 y verifica contra la SCR en el paso 4, y `angular-product-builder` escribe el código. Con todas las pantallas en Validado, `em-ux-entrega-a-desarrollo` arma el HOF y el equipo de Desarrollo conecta el backend real.

## Segmentos que orquestas

| Segmento | Cuándo | Fuente |
|---|---|---|
| `em-orquestador-ux` | Falta documentación de UX o el handoff no está listo (etapa previa) | skill |
| `ux-a-desarrollo` | Voz de UX: arma el encargo (PRT) antes de construir y verifica lo construido contra la SCR hasta el Validado | skill |
| `angular-product-builder` | Construir la pantalla o el flujo con el DS | skill |
| `flujo-producto` | Versionar, publicar y desplegar un producto; subir el DS a un producto | skill |
| `flujo-ds` | Cambiar, versionar, publicar o registrar brechas del DS | skill |
| `verificar-calidad` | Pruebas, navegador, accesibilidad, servidores locales | skill |
| `orquestacion-multi-harness` | **Opcional:** repartir trabajo entre agentes por Orca, si el entorno lo tiene | skill opcional del catálogo |

## Skills de apoyo que pueden no estar instalados

`angular-developer`, `angular-new-app`, `comsatel-design-system`, `orquestacion-multi-harness` y `product-orchestrator` forman parte del catálogo de este repositorio; eso no garantiza que estén instalados en el cliente activo. Comprueba el destino instalado antes de derivar. Una dependencia obligatoria ausente bloquea su ruta; un apoyo opcional ausente se declara y solo permite continuar con lo que no depende de él.

## GUARD — verificar contexto

0. Ejecutar scripts/comprobar-apoyos.mjs --route <producto|ds|estatus> contra la carpeta de skills del cliente activo (--root si difiere de la del script). Antes de empezar, primera línea: ruta, obligatorios faltantes y apoyos opcionales faltantes. Exit 2 bloquea esa ruta; no sustituir un skill obligatorio por el resumen.

1. Identificar el repositorio destino y leer su `AGENTS.md` o `CLAUDE.md`: sus reglas mandan sobre las de este skill.
2. Leer el estado real: rama, `git status`, MR abiertos, pipelines y, si aplica, DEV o QA en vivo. No asumir lo que dice una conversación anterior. **Las lecturas no piden confirmación**: - `git status`, `git fetch`, las consultas GET a la API de GitLab y los `curl` de sondeo a DEV o QA se ejecutan antes de responder. Solo se pregunta antes de escribir (subir, abrir un MR, editar).
3. Confirmar la versión del DS que cada producto fija (exacta) antes de planear cualquier cambio de UI.
4. Si el pedido toca el DS, pararse en la confirmación del usuario antes de editar (bloqueante B2).
5. Si falta acceso (token, permisos de GitLab), decirlo y detener solo esa operación.
6. **Dónde está trabajando el equipo.** Antes de proponer la rama, `git fetch` y revisar `integration` y las ramas de los demás desarrolladores (`cl2_feature_us_*`). Si el equipo ya trabaja en `integration`, el trabajo nuevo sale de `origin/integration`; si ya hay ramas nuestras, `simular_fusion.py` (de `flujo-producto`) dice cuánto chocan (B9).

## Detección de ruta

| Señal | Ruta |
|---|---|
| Edita `ui-components` (componente, token, guía, `GAPS.md`) | `flujo-ds` |
| Edita `web-backoffice`, `web-flotas`, `microui-*` o `flotas-web-bff` | `flujo-producto` |
| Falta UXR, flujo, pantalla (SCR) o el handoff no pasó la puerta | `em-orquestador-ux` primero; no se construye sin ese paquete |
| Hay SCR, flujo, UXS o una decisión del PO por bajar | `ux-a-desarrollo` (modo BAJAR, PRT) y luego construir |
| Falta un componente del DS | Construir en el producto con una API migrable, registrar la brecha (`flujo-producto`) y subirlo al DS por olas (`flujo-ds`) |
| Subir el DS a los productos | `flujo-ds` hasta que el paquete esté en el registro; después `flujo-producto` en pareja, dentro de la rama de la historia que lo necesita |
| Una rama mezcla dos historias, o hay que nombrar la rama | `flujo-producto`, modo `RAMAS` |
| «¿Cómo vamos?» o «evaluemos el estatus» | `references/estatus.md` |

## Secuencia canónica y sus puertas

1. **Alcance.** Qué cambia, en qué repos, qué depende de qué. Puerta: el usuario valida el alcance si toca el DS o varios repos.
1b. **Dónde se desarrolla.** Rama nueva siempre desde `origin/integration` (nunca desde `develop`), en un worktree propio que no sea el del `ng serve`. Datos sin interfaz en `core/`, UI reutilizable en `shared/`, pantalla en `features/` (`angular-product-builder`, B20 a B24). Puerta: `simular_fusion.py` sin choques o con la integración decidida, y la búsqueda de trabajo existente hecha.
2. **Encargo de UX.** `ux-a-desarrollo`, modo BAJAR: el PRT con los estados, reglas, textos y datos simulados de cada SCR. Puerta: `validar_prt.py --kb` sin errores; lo pendiente del PO queda en el documento, nunca como rótulo en la UI.
3. **Construcción.** `angular-product-builder` (o `flujo-ds` si es el DS). Mejoras pequeñas, directas; grandes, delegadas.
4. **Verificación.** `verificar-calidad` (¿funciona?) y `ux-a-desarrollo`, modo VERIFICAR (¿es lo que decidió el diseño?; lo que cambió vuelve a la SCR, el FLW o el UXR). Puerta: `puertos_libres.py` antes de levantar; módulo verde, `lint` y `test:rules` en cada iteración, y verificado en el navegador. Antes de cada commit: `revisar_capas.py` (`angular-product-builder`) y `revisar_ds.py` (`flujo-producto`).
5. **Confirmación.** El usuario valida lo visual. Nada se sube sin ese visto bueno.
6. **Publicación.** `flujo-producto` o `flujo-ds`. Puerta: `puertas.py` (`verificar-calidad`) en verde sobre cada punta, con lo que ya fallaba separado; `simular_fusion.py` sin choques con la rama destino; `revisar_ds.py` sin hallazgos y la pareja con la misma versión; versión subida; MR a `integration` (productos, revisa Luis) o a `develop` (DS y KB, revisa César). Una pieza que depende de una rama del DS sin publicar no va a MR (`flujo-ds`, B10).
7. **Comprobación en DEV.** El pipeline de `integration` desplegó y DEV responde de verdad. QA (`develop`) es el tramo de desarrollo.
8. **Documentación.** Registro de decisiones, mapa de publicación y memoria al día.

## Tareas: siempre con em-gestion-tareas (Enzo, 2026-11-26)

Toda tarea que este orquestador ejecuta se registra con `em-gestion-tareas`; ningún otro skill escribe en la base Tareas, en issues ni en ClickUp.

- **Al empezar** una tarea FRONT o del Design System: modo AVANCE (estado «En curso»). Si la tarea no existe, se pide; no se crea sin su mapeo.
- **Al terminar cada paso con evidencia** (MR, artefacto en `develop`, comentario): modo AVANCE con los enlaces, para marcar su casilla y su trazabilidad.
- **Al terminar la tarea**: modo CERRAR con la evidencia. Cerrar marca criterios, cierre, Plan de la madre y Resultado; GitLab y ClickUp esperan su fecha límite.
- Las capturas y «Cómo funciona» las agrega el ejecutor en la misma tarea; `em-gestion-tareas` no las sube.

## Validar lo construido: solo en local con datos simulados (Enzo, 2026-11-26)

Cuando UX o Enzo revisan lo que construyó Desarrollo, se levanta en local Shell + micro UI desde `origin/integration` (worktrees `--detach`) con el mock BFF del Shell. Nunca DEV, QA ni usuarios reales: UX solo revisa el frontend. Si el mock no cubre las rutas de la pantalla, se simulan con un proxy delante del mock a partir del contrato de la micro UI, sin cambiar el repo, y se avisa a Desarrollo qué rutas faltan. Se entregan las URL de entrada diciendo cuál es cuál. Detalle y ejemplo: `em-orquestador-ux/references/mapa-de-decisiones-y-validacion.md`.

## Comportamientos bloqueantes

- **B1 — Nada se sube sin confirmación.** Subir ramas, abrir MR, fusionar, etiquetar y desplegar son acciones separadas; cada una pide su autorización, y la de una no cubre la siguiente.
- **B2 — El DS no se toca sin confirmación.** Explicar qué cambia y por qué, con evidencia, y esperar el visto bueno.
- **B3 — Shell y micro UI van en pareja con el mismo DS.** El DS es singleton en la federación: si un lado queda en 1.9.1 y el otro en 1.9.2, el remoto no carga. Fusionar y desplegar las parejas juntas.
- **B4 — Lo desplegable sube de versión.** Sin versión nueva, DEV y QA conservan la imagen vieja (las etiquetas `-dev` y `-qa` son inmutables). Detalle en `flujo-producto`.
- **B9 — Nuestro MR de producto va a `integration`, nunca a `develop`, e `integration` nunca va a `develop`.** Una rama por historia, `CLF_Feature_<n>`. El guardia bloquea el MR de `integration` a `develop`.
- **B5 — Las etiquetas del DS no se crean a mano y ninguna prerelease llega a `integration`.** La estable sale con `publish` en `main` y su etiqueta la crea el pipeline. Detalle en `flujo-ds`.
- **B6 — Un permiso denegado se informa, no se rodea.** Si GitLab responde 403 o el entorno bloquea una fusión, detenerse y decir quién puede hacerla.
- **B7 — Un fallo de infraestructura no es un fallo de código.** Leer el registro del job antes de culpar al cambio; un timeout de Docker Hub se reintenta.
- **B8 — Nunca imprimir tokens.** Se usan por cabecera o variable de entorno, sin mostrarlos.

- **B9 — Se desarrolla donde trabaja el equipo.** Antes de abrir una rama se revisan `integration` y las ramas de los demás; si el equipo trabaja en `integration`, la rama sale de ahí, y lo ya hecho se integra con `git merge` (nunca rebase ni push forzado, `flujo-producto` B13). El 17-nov-2026 se construyó sobre `develop` la misma página que Gabriel ya tenía en `integration` y la simulación dio 6, 7 y 13 choques en monitoring.
- **B10 — Ciclo de retroalimentación obligatorio.** Al inicio y al cierre de cada desarrollo, mejora, análisis o definición, invocar a `em-orquestador-ux` y leer su [protocolo canónico](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) (resolver primero la versión local de ese skill o la fuente central). Sin informe de un agente de verificación previa distinto de quien construye, no empezar; sin sincronización comprobada, no declarar terminado. El orquestador conserva los formatos y dueños de artefactos; si falta el protocolo, detenerse y reportarlo.
- **B11 — Paridad KB-código obligatoria.** En cada cierre de front/documentación y antes
  del MR, invocar `paridad-diseno-desarrollo`, modo KB-CODIGO, siguiendo su
  [protocolo canónico](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/paridad-diseno-desarrollo/references/paridad-kb-codigo.md).
  Exigir ejecución sobre fuentes finales, configuración/cobertura revisada y exit 0;
  sin ello o con contradicciones pendientes, bloquear cierre y apertura del MR.

## Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «Pasó la suite; la KB se revisa después» | La suite no compara documentación y código; sin paridad comprobada se bloquean cierre y MR (B11). |
| «Es solo un cambio pequeño o un análisis; sincronizo después» | El inicio y el cierre del protocolo canónico son obligatorios; un pendiente de sincronización impide declarar terminado (B10). |
| «El usuario dijo "subimos", ya puedo fusionar y etiquetar» | Subir una rama no autoriza fusionar ni publicar (B1). |
| «El pipeline pasó, DEV ya está bien» | Un job de despliegue puede fallar aparte; comprobar DEV en vivo y los jobs. |
| «Lo mandamos directo a `develop` para que QA lo vea» | QA es el tramo de desarrollo; el nuestro termina en DEV (B9). |
| «Solo cambia el CSS, no hace falta versión» | Sin versión QA no despliega la imagen nueva (B4). |
| «Subo primero un lado de la pareja» | Con DS distinto el mapa deja de cargar (B3). |
| «Parto de `develop` como siempre» | Si el equipo trabaja en `integration`, partir de `develop` duplica trabajo y genera choques (B9). |
| «Creo la etiqueta para que se publique» | Las etiquetas ya no publican; la estable la publica César con `publish` en `main` (B5). |

## Señales de alerta

- Un producto fija un DS distinto del de su Shell o de su micro UI.
- Un MR pasa a fusionarse sin pipeline en verde o con conflictos.
- Una versión nueva que no cambió en los cinco sitios.
- Una rama de producto que no se llama `CLF_Feature_<n>` o que mezcla dos historias.
- Se asume el estado de una rama sin leer GitLab.
- Se abre una rama sin haber mirado `integration` ni las ramas de los demás desarrolladores.

## Formato de respuesta

- Al empezar, declarar en la primera línea el flujo elegido y los resultados de disponibilidad del GUARD.
- Al cerrar un paso, seguir `references/respuesta-de-cierre.md`: primera línea con el resultado, «Lo que hice:», «Lo que necesito de ti:» y «Lo siguiente…». Dentro de «Lo que hice» va lo verificado con cifras y estado real; lo que falta va en «Lo que necesito de ti» o en «Lo siguiente», con quién lo hace.
- Español, conciso, sin emojis decorativos. Lo no verificado se dice como tal.
