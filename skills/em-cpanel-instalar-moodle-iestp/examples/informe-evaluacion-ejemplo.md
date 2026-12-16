# Evaluación de hosting — Instituto Bloqueado (15/12/2026)

**Veredicto:** BLOQUEADO

| Pieza | Medido | Estado |
|---|---|---|
| Disco | 20 GB, 9,6 GB libres | bloqueo: mínimo 20 GB libres |
| Base de datos | MariaDB 10.6.21 | bloqueo: se necesita 11.4 o superior |
| PHP | 8.1, 8.2 y 8.3; se usaría ea83 | ok, pero no hay 8.4 |
| Extensiones | en ea83 faltan intl, sodium y zip | bloqueo |

**Dominio y subdominio:** iestpbloqueado.edu.pe; aula.iestpbloqueado.edu.pe existe sin DNS.
**Diferencias con lo declarado:** el plan dice 500 GB; la cuenta tiene 20 GB asignados.
**Pendiente del instituto:** pedir al proveedor MariaDB 11.4, PHP 8.4 con intl, sodium y zip, y
ampliar el disco; crear el registro A de aula.
**Siguiente paso:** enviar el mensaje N° 26 (en Comunicaciones como «Por enviar»).

Salida de `veredicto.py examples/evaluacion-bloqueada.json`, que respalda la tabla:

```text
instituto-bloqueado: BLOQUEADO (PHP ea83)
  BLOQUEO disco: 9.6 GB libres; se necesitan al menos 20 GB
  BLOQUEO base de datos: MariaDB 10.6; se necesita 11.4 o superior
  BLOQUEO extensiones: en ea83 faltan intl, sodium, zip
```
