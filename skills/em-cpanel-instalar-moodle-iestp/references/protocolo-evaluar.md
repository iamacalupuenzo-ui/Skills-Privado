# Protocolo EVALUAR

Evaluación completa del hosting de un instituto, en una sola pasada. Desde el 15/12/2026 incluye
siempre la prueba de extensiones (escritura temporal con cron, autorizada en todos los institutos).

## Entrada

Nombre del instituto con su `.env` completo. Comprobar con `campos.py <instituto>`; si falta un
campo, pedir solo ese campo y dar la ruta del archivo.

## Pasos

1. `py -3 scripts/evaluar.py <instituto> --json <scratchpad>/eval-<instituto>.json`
   - Si el token falla (401/403): el token está mal copiado o vencido. Pedirle a Enzo que lo
     regenere con el nombre **plataformaiestp**.
2. `py -3 scripts/veredicto.py <scratchpad>/eval-<instituto>.json` → LISTO, BLOQUEADO o INCOMPLETO.
3. Comparar con lo que declaró el instituto (plan, disco, subdominio) y anotar diferencias.
4. Revisar el dominio oficial y el subdominio pedido:
   - Si ya existe, ver su raíz y contenido (vacío o con algo del instituto).
   - DNS: dónde están los nameservers y si el registro A resuelve.
5. Si quedó INCOMPLETO por un error de la prueba, repetir solo la prueba; no informar a medias.

## Salida

Informe con `templates/informe-evaluacion.plantilla.md` (ejemplo en
`examples/informe-evaluacion-ejemplo.md`) y, si hay bloqueos o datos faltantes, el mensaje al
instituto con `references/mensajes-a-institutos.md`. Luego pasar a SEGUIMIENTO.

## Verificación

- La tarea cron de prueba quedó quitada y el log borrado (lo dice la salida del script).
- El veredicto cita números medidos, no lo declarado por el proveedor.
