# Modo FIRMAR

1. Confirma que Enzo aprobó **ese monto** en la conversación. «Se ve bien» sobre el diseño no
   es aprobar el monto.
2. Agrega al JSON `"aprobacion": { "monto": <total>, "fecha": "AAAA-MM-DD" }`.
3. Firma: la ruta está en `contacto.json` (`firma`). Si no existe, Enzo firma desde el
   teléfono con `E:/Empresa/Propuestas/Firma/firmar.py <ip> <puerto> <archivo-token> <salida.png>`
   por la red privada.
4. Genera con `--firma <firma.png>`. Sale un PDF aparte, «- firmada».
5. Abre `revision-NNN-firmada/pagina-6.png`: la firma no toca el logo ni tapa texto. Revisa
   también las otras cinco.
6. Entrega solo a Enzo. No copies la firma a ningún repositorio ni carpeta compartida.
