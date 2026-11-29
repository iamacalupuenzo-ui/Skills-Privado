# Armar el encargo (modo BAJAR)

## Índice

1. Para qué sirve el encargo
2. Qué leer y en qué orden
3. Clasificar lo que se lee
4. Qué va por pantalla
5. Datos simulados
6. Antes de entregarlo

## 1. Para qué sirve el encargo

`angular-product-builder` conoce el código, pero no las historias. El PRT (Prototype Build Plan) le
dice, pantalla por pantalla, qué construir, sin que tenga que leer UXR, FLW y HU. Es el mismo
documento que después registra la verificación (`verificar-lo-construido.md`), así que se crea
una vez por paquete o por corte y se actualiza.

Precedente en la KB: PRT-002 (encargo de Restricción por IP) y PRT-003 (registro de lo construido).
El formato actual junta los dos en un solo documento.

## 2. Qué leer y en qué orden

1. **La SCR de cada pantalla.** Es la fuente: estados requeridos, componentes, textos y
   `a11y_requirements`. El resto aporta trazabilidad y no autoriza cerrar preguntas.
2. **El FLW:** pasos, ramas, permisos y a qué pantalla lleva cada acción.
3. **La UXS del paquete:** el veredicto para Desarrollo, las preguntas abiertas y su responsable.
4. **Los DEC del paquete** (`decisions/ux-ui/decisiones/` y, en los antiguos, `design/decisiones/`):
   lo que ya decidió Enzo y si aplica ahora o es mejora futura (`applies: future`).
5. **El repositorio destino** (Shell y micro UI): su `AGENTS.md`, la versión del DS que fija y si ya
   hay algo construido. Si el front ya existe, manda lo construido y el PRT dice qué falta.
6. **El piloto:** el producto que ya resolvió el patrón. Se abre corriendo para comparar.

## 3. Clasificar lo que se lee

| Tipo | Qué se hace |
|---|---|
| Decidido por la fuente (SCR, FLW, UXR o DEC aprobado) | Se construye tal cual |
| Decidido por Enzo, pendiente del PO | Se construye y se cita su DEC o pregunta |
| Abierto (pregunta sin respuesta) | Se construye la opción más simple y reversible; la pregunta va al PRT, nunca a la pantalla (B3) |
| Contradice la fuente | Se registra como desvío en un DEC antes de construir (B4) |
| Mejora futura (`applies: future`) | No se construye; se cita para que nadie la aplique por error |

## 4. Qué va por pantalla

Una subsección `### SCR-NNN — <nombre>` por pantalla, con:

- **Estados:** todos los `required_states` de la SCR, sin los que terminan en `-no-aplica`. Cómo se
  muestra cada uno sale de `estados-de-pantalla.md`. `validar_prt.py --kb` falla si falta uno (B5).
- **Reglas:** las de negocio que cambian la pantalla (permisos, herencia, límites), con su ID.
- **Componentes del DS:** los que nombra la SCR. Los que no existen se buscan en `GAPS.md`; si no
  están, se detiene y se pregunta (regla del repositorio del DS).
- **Textos:** los de la SCR. Un texto provisional se marca en el PRT, no en la interfaz.
- **Dónde va:** micro UI, ruta y lugar en el Shell.

## 5. Datos simulados

El prototipo corre con el mock BFF del Shell. El PRT dice qué datos necesita cada pantalla y qué
rutas del mock usa. Si el mock no cubre una ruta, se propone «contrato propuesto, solo del mock» y
el contrato real se escribe como «lo define Desarrollo». No se inventan endpoints de producción.

## 6. Antes de entregarlo

1. `validar_prt.py <PRT> --kb <kb>` sin errores.
2. Cada pregunta abierta tiene responsable (PO, Arquitectura, UX, DS).
3. El PRT queda en `design/plan/` de la rama de diseño del paquete. Subirlo a la KB necesita la
   autorización de Enzo (B9).
4. Se entrega a `orquestador-desarrollo`, que decide rama y orden y llama a `angular-product-builder`.
