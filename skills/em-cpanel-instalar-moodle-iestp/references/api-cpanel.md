# API de cPanel: llamadas y particularidades

Leer cuando un script falle, cuando haya que hacer una operación que los scripts no cubren o
cuando un servidor se comporte distinto. Todo va con el token por el puerto 2083.

## Índice

1. Llamadas que usan los scripts
2. Cron de una sola vez
3. Subdominios y DNS
4. Particularidades vistas en los hostings
5. Lo que no se hace

## 1. Llamadas que usan los scripts

| Para qué | Llamada |
|---|---|
| Disco | UAPI `Quota/get_quota_info` |
| Versión de la base | UAPI `Mysql/get_server_information` |
| PHP instalados / por vhost | UAPI `LangPHP/php_get_installed_versions`, `php_get_vhost_versions` |
| PHP de un vhost | UAPI `LangPHP/php_set_vhost_versions` (`version=ea-php84`) |
| Límites de PHP | UAPI `LangPHP/php_ini_set_user_basic_directives` (`type=vhost`) |
| Dominios | UAPI `DomainInfo/list_domains`, `single_domain_data` |
| Base y usuario | UAPI `Mysql/get_restrictions` (prefijo), `create_database`, `create_user`, `set_privileges_on_database` |
| Archivos | UAPI `Fileman/list_files`, `get_file_content`, `save_file_content` (POST), `upload_files` |
| Extraer, permisos, borrar | API2 `Fileman::fileop` (`extract`, `chmod`, `unlink`) |
| Crear carpeta | API2 `Fileman::mkdir` |
| Crear subdominio | UAPI `SubDomain/addsubdomain` |
| Mover la raíz de un subdominio existente | API2 `SubDomain::changedocroot` |
| SSL | UAPI `SSL/installed_hosts`, `SSL/start_autossl_check` |
| Cron | API2 `Cron::add_line`, `remove_line`, `listcron` |

## 2. Cron de una sola vez

Para lo que necesita la consola (`php -m`, `install.php`, `chmod -R`, `cfg.php`) sin SSH:
`Cpanel.cron_una_vez()` agrega una línea con candado (`test -f <lock> || …`), espera
`FIN <código>` en su log, quita la línea en un `finally` y confirma que ya no está.

- La línea puede contener claves mientras corre: nunca listar el cron en pantalla.
- El log se sanitiza antes de mostrarlo.
- Si el script se corta, revisar con `listcron` (sin imprimir comandos) que no quede la línea.

## 3. Subdominios y DNS

- Se crean con `crear_subdominio.py`, raíz `<sub>/moodle/public` y PHP ea-php84.
- Algunos servidores fuerzan la raíz dentro de `public_html/`. Entonces la `<base>` para
  instalar es `public_html/<fq>`.
- Si el subdominio ya existe (lo creó el instituto), no se recrea: `instalar.py` mueve la raíz
  con `changedocroot` en el paso 3, solo si la carpeta está vacía o es nuestra.
- DNS en el mismo hosting (nameservers del proveedor): el registro A se crea solo.
- DNS en Cloudflare u otro panel: lo crea el instituto. Pedir un registro A `<sub>` a la IP que
  da `single_domain_data`, en modo «solo DNS» (nube gris) para que funcione AutoSSL.
- Un comodín `*` en Cloudflare ya resuelve el subdominio.

## 4. Particularidades vistas en los hostings

- El `getaddrinfo` de Python a veces falla en dominios `.edu.pe`: usar la IP de `nslookup`.
- `install.php` de Moodle 5.3 pide `max_input_vars` ≥ 5000: se pasa con `-d` en la línea.
- MariaDB 11.4+ crea la base con `utf8mb4_uca1400_ai_ci`; se cambia a `utf8mb4_unicode_ci`
  antes de instalar y en `config.php`.
- La consola de Windows usa cp1252: `comun.py` fuerza UTF-8 en la salida.
- El `.htaccess` de la carpeta base no se aplica por el subdominio en la mayoría de servidores
  (sí en Arpynet): el bloque de protección va también en `<base>/moodle/public/.htaccess`.
- WHM (puerto 2087) casi nunca está disponible con el token de cuenta; no es necesario.

## 5. Lo que no se hace

- Vaciar la papelera, borrar archivos que no sean nuestros o tocar la web principal.
- Tocar subdominios, bases o cuentas de correo del instituto.
- Usar los accesos del instituto a REGISTRA o Google Workspace sin autorización de Enzo.
