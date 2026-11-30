# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización al cerrar | Quien arma el pase no se valida a sí mismo |
| B2 | El HOF se arma cuando el prototipo está terminado | Un pase a medias hace que Desarrollo construya sobre algo que va a cambiar |
| B3 | `result` nunca es mejor que lo calculado desde las SCR | La compuerta G7 confía en ese valor |
| B4 | Un bloqueo abierto es NOT_READY | Bajarlo a condición traslada el problema a Desarrollo |
| B5 | Se enlaza; no se copia la SCR ni la UXS | Dos copias se separan en la primera iteración |
| B6 | draft o in_review; aprobar es de Enzo, con nombre y fecha | El agente no aprueba su propio pase |
| B7 | Lo que no está en la KB se escribe como «lo define Desarrollo» o pregunta abierta | Un contrato inventado llega al backend como verdad |
| B8 | Lo que falta se devuelve a su dueño, no se arregla en el HOF | El HOF describe; no corrige pantallas ni informes |
| B9 | Preparar el pase no autoriza subir a la KB | La KB es GitLab de Comsatel y necesita la autorización de Enzo |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «El front ya está en `integration`, eso es el pase» | Fusionado no es validado: falta la prueba de Enzo y el ARP (B2, B3). |
| «El ARP falla por el DS, no es nuestro: lo dejo como condición» | Un hallazgo abierto bloquea aunque su dueño sea el DS (B4). |
| «Copio los estados de la SCR para que Desarrollo no tenga que abrirla» | Se enlaza; la SCR es la fuente (B5). |
| «Pongo el endpoint que me imagino» | Se escribe «lo define Desarrollo» (B7). |
| «Enzo dijo que estaba bien en el chat, marco approved» | Se transcribe con su nombre y la fecha de su mensaje; sin eso queda pending (B6). |
| «Uso Stitch como prototipo aprobado» | Stitch es exploración; el prototipo es código o Figma. |

## 3. Señales de alerta

- Un HOF READY de un paquete cuya UXS dice CONDITIONAL o NOT READY para Desarrollo.
- `handoff.screens` escrito como texto.
- Una pantalla de la UXS que no aparece en el HOF.
- Una URL de DEV o QA, una credencial o una ruta `C:\…` en el cuerpo.
- `human_review.status: approved` sin fecha.
