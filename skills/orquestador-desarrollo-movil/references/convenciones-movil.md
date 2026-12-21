# Convenciones de commits, MR y herramientas (móvil)

## Commits

- Conventional Commits en español, en minúsculas y sin punto final: `feat(auth): …`, `fix(cs-button): …`, `docs: …`.
- Cada commit termina con el trailer de coautoría que indique el entorno de Claude Code.
- Un commit por tema cuando se pueda; no mezclar la versión con el cambio funcional.

## Ramas

- **La rama sale de la rama destino del MR** (Enzo, 2026-12-20). Antes, `git fetch`.
  - **App `flotas-movil`:** desde `origin/integration`, con el sufijo `-int` o el patrón del equipo (`CL2_Feature_320_int_ux`). En la app, `develop` e `integration` divergen: tienen casi el mismo contenido, pero con commits distintos (el equipo los pasa con *cherry-pick*). Una rama que sale de `develop` arrastra al MR decenas de commits ajenos.
  - **Biblioteca `mobile-ui-components`:** desde `origin/develop`; no tiene `integration`.
  - Si el trabajo de la app ya empezó desde `develop`, no se sube esa rama: se crea una nueva desde `origin/integration` y se pasan solo los commits propios con `git cherry-pick`. Luego se comprueba con `git diff --stat <rama-probada> <rama-int>` que solo cambian los archivos propios de `integration` (hoy, `env/qa.json`).
- Si el repositorio ya trae una rama `feature/US-…` creada para el cambio, se usa esa.
- No se trabaja ni se sube a `main` ni a `release`.

## Merge requests

- **Destino según el repositorio** (Enzo, 2026-12-13), siempre con `remove_source_branch: true` y César como revisor (`reviewer_ids: [91]`):
  - **App `flotas-movil`: a `integration` (DEV) y ahí termina nuestro trabajo.** `develop` (QA) lo lleva el equipo móvil; UX no abre ni fusiona MR a `develop` (Enzo, 2026-12-13). **Nada de la app va directo a `develop`:** Enzo es el responsable del front, y todo lo suyo (la app y las micro UI) entra por `integration`. Es el camino del equipo (`cl2_feature_us_120` !18 → !19, `CLF_Feature_Sprint10` !20 → !22, `CL2_Feature_320_int_*` !53, !59 y !61). La biometría (!23) se saltó `integration` y no se repite. Antes de abrir el MR, `git log --oneline origin/integration..HEAD` debe mostrar solo los commits propios.
  - **Biblioteca `mobile-ui-components`: a `develop`.** La controla UX: el agente fusiona tras validar y crea la etiqueta `flutter-vX.Y.Z` sobre el commit de la fusión. A César solo se le avisa (revisor para notificación); no se espera su aprobación.
  - El MR de la **app** a `integration` lo fusiona Enzo en la interfaz de GitLab (el hook de guardia bloquea la fusión por API). Antes de cerrar la tarea, leer el estado del MR: puede estar ya fusionado.
- Se crean por la API con la cabecera `PRIVATE-TOKEN` desde la variable `GITLAB_TOKEN`. El **cuerpo** va en un archivo JSON UTF-8 con `curl --data-binary @archivo.json`; el título, sin acentos si la terminal los rompe.
- Contenido mínimo de la descripción: qué cambia, impacto, dependencia con otro MR (con enlace), verificación con cifras reales y **lo no verificado**.
- Si el MR de la app depende del de la biblioteca, decirlo en la descripción: se fusiona primero la biblioteca y después se cambia el `ref`.

## Git por HTTP y el token

- `GITLAB_TOKEN` sirve para la API y para `git`. No imprimirlo nunca.
- La API acepta la cabecera `PRIVATE-TOKEN`; **`git` no**: usa autenticación básica. Sin guardar el token en la URL ni en la configuración:
  `git -c "http.extraHeader=Authorization: Basic <base64 de oauth2:TOKEN>" fetch|push|clone …`
- `flutter pub get` con una dependencia de Git privada llama a `git` por dentro. Para pasarle la cabecera sin escribirla en ningún archivo, usa variables de entorno solo para ese comando: `GIT_CONFIG_COUNT=1`, `GIT_CONFIG_KEY_0=http.extraHeader`, `GIT_CONFIG_VALUE_0=<cabecera>`.
- GitLab es 14.2.1: no existe `/personal_access_tokens/self`. El servidor responde solo por VPN.

## Código Flutter

- **StatelessWidget por defecto.** StatefulWidget solo si el widget guarda algo propio: un temporizador, un controlador (video, texto, animación), un `TapGestureRecognizer` o un valor que cambia. Si deja de necesitarlo, se vuelve a Stateless.
- **Keys donde Flutter las necesita:** hijos de `AnimatedSwitcher` que cambian de etapa (`ValueKey('splash')`, `'welcome'`, `'form'`) y elementos de listas que se reordenan o conservan estado (marcadores del mapa). No se pone Key a todos los widgets.
- **Keys para pruebas automatizadas (pendiente de adoptar, Enzo 2026-12-13):** en los flujos críticos, una `ValueKey` estable en cada control que se toca (`login-usuario`, `login-clave`, `login-ingresar`, `legal-casilla`, `legal-siguiente`, `legal-no-acepto`), para que `integration_test` y las grabaciones no dependan del texto visible. Al construir o tocar un flujo crítico, proponerlas.
- **No correr `dart fix --apply` sobre `lib/`**: migra las importaciones de `package:flutter/material.dart` a `material_ui`, que el proyecto no tiene, y rompe todo. Si se necesita, aplicar solo el arreglo puntual.

## Trampas de Windows

- En Git Bash, las rutas del teléfono (`/sdcard/...`) se convierten en rutas de Windows: anteponer `MSYS_NO_PATHCONV=1` a los comandos de `adb`.
- Scripts con comillas, acentos o `$` en `node -e` o en bloques largos de shell se corrompen: escribir un archivo y ejecutarlo.
- Un `| tail` al final de `flutter build` oculta el código de salida y puede encadenar un `adb install` con un APK viejo. Guardar la salida en un archivo, leer el código de salida y solo entonces instalar.
- Finales de línea: el repositorio normaliza con `.gitattributes`; un `git status` lleno de `M` puede ser solo eso. Los archivos pueden tener CRLF: un reemplazo de texto con `\n` no los encuentra; normalizar el salto antes de reemplazar.
- El APK de entrega es `arm64` (teléfonos) y el emulador es x86_64: instalado en el emulador se cierra al abrir. En el emulador se prueba con `flutter run`; el APK, en un teléfono.
- Un ajuste local para compilar en una PC (`kotlin.incremental=false`, versión de AGP) no se sube: dejarlo fuera del commit.

## Servicios externos

- Antes de cambiar un proveedor (mosaicos de mapa, fuentes, CDN), pedir una muestra con red y mirarla: CARTO devuelve «API KEY REQUIRED» sin clave con código 200, y las pruebas no lo detectan.

## Delegar a otros agentes

Opcional, si el entorno tiene Orca: con `orquestacion-multi-harness`, no con la herramienta interna de agentes. Sin Orca, el trabajo se reparte como lo defina el equipo.
