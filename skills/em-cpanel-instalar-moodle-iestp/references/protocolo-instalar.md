# Protocolo INSTALAR

Instala Moodle 5.3 con el paquete del proyecto en el subdominio del instituto. Requiere la
autorización de Enzo para instalar en ese instituto (la del 15/12/2026 cubre a los que estaban
listos ese día; un instituto nuevo necesita la suya).

## Índice

1. Condiciones para empezar
2. Preparar
3. Instalar
4. Si algo falla
5. Pruebas después de instalar
6. Salida

## 1. Condiciones para empezar

- Veredicto **LISTO** con prueba de extensiones (si no, primero EVALUAR).
- Subdominio creado y con DNS que resuelve a la IP del hosting. Sin DNS no hay SSL: se puede
  instalar, pero no se da por terminado.
- Paquete en `IESTP_PARTES` (`moodle-parte-01..06.zip`, unos 168 MB; commit del tema anotado en
  el repo plataforma-educativa) y plantillas `htaccess-aula.txt` y `htaccess-dominio-principal.txt`
  de la guía H1.
- El correo de avisos, REGISTRA y el responsable no bloquean: se configuran después.

## 2. Preparar

1. Si no existe el subdominio: `py -3 scripts/crear_subdominio.py <inst> <dominio> [aula]`.
   Anotar la raíz que devolvió: si el servidor la forzó a `public_html/…`, esa es la `<base>`.
2. `py -3 scripts/instalar.py <inst> <fq> <base> "<Nombre>" --solo-revisar` muestra home, raíz
   actual y objetivo, prefijo de la base y PHP. No escribe nada.
   - Si la raíz actual tiene contenido del instituto, detenerse y consultar a Enzo.

## 3. Instalar

```bash
py -3 scripts/instalar.py <inst> <fq> <base> "<Nombre>" > <scratchpad>/inst-<inst>.log 2>&1
```

Correrlo en segundo plano; tarda de 10 a 20 minutos (la subida depende del hosting). Se pueden
correr varios institutos en paralelo porque cada uno usa su propio cPanel. Conviene probar
primero uno solo cuando cambia el paquete o el script.

| Paso | Qué hace |
|---|---|
| 1 | Carpeta `<sub>-moodledata` (0750) y base `<prefijo>aula`; la clave va al `.env` |
| 2 | Sube las 6 partes, verifica tamaños, extrae, borra los zip y comprueba archivos clave |
| 3 | Raíz `<base>/moodle/public`, ea-php84, límites de PHP, `.htaccess` de la carpeta base y bloque de protección en `<base>/moodle/public/.htaccess` |
| 4 | Colación utf8mb4_unicode_ci e `install.php` por cron; clave del admin al `.env` |
| 5 | `config.php` (colación, `preventexecpath`, `routerconfigured`), permisos y 0440 |
| 6 | Tema iestp, color #0f6cbf, bloqueo tras 5 intentos, sin autorregistro, hora de Lima (America/Lima), bienvenida de la página de acceso y cron de Moodle |
| 7 | AutoSSL y pruebas de seguridad (sección 5) |

## 4. Si algo falla

- Leer el log; retomar con `--desde <paso>`. Cada paso revisa lo hecho antes de repetirlo.
- Paso 2 con reintentos de subida: el hosting limita el tamaño o el tiempo; volver a correr.
- Paso 4 sin `FIN 0`: leer `instalar.log` en la carpeta de datos con
  `Fileman/get_file_content` (ya sanitizado). Si la base quedó a medias, no borrarla sin consultar.
- «la base ya existe y no está en el .env»: alguien la creó; no se toca, consultar a Enzo.
- Después de un corte, confirmar que no quedó ninguna línea temporal en el cron.
- **Instalación a medias** (Huaycán, 16/12/2026): si `install.php` falla en la revisión del entorno
  (por ejemplo, falta intl), el `config.php` ya quedó escrito y volver a correr el paso 4 no sirve.
  Cuando el servidor cumpla: `ALTER DATABASE <base> utf8mb4_unicode_ci`, pasar la colación del
  `config.php` de `general_ci` a `unicode_ci` y terminar con `admin/cli/install_database.php
  --agree-license --lang=es --adminuser --adminpass --adminemail --fullname --shortname` por cron
  temporal. Luego seguir `--desde 5`.
- **Cron con `invaliddatarootpermissions`** (Seoane, 16/12/2026): en un servidor que comparten varias
  cuentas, `/tmp/requestdir` lo crea la primera instalación y las demás no pueden escribir. El paso 5
  agrega `$CFG->localrequestdir = $CFG->dataroot . '/localrequest';` al `config.php`. En una
  instalación anterior, agregarlo con un script guardado en la carpeta de datos y ejecutado por cron
  temporal (cPanel rechaza líneas de cron con esas comillas), volver a 0440 y comprobar `CRON 0s`.
- **Cron temporal sin `FIN`**: confirmar que la línea se agregó (`linekey` no vacío) antes de esperar.
- **Error 500 sin log de PHP y `Permission denied` en `public/config.php`** (Villa María, 16/12/2026):
  el subdominio quedó con PHP 8.4 sin PHP-FPM y el resto de la cuenta usa FPM con 8.5; Apache lo atiende
  con otra versión y otro usuario. Desde cPanel no se activa: pedir al proveedor PHP-FPM para 8.4
  (WHM > MultiPHP Manager). El paso 0 del instalador y `crear_subdominio.py` ya lo revisan; el
  instalador se detiene salvo `--sin-fpm` con autorización de Enzo.
- **Usar siempre `scripts/instalar.py` de este skill.** La copia de
  `Documents\Plataforma IESTP\06 Herramientas\instalar.py` quedó atrasada: el 16/12/2026 se usó en
  Fe y Alegría 61 y no puso el bloque en `moodle/public` (lib/upgrade.txt daba 200 y faltaba HSTS).
  Ahora esa copia solo llama a la del skill.

## 5. Pruebas después de instalar

El paso 7 las corre y dice «ok» o «FALLA» en cada una:

| Prueba | Esperado |
|---|---|
| Login con certificado válido | 200 (si solo da 200 sin validar: falta AutoSSL o DNS) |
| Cabecera `Strict-Transport-Security` en el login | Presente |
| `/lib/upgrade.txt` | 404 |
| `/composer.json` | 404 |
| `/config.php` | 200 con 0 bytes |
| Web principal del instituto | 200 (no la rompimos) |
| Código de Moodle desde la web principal (base dentro de `public_html`) | 403 |

Si faltan HSTS o `lib/upgrade.txt` da 200, el `.htaccess` de `moodle/public` no tiene el bloque:
volver a correr `--desde 3`. Después, entrar como admin una vez y revisar Notificaciones del sitio
sin cambiar nada más.

### Por qué hay dos .htaccess

El `.htaccess` de la carpeta base protege el acceso por la web principal. En 6 de 7 servidores
(15/12/2026) no se aplica a las peticiones que llegan por el subdominio, porque la raíz del
subdominio está más abajo. Por eso el paso 3 agrega también el bloque de
`htaccess-dominio-principal.txt` dentro de `moodle/public`, con la primera línea cambiada a
«# Moodle IESTP: protección dentro de la raíz del subdominio.». Se agrega al final de lo que haya
y no se duplica: si ya contiene «Moodle IESTP», no se toca.

## 6. Salida

Estado «Instalada (en pruebas)» en SEGUIMIENTO. Al instituto se le dice que se están
ejecutando pruebas, no que ya está instalada. La clave del admin queda en el `.env`; no se
muestra.
