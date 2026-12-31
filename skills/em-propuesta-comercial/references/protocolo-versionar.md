# Modo VERSIONAR

Cada propuesta enviada queda intacta. Un cambio crea otra versión: `001`, `001-2`, `001-3`.

1. Copia el JSON anterior y sube `version`.
2. Actualiza `fecha` y anota en `anterior` el total previo y los cambios:

   ```json
   "anterior": { "total": 1500, "cambios": ["Soporte de 15 días en vez de 30", "Una ronda de ajustes en vez de dos"] }
   ```

3. **Rebaja (B5).** Ofrece recortar alcance o soporte a cambio y deja que Enzo elija. No le
   expliques al cliente que alguna parte es fácil: baja el valor de todo el trabajo.
4. Si cambia el soporte, las rondas o el alcance, actualiza `conceptos`, `alcance` y
   `condiciones` para que coincidan.
5. Quita `aprobacion`: el monto nuevo necesita otra aprobación.
6. Genera y revisa como en COTIZAR (pasos 6 a 8).
