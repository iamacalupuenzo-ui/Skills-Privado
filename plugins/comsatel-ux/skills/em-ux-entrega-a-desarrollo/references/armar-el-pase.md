# Armar el pase

## Índice

1. Antes de empezar
2. Pasos
3. Qué necesita un desarrollador de cada pantalla
4. Si el pase no está listo
5. Después de la revisión

## 1. Antes de empezar

- El paquete tiene su UXS (`em-ux-especificacion`). Sin UXS no hay HOF: se pide primero.
- Cada pantalla tiene un prototipo: en código (ramas de Shell y micro UI) o en Figma.
- Se trabaja en la rama de diseño del paquete en la KB, nunca en `develop`.

## 2. Pasos

1. Leer la UXS: su alcance, la matriz de trazabilidad, las preguntas abiertas y la preparación
   por consumidor.
2. Por cada SCR del paquete, leer su `validation`: el Validado (código) o `validation.figma`.
3. Correr `validar_hof.py --kb` sobre un borrador con las pantallas: los avisos muestran la
   preparación calculada de cada una.
4. Escribir el HOF con la plantilla. `result` toma el peor valor de las pantallas y de las
   preguntas; nunca uno mejor que el calculado.
5. Cada cosa que falta va a la tabla de bloqueos o condiciones, con su dueño.
6. Validar: `validar_hof.py <HOF> --kb <kb>` sin errores y `audit_ux.py <kb> --compuerta G7`.
7. Dejar `human_review: {status: pending}` y avisar a Enzo.

## 3. Qué necesita un desarrollador de cada pantalla

| Qué | De dónde sale |
|---|---|
| Dónde está el prototipo y qué versión | `iteration.version` o `validation.figma` de la SCR |
| Qué estados construir | `required_states` de la SCR y lo que no se vio en el prototipo |
| Qué componentes usar y qué falta | `components` de la SCR y GAPS.md del DS |
| Qué datos simula el prototipo | Los servicios simulados del Shell y la micro UI; el contrato lo fija Desarrollo |
| Qué decisiones respetar | DEC enlazadas en la SCR y en la UXS |
| Qué falta de accesibilidad | El ARP de la pantalla o «se evalúa sobre lo construido» |

Si un dato no está en la KB, se escribe «lo define Desarrollo» o se lleva a una pregunta abierta;
no se inventa un contrato.

## 4. Si el pase no está listo

NOT_READY no se corrige en el HOF: se devuelve al dueño.

| Falta | Dueño |
|---|---|
| Prueba de Enzo en el navegador o la captura | `ux-a-desarrollo` (modo VERIFICAR, PRT) y Enzo |
| ARP que no pasa o no existe | `em-ux-accesibilidad`; si el hallazgo es del DS, `flujo-ds` |
| Estado sin construir o desvío sin registrar | `orquestador-desarrollo` para construirlo; `ux-a-desarrollo` y el especialista dueño del documento para registrarlo |
| Figma sin aprobar o desactualizado | `figma-design-validator` y Enzo |
| UXS ausente o desactualizada | `em-ux-especificacion` |

## 5. Después de la revisión

- Enzo aprueba: él (o el agente transcribiendo su mensaje, con su nombre y la fecha) escribe
  `human_review: {status: approved, reviewer: Enzo Macalupu, date: …}`.
- Se enlaza el HOF en el Resultado de la tarea «Paquete de entrega», junto con el pase vivo del
  paquete (`traspaso-entre-computadoras`).
- Si cambia una pantalla después del pase, se agrega un corte nuevo al mismo HOF y se vuelve a
  validar.
