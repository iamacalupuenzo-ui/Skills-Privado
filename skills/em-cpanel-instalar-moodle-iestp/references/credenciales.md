# Credenciales de los institutos

Leer antes de tocar cualquier archivo de credenciales o cuando Enzo pegue una clave en el chat.

## Dónde viven

- Un archivo por instituto: `~/Credenciales/plataforma-iestp/cpanel-<instituto>.env`
  (en la laptop de Enzo: `C:\Users\Enzo Macalupu\Credenciales\plataforma-iestp\`). Se cambia con
  la variable `IESTP_CREDENCIALES`.
- El `<instituto>` va en minúsculas con guiones: `julio-cesar-tello`, `fe-y-alegria-75`.
- Campos base: `CPANEL_URL`, `CPANEL_USUARIO`, `CPANEL_TOKEN`. Los scripts agregan
  `BD_MOODLE*` y `MOODLE_ADMIN_*` al instalar. El correo de avisos va en un archivo aparte
  (`correo-<instituto>.env`).
- Nunca van al repo, a Notion, a la bitácora, al Excel ni a un mensaje al instituto.
- `accesos-institutos.txt` no se lee.

## Cómo se leen

- Siempre con los scripts (`comun.py` arma la ruta por partes). Una guardia bloquea los comandos
  que leen `.env` en línea (`cat`, `grep`, `curl` con el archivo).
- Para saber qué falta: `campos.py <instituto>` dice «lleno» o «vacío», nunca el valor.
- Nunca imprimir tokens ni contraseñas, tampoco «solo los primeros caracteres».

## Archivo nuevo para un instituto

Crear el `.env` con los tres campos vacíos y darle a Enzo la ruta completa para que pegue los
datos. Recordarle siempre que el token de cPanel se llama **plataformaiestp**.

## Claves pegadas en el chat (regla del 15/12/2026)

Enzo ya no guarda las claves: las pega en el chat y el agente las guarda.

1. Guardarlas con un script o heredoc entre comillas simples que escriba en el `.env`, sin
   mostrarlas en la salida.
2. No repetirlas en la respuesta ni en resúmenes.
3. Avisar una vez que quedan en el historial del chat y que conviene rotarlas al cerrar el proyecto.

## Al cerrar el proyecto

Revocar los tokens `plataformaiestp` de cada cPanel y rotar las claves que pasaron por el chat.
