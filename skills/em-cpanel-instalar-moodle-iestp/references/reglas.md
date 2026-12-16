# Reglas de bloqueo, atajos y alertas

Leer antes de escribir en un hosting y antes de cerrar.

## Reglas de bloqueo

- **B1 — Secretos**: nunca imprimir, repetir ni registrar tokens o claves; se leen y escriben
  solo con los scripts. Una clave expuesta obliga a rotarla en ese hosting.
- **B2 — Solo lo nuestro**: escribir solo en la carpeta del aula, `<sub>-moodledata`, la base
  `<prefijo>aula` y tareas cron temporales. Nunca tocar la web, otros subdominios, bases o
  correos del instituto, ni vaciar la papelera.
- **B3 — Evaluación completa**: no dar veredicto sin la prueba de extensiones (INCOMPLETO no es
  LISTO).
- **B4 — Instalar con autorización y LISTO**: instalar solo con veredicto LISTO, DNS resuelto o
  anotado como pendiente, y autorización de Enzo para ese instituto.
- **B5 — Cron limpio**: cada tarea temporal se quita y se confirma; nunca listar el cron en
  pantalla porque la línea de instalación lleva claves.
- **B6 — Mensajes sin incumplimiento**: los textos al instituto no muestran retrasos o fallas
  de la empresa ni dicen «instalada» mientras haya pruebas.
- **B7 — Seguimiento inmediato**: cada cambio se refleja en el Excel (todas sus hojas), la
  página de estado y el repo espejo antes de pasar al siguiente instituto.
- **B8 — Medido, no declarado**: el veredicto usa lo que mide el cPanel, no lo que dice el plan.

## Atajos previsibles

| Atajo | Realidad |
|---|---|
| «Muestro los 4 primeros caracteres del token para confirmar» | Sigue siendo exponerlo (B1); confirma con `campos.py`. |
| «La papelera está llena, la vacío» | Puede tener archivos del instituto (B2). |
| «PHP está en 8.4, no hace falta probar extensiones» | alt-php suele venir incompleto (B3). |
| «Instalo y el DNS lo vemos luego» | Se puede instalar, pero sin SSL no se da por terminado (B4). |
| «Actualizo el Excel al final del día» | Enzo revisa el estado en cualquier momento (B7). |
| «El plan dice 500 GB, entonces hay disco» | Hubo cuentas con 20 GB asignados (B8). |

## Señales de alerta

- Una salida de script muestra algo que parece una clave: detener y rotar.
- «OJO, sigue en el cron»: quitar la línea antes de seguir.
- La raíz actual del subdominio tiene archivos que no son nuestros.
- Un `.env` tiene campos vacíos o una contraseña que el instituto marcó como mala.
