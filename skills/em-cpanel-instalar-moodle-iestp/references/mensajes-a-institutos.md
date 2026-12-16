# Mensajes a los institutos

Leer antes de redactar cualquier texto que vaya a ver un instituto.

## Reglas de contenido

- **Nada que deje ver que la empresa no está cumpliendo.** El instituto lee el mensaje: no
  mencionar retrasos propios, errores nuestros ni tareas internas.
- Cuando ya está instalado, decir que **se están ejecutando pruebas**, no que ya está instalada.
- Pedir lo que depende del instituto o de su proveedor con datos medidos: «el plan indica 500 GB,
  pero la cuenta tiene asignados 20 GB (14 GB libres). La plataforma necesita como mínimo 20 GB
  libres…».
- Un mensaje por instituto con todo lo que falta, en una sola lista; no pedir de a poco.
- Nunca incluir claves, tokens ni rutas internas.
- Español neutro con tuteo o usted según el canal (correo formal: usted).

## Qué se suele pedir

| Tema | Pedido |
|---|---|
| Proveedor | Subir a MariaDB 11.4+, habilitar PHP 8.4 con sus extensiones, ampliar disco |
| DNS | Registro A `<sub>` → IP del hosting, en «solo DNS» si es Cloudflare |
| Correo de avisos | Cuenta y contraseña de aplicación (Google Workspace) o datos SMTP del hosting |
| Datos | Subdominio elegido, responsable con correo y celular, acceso a REGISTRA |

## Entrega

En el chat, cada mensaje va en un bloque de código para copiar, con destinatario y asunto
arriba. En el Excel, en la hoja Comunicaciones como «Por enviar». Plantilla en
`templates/mensaje-instituto.plantilla.md`.
