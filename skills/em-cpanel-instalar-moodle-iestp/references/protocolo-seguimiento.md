# Protocolo SEGUIMIENTO

Refleja cada cambio (evaluación, subdominio, instalación, mensaje enviado) en los registros del
proyecto. Se hace después de cada cambio, no al final del día.

## Dónde se registra

| Registro | Ruta | Quién lo ve |
|---|---|---|
| Excel de estado | `Documents\Plataforma IESTP\01 Status\Plataforma IESTP - Módulos y estado por instituto.xlsx` | Solo Enzo |
| Repo espejo | `github.com/iamacalupuenzo-ui/estado-plataforma-iestp` (privado) | Enzo |
| Página de estado | `Estado.html` en el repo y `Estado por instituto.html` en `01 Status` | Enzo |
| Página para el equipo | `iamacalupuenzo-ui.github.io/plataforma-iestp-estado` (pública, noindex) | Equipo |
| Panel lateral | `plan-for-review.md` con casillas | Enzo, en la consola |

## Pasos

1. Respaldar el generador del Excel antes de editarlo y cambiar **todas** las hojas afectadas:
   estado por instituto, tareas, comunicaciones (mensajes «Por enviar») y datos pendientes.
2. Regenerar el Excel, recalcular con Excel y copiarlo a `01 Status` y al repo espejo.
3. Regenerar los derivados con los scripts del skill:
   - `py -3 scripts/md_estado.py <excel> <repo>/Estado por instituto.md`
   - `py -3 scripts/html_estado.py <excel> <repo>/Estado.html` (y la copia en `01 Status`)
   - `py -3 scripts/html_estado.py <excel> <clon>/index.html --publico` en el clon de
     `plataforma-iestp-estado` (GitHub Pages, público): solo estado y mensajes, sin correos
     personales, teléfonos, detalle del hosting, tareas internas, seguridad ni notas. Commit y push.
4. Commit en español en el repo espejo y push.
5. Marcar la casilla del instituto en el panel lateral.
6. Decir a Enzo qué guías o manuales cambian por este cambio, si alguno.

## Reglas del contenido

- Sin claves ni tokens en ningún registro.
- Los datos reales de REGISTRA no van al repo.
- Los mensajes a institutos se guardan en la hoja Comunicaciones como «Por enviar» y pasan a
  «Enviado» o «Atendido» solo cuando Enzo avisa.

## Riesgo conocido

El generador principal del Excel (`excel.py`) y `md.py` viven en una carpeta temporal de la
sesión y llevan datos de contacto. Si se pierden, el Excel se edita a mano. Conviene moverlos a
una carpeta durable fuera de los repos.
