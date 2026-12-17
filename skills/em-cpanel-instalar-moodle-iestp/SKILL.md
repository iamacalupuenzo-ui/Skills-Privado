---
name: em-cpanel-instalar-moodle-iestp
description: >
  Evalúa, prepara e instala Moodle 5.3 en el cPanel de cada IESTP del proyecto Plataforma IESTP:
  evaluación completa del hosting (disco, MariaDB, PHP y extensiones) con veredicto, creación del
  subdominio, instalación con el paquete del proyecto por la API de cPanel, pruebas de seguridad
  y seguimiento en el Excel, la página de estado y el repo espejo, con los mensajes al instituto.
  Usar cuando pidan "evalúa el hosting de <instituto>", "valida las credenciales de <instituto>",
  "crea el subdominio aula", "instala Moodle en <instituto>" o "actualiza el estado de los
  institutos". No diseña el tema ni los manuales (eso es del repo plataforma-educativa).
metadata:
  version: "1.3.0"
---

# cPanel: instalar Moodle en los IESTP

Lleva a cada instituto de «credenciales recibidas» a «plataforma en pruebas» con los scripts de
`scripts/`, sin exponer claves ni tocar lo que es del instituto. Enzo ve el avance en el Excel,
la página de estado y el panel lateral.

## Verificación de arranque

1. El `.env` del instituto existe y tiene sus campos: `py -3 scripts/campos.py <instituto>`.
2. Para instalar: paquete en `IESTP_PARTES` y plantillas `IESTP_HTACCESS` e `IESTP_HTACCESS_PUBLIC` (rutas en `scripts/comun.py`).
3. Para seguimiento: el Excel en `01 Status` y el clon del repo `estado-plataforma-iestp`.
4. Si falta algo, detener solo esa operación y decir qué falta y su ruta.

## Detección de modo

Declarar el modo en la primera línea. Leer su protocolo antes de actuar.

| Modo | Señales | Leer |
|---|---|---|
| `EVALUAR` | «evalúa», «valida las credenciales», «revisa el hosting» | `references/protocolo-evaluar.md` |
| `INSTALAR` | «crea el subdominio», «instala», «retoma la instalación» | `references/protocolo-instalar.md` |
| `SEGUIMIENTO` | «actualiza el estado», «ya envié el mensaje», tras cada cambio | `references/protocolo-seguimiento.md` |

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al tocar credenciales o si Enzo pega una clave | `references/credenciales.md` |
| Al decidir LISTO o BLOQUEADO | `references/requisitos-y-veredicto.md` |
| Si una llamada falla o el servidor es distinto | `references/api-cpanel.md` |
| Al redactar para un instituto | `references/mensajes-a-institutos.md` |
| Antes de escribir en un hosting y al cerrar | `references/reglas.md` |

## Validación

```bash
py -3 scripts/veredicto.py <evaluacion.json>     # LISTO sale con 0
py -3 -m unittest discover -s tests              # pruebas del veredicto
```

## Reglas de bloqueo

Detalle en `references/reglas.md`.

- **B1** — Nunca imprimir ni registrar tokens o claves; solo los scripts los leen.
- **B2** — Escribir solo en el aula, su moodledata, su base y cron temporal; nunca vaciar la papelera.
- **B3** — Sin prueba de extensiones no hay veredicto.
- **B4** — Instalar solo con LISTO y autorización de Enzo para ese instituto.
- **B5** — Toda tarea cron temporal se quita y se confirma; nunca listar el cron.
- **B6** — Los mensajes al instituto no muestran incumplimientos ni dicen «instalada» en pruebas.
- **B7** — Cada cambio va al Excel, la página de estado y el repo antes del siguiente instituto.
- **B8** — El veredicto usa lo medido en el cPanel, no lo declarado en el plan.

## Cierre

Por instituto: veredicto o resultado de instalación con sus comprobaciones HTTP, mensaje
preparado si hace falta, registros actualizados y qué necesita Enzo (DNS, datos, autorización).
Recordar el nombre del token, **plataformaiestp**, cada vez que Enzo deba crear uno.
