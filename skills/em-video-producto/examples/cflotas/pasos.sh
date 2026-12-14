# Pasos de la toma de C-Flotas (APK de prueba, cuenta demo). Se ejecuta con:
#   PAQUETE=<paquete de la app> APK=<ruta.apk> SALIDA=tomas SCRCPY=<scrcpy.exe> \
#   bash scripts/toma_telefono.sh grabar examples/cflotas/pasos.sh
# Las coordenadas salen del ensayo (toma_telefono.sh ensayo) en un teléfono de 1080 × 2400.
abre; sleep 8.5; marca portada; pausa 1.2 1.6
dedo 540 2028 ingresar; pausa 1.4 1.8; marca formulario
dedo 540 1143 usuario; pausa 0.7 0.9; teclea demo; pausa 0.5 0.7
dedo 468 1051 clave; pausa 0.5 0.7; teclea demo123; pausa 0.7 0.9
atras; pausa 0.6 0.8; dedo 540 2112 ingresar
espera 'Documento 1 de 2' 15 || corta; pausa 1.6 2.0; marca terminos
desliza 540 1100 540 760 650; pausa 1.4 1.7
dedo 540 2070 siguiente-sin-marcar; pausa 1.8 2.2           # muestra la validación de la casilla
dedo 540 1860 casilla; pausa 0.9 1.1; dedo 540 2070 siguiente
espera 'Documento 2 de 2' 10 || corta; pausa 1.6 2.0; marca privacidad
desliza 540 1100 540 800 650; pausa 1.2 1.5
dedo 540 1860 casilla; pausa 0.9 1.1; dedo 540 2070 ingresar
espera 'huella o rostro\?' 20 || corta; pausa 2.0 2.4; marca hoja-huella
dedo 540 2070 activar; espera 'Confirme su contraseña' 10 || corta; pausa 1.0 1.3
dedo 468 1105 confirmar-clave; pausa 0.6 0.8; teclea demo123; pausa 0.7 0.9
dedo 540 1333 continuar; marca DEDO-1; printf '\a>>> PON EL DEDO (1)\n'
espera 'Menú principal' 150 || corta; pausa 3.0 3.4; marca mapa
desliza 700 900 560 1050 700; pausa 1.6 2.0
dedo 898 2280 perfil; pausa 1.8 2.2; marca perfil
dedo 540 2029 terminos-y-privacidad; pausa 1.6 1.9
dedo 540 535 terminos; pausa 2.2 2.6; marca documento
desliza 540 1500 540 900 700; pausa 1.6 2.0
atras; pausa 1.2 1.5; atras; pausa 1.5 1.8
dedo 300 2147 cerrar-sesion                                   # 50 px sobre su centro: lo tapa la barra inferior
espera 'Continuar con huella o rostro' 20 || corta; pausa 2.4 2.8; marca dos-opciones
p=$(centro 'Continuar con huella o rostro.*'); set -- $p; dedo $1 $2 continuar-huella; marca DEDO-2; printf '\a>>> PON EL DEDO (2)\n'
espera 'Menú principal' 150 || corta; pausa 3.5 4.0; marca fin
