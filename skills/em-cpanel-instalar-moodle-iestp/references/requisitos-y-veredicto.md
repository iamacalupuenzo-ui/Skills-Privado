# Requisitos de Moodle 5.3 y veredicto

Leer en EVALUAR y antes de decir a Enzo que un instituto está listo o bloqueado.

## Requisitos

| Pieza | Exigido | Bloquea si |
|---|---|---|
| PHP | 8.3 u 8.4 (se instala con ea-php84) | No hay 8.3 ni 8.4; 8.5 no sirve |
| PHP-FPM | El sitio de Moodle con FPM si la cuenta lo usa en sus otros sitios | Sin FPM: error 500; lo activa el proveedor desde WHM (aviso en la evaluación, bloqueo en el instalador) |
| Base de datos | MariaDB 11.4 o superior | MariaDB 10.x o MySQL |
| Disco libre | 20 GB como mínimo (aviso bajo 30) | Menos de 20 GB libres |

Extensiones obligatorias: ctype, curl, dom, fileinfo, gd, hash, iconv, intl, json, mbstring,
openssl, pcre, simplexml, sodium, spl, xml, xmlreader, zip, zlib.
Opcionales (aviso, no bloqueo): opcache, exif, soap.

## ea-php frente a alt-php

En servidores CloudLinux hay dos familias. **ea-php** (EasyApache) suele venir completo;
**alt-php** (selector de CloudLinux) suele venir incompleto. La prueba revisa las dos y el
veredicto elige ea-php84 cuando está completo. Si solo alt-php tiene todo, se avisa: hay que
confirmar que el vhost lo tome.

## Cómo se decide

`scripts/requisitos.py` aplica las reglas; `scripts/veredicto.py <evaluacion.json>` lo hace
sobre una evaluación guardada:

- **LISTO**: nada bloquea. Se puede crear el subdominio e instalar.
- **BLOQUEADO**: algo depende del proveedor del hosting (versión, extensiones, disco). Se arma el
  mensaje al instituto para que lo pida a su proveedor.
- **INCOMPLETO**: falta la prueba de extensiones. No se informa resultado hasta correrla.

Lo que declara el plan contratado no cuenta: vale lo que mide el cPanel (casos reales: planes de
500 GB con 20 GB asignados).

## Datos que no bloquean la instalación

El correo de avisos (Google Workspace pide una contraseña de aplicación de 16 letras), REGISTRA,
el responsable y la biblioteca (un solo enlace para todos: https://www.digitaliapublishing.com/)
se completan después de instalar. El DNS sí bloquea: sin el registro A no hay SSL ni acceso.
