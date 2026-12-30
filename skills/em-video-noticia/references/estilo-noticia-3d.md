# Estilo: noticia explicada en 3D

**Estado:** aprobado por Enzo el 2026-12-30, con los subtítulos más pequeños y bajos.

**Cuándo:** explicar un suceso físico (desborde, colapso, obra) en unos 50 s.

**Código de referencia:** repo privado
https://github.com/iamacalupuenzo-ui/laboratorio-shorts, carpeta
`pruebas/01-hyperframes/` (`v2/codigo/` render, `v3/montaje5.py` montaje).

## Imagen
- Blender con Cycles en GPU: modelo a partir de fotos reales, cámara que se acerca, vista
  por partes, partículas de agua y contorno verde sobre el elemento explicado.
- Dos instancias de Blender a la vez rinden más en una GPU de 8 GB. La v2 (49,8 s,
  720x1280) tardó 44 min; el montaje, pocos minutos.

## Intro
Fondo negro, ojitos blancos (`references/intro.md`).

## Textos (Libre Franklin, licencia OFL)
- Etiquetas: punto azul #183EEB, línea que crece y caja blanca con texto oscuro, peso 600.
  Máximo dos a la vez.
- Titular de apertura: cajas blancas con texto oscuro, peso 700.
- Subtítulo: blanco, 30 px sobre 720, borde negro suave (2 px, 67 %) y sombra, centrado
  cerca del 83 % de la altura (como los reels de Yape; la interfaz de la red puede tapar la parte baja).

## Voz y sonido
- Qwen3-TTS VoiceDesign, local: narrador masculino sereno, español latinoamericano con
  acento peruano leve.
- Música CC0 (FreePD), baja y atenuada bajo la voz; agua y derrumbe sintetizados.

## Corregido por Enzo
- Subtítulos a 48 px al 72 % y luego a 38 px al 77 % se veían grandes: pequeños, abajo y legibles.
- Sin avisos arriba tipo «Recreación animada».
- Verificar con fotos y noticias todo lo que se cayó antes de modelar.

## Por mejorar
Agua y terreno aún se ven artificiales; animación de etiquetas y voz sin aprobar.
