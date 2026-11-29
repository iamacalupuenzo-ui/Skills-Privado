# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización al cerrar | Quien verifica no se valida a sí mismo |
| B2 | No escribe código, no abre ramas ni MR, no despliega | Si el skill de UX construye, nadie compara lo construido con el diseño |
| B3 | Lo pendiente del PO va al PRT y a Open questions, nunca a la pantalla | Un rótulo «PENDIENTE» llega a DEV y a QA como si fuera producto |
| B4 | Un desvío de la fuente se registra como DEC antes de construir | Sin registro, el PO no sabe qué cambió |
| B5 | Todos los `required_states` de la SCR están en el encargo | Un estado sin construir es un hueco para quien prueba |
| B6 | Verificar en local con datos simulados, contra la SCR y el piloto | Las pruebas no ven el espacio ni el tamaño; DEV y QA no son de UX |
| B7 | Lo construido vuelve a la SCR, el FLW o el UXR mientras se valida, con el skill dueño | Al cierre nadie recuerda qué cambió y QA diseña con la especificación vieja |
| B8 | Validado con prueba de Enzo, captura y ARP implementado de la misma versión | La compuerta G6 y el handoff confían en ese estado |
| B9 | DS con evidencia y confirmación; la KB con autorización de Enzo | El DS es de todos los productos; la KB es GitLab de Comsatel |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «Es un cambio pequeño; lo construyo yo y ahorro un paso» | El código es de `angular-product-builder` con el encargo; este skill verifica (B2). |
| «Le pongo un rótulo PENDIENTE mientras responde el PO» | El rótulo va al documento (B3). |
| «El diseño lo pide, no hace falta registrar el desvío» | Sin DEC el PO no sabe qué cambió (B4). |
| «El estado vacío es obvio, lo hago después» | Si está en la SCR, está en el encargo (B5). |
| «Pasaron las pruebas, listo» | Falta compararlo en el navegador con la SCR y el piloto (B6). |
| «Lo reviso en DEV, ya está desplegado» | UX revisa en local con datos simulados (B6). |
| «Edito el UXR a mano, es una línea» | Se pierde la clasificación o el historial; va con `ux-requirements-analyzer` (B7). |
| «Actualizo la SCR cuando cierre el paquete» | Para entonces QA ya diseñó sus casos (B7). |
| «Enzo dijo que se ve bien, lo marco Validado» | Falta la captura y el ARP de esa versión (B8). |
| «Aplico de una vez el DEC de mejora futura» | `applies: future` no se construye en este corte. |

## 3. Señales de alerta

- Un valor de espaciado o tamaño que no sale de un token.
- Una pantalla sin su estado de error o de sin permiso.
- Texto de interfaz que describe una decisión («pendiente del PO», «propuesta»).
- Una captura de Enzo con una medida que no se aplicó.
- Una sesión que empezó con el aviso del hook y terminó sin `seguir-paquete.mjs visto`.
- Un texto, componente o flujo construido que la SCR no menciona, o una SCR sin fecha posterior al
  último cambio del front.
- Un PRT con una pantalla en Validado cuya SCR sigue en draft.
