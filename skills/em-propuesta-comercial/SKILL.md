---
name: em-propuesta-comercial
description: >
  Prepara propuestas comerciales de enke a partir de lo que pide un cliente: define alcance,
  precio y condiciones, genera un PDF A4 de seis páginas con la marca y redacta el mensaje
  para enviarlo. Usar cuando pidan "haz una propuesta para este cliente", "cotiza este
  proyecto", "el cliente pide rebaja" o "firma la propuesta". No emite facturas ni
  recibos, no envía nada al cliente y no construye el sitio cotizado.
metadata:
  version: "0.1.0"
---

# Propuesta comercial de enke

Convierte el pedido de un cliente en una propuesta cerrada: un PDF y el mensaje que Enzo
envía.

## Verificación de arranque

1. `py -3 -c "import pymupdf"` responde y hay Chrome o Edge. Si no, `py -3 -m pip install pymupdf`.
2. Carpeta de propuestas: `E:/Empresa/Propuestas` (en otra máquina, pregunta). Cada cliente
   tiene su subcarpeta.
3. `contacto.json` en esa carpeta (nombre, cargo, whatsapp, correo, ruta de la firma). Si
   falta, pide los datos a Enzo y créalo. Nunca va en un repositorio.

## Modos

| Modo | Señales | Leer |
|---|---|---|
| `COTIZAR` | pedido nuevo de un cliente | `references/protocolo-cotizar.md` |
| `VERSIONAR` | rebaja, cambio de alcance o corrección | `references/protocolo-versionar.md` |
| `FIRMAR` | Enzo aprobó el monto | `references/protocolo-firmar.md` |

## Reglas de bloqueo

- **B1 — Leer antes de cotizar:** sin revisar la web y los términos del cliente no hay precio.
- **B2 — No inventar tarifas:** el precio sale de `references/tarifas.md` o de Enzo. Si no hay, pregunta.
- **B3 — Un solo total:** ningún precio por partida. Sin IGV ni facturas: recibo por honorarios.
- **B4 — Condiciones fijas:** seis páginas, validez de 3 días hábiles de Perú, pago 50/50.
- **B5 — Rebaja con recorte:** se baja el precio solo quitando alcance o soporte.
- **B6 — Firma solo con aprobación:** se firma cuando Enzo aprueba ese monto exacto.
- **B7 — Mirar cada página:** abre las seis imágenes antes de entregar.
- **B8 — Solo a Enzo:** el PDF y el mensaje se le entregan a él; él los envía.

## Cierre

Modo, ruta del PDF y de las imágenes revisadas, total, fecha de vencimiento, mensaje listo
para copiar y lo que falta de Enzo. Si una regla detuvo el trabajo, dilo en una línea.

## Referencias

- `references/reglas-comerciales.md`: redacción, precio y condiciones. Leer al redactar.
- `references/datos.md`: campos del JSON. Leer al armar `propuesta.json`.
- `references/mensajes.md`: mensaje de envío y respuesta a rebajas.
- `references/tarifas.md`: tarifas aprobadas por Enzo.
