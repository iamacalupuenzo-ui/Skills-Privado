# Convenciones comunes de commits, MR y herramientas

## Commits

- Estilo del repositorio de producto: `[develop] : texto en español`, en minúsculas y sin punto final. El DS usa Conventional Commits (`fix(table-footer): …`, `feat(…)`, `docs(…)`).
- Cada commit termina con el trailer `Co-Authored-By:` del modelo que lo escribió (el que indique el entorno).
- Un commit por tema cuando se pueda; no mezclar la versión con el cambio funcional (la versión va en su propio commit).
- Si el repositorio etiqueta los commits con la historia (`feat(US<n>): …`, como `microui-monitoring`), **antes del primer commit** lee el título del issue en `collaboration` (proyecto 622) y su HU, y confirma que el trabajo pertenece a esa historia. Ejemplo: US121 = HU-07-03 «Visualizar, buscar y filtrar Unidades en el mapa»; US123 = HU-07-14 «Usar las herramientas generales del mapa». Si el trabajo cambia de historia, cambia de rama.
- Por qué: 10 commits de buscador y filtros (US121) quedaron como US123 en la rama de la 123. Separarlos después costó caro: `cherry-pick` y `revert` daban conflictos porque el código estaba entrelazado con el de Medir área.
- Si ya ocurrió, la técnica que funcionó:
  1. Respaldo: `git branch respaldo/<rama>-antes-reorden`.
  2. Desde el estado final, devolver los archivos exclusivos de la otra historia a su estado en la rama base (`git checkout <base> -- <archivo>`) y editar a mano los compartidos.
  3. Un commit por rama que liste en el mensaje los SHA originales que reemplaza.
  4. Comprobar que `git diff <tope-original> <tope-nueva>` da 0 líneas en la rama de arriba.
  5. Hacerlo antes del primer push: después, reescribir exige push forzado, que el guardia bloquea (`hooks-bloqueantes.md`).
- En ramas apiladas, cada rama pasa su propia suite antes de apilar la siguiente: una corrección de pruebas de la rama de abajo no va en un commit de la de arriba.

## Ramas

- **Productos de CL2:** `CLF_Feature_<n>` (también `CLF_BugFix_<n>` y `CLF_Task_<n>`), con `n` = IID del issue de la historia en collaboration (id 622). Es la convención del equipo, verificada en 72 repos de CL2 (`<producto>_<tipo>_<número>`; `CL2_` y `D_` son de otros productos). Una rama por historia; si comparten código, apiladas.
- **DS y knowledge-base:** `feature/<tema>` (o `fix/`, `docs/`, `ux/` en el KB).
- Productos: siempre desde `origin/integration`, y el MR solo a `integration` (regla de Enzo, 2026-12-16: nada directo a `develop`). DS y knowledge-base: desde `origin/develop`. Traer la rama base de forma explícita y `git fetch` antes de rebasar.
- No se trabaja ni se sube a `main`, `release` ni `integration`.

## Merge requests

- **Productos:** destino `integration` (DEV), revisor Luis (`lrodriguez`), `remove_source_branch: false` (la rama sigue para llegar a `develop`). Nunca un MR de `integration` a `develop`.
- **DS y knowledge-base:** destino `develop`, revisor César, `remove_source_branch: true`.
- Se crean por la API con `PRIVATE-TOKEN` desde `GITLAB_TOKEN`. **Título en ASCII** (la línea de comandos de Windows rompe los acentos); el **cuerpo** va en un archivo JSON UTF-8 con `curl --data-binary @archivo.json` o con `fetch` de Node.
- Contenido mínimo de la descripción: historia (enlace al issue), qué cambia, por qué, contrato propuesto si lo hay, **pareja** (con enlace), verificación con cifras reales, lo no verificado y la versión.
- Cuando dos MR van en pareja, abrirlos y luego editar cada descripción con el enlace del otro.

## Pruebas antes de publicar

- La suite completa del repo afectado, con salida filtrada (solo conteos y fallos): `npm run lint`, `npm run test:ci`, `npm run test:mock` y `npm run test:rules` si existen, y `npm run build`.
- Después de `ng test` o `ng build`, reiniciar los servidores locales (se rompen con chunks 404 o `ngDevMode is not defined`).

## Tokens y registro de paquetes

- `GITLAB_TOKEN` (variable de usuario de Windows, alcances `api` y `write_repository`) sirve para la API y `git`. No imprimirlo nunca.
- API: cabecera `PRIVATE-TOKEN`. `git` no la acepta: usar autenticación básica sin guardar el token, con `git -c credential.helper= -c "http.extraHeader=Authorization: Basic <base64 de oauth2:TOKEN>"`. GitLab es 14.2.1: no existe `/personal_access_tokens/self`.
- El servidor `project.comsatel.com.pe` resuelve a una IP interna: sin la VPN no responde.
- El `.npmrc` de los productos espera `GITLAB_NPM_TOKEN`; sin esa variable `npm install` responde 401. Usar `GITLAB_NPM_TOKEN="$GITLAB_TOKEN" npm install paquete@x.y.z --save-exact` solo para ese comando.

## Trampas de Windows

- Finales de línea: el repo normaliza a CRLF/LF; un `git status` lleno de `M` puede ser solo eso. `git add -A` normaliza y deja ver lo real.
- Scripts con comillas, acentos o `$` en `node -e` se corrompen: escribir un archivo `.cjs` y ejecutarlo.
- `sleep` largo y bucles de espera se bloquean: usar un script de Node que sondee, o la ejecución en segundo plano.
- Antes de compilar la librería del DS, detener el servidor del 4200 (`link-dist.mjs` falla con EBUSY).

## Delegar a otros agentes

Opcional, si el entorno tiene Orca: con `orquestacion-multi-harness`, no con la herramienta interna de agentes. Sin Orca, el trabajo se reparte como lo defina el equipo. El encargo va en un archivo y un mensaje de una línea que apunta a su ruta. A Codex se le piden solo las pruebas importantes del módulo y del mock, nunca la suite completa ni `ng build`; la suite completa la corre quien publica.
