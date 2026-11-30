---
name: ux-a-desarrollo
description: >
  Es la voz de UX dentro de la construcción del front de Comsatel. Lo llama orquestador-desarrollo
  en dos momentos: antes de construir, arma el encargo (PRT, Prototype Build Plan) que lee
  angular-product-builder, con los estados, reglas, textos, componentes del DS, datos simulados y
  preguntas abiertas de cada SCR; y en la verificación compara lo construido con la SCR y el flujo,
  devuelve cada diferencia a su documento con el skill dueño y lleva cada pantalla hasta el Validado
  (prueba de Enzo, captura y ARP de la misma versión). Úsalo cuando pidan «construye según la SCR o
  el flujo», «arma el encargo del prototipo», «¿coincide con el diseño?», «aplica estos ajustes de
  la captura», «registra esta decisión» o «¿qué estados tiene esta pantalla?», o cuando el hook
  avise cambios del paquete. No escribe código (usa angular-product-builder), no ordena ramas, MR ni
  despliegues (usa orquestador-desarrollo) y no diseña ni aprueba (usa em-orquestador-ux; aprueba Enzo).
metadata:
  version: "2.0.1"
---

# De UX a desarrollo

`orquestador-desarrollo` dirige la construcción y `angular-product-builder` escribe el código.
Este skill es la voz de UX en ese camino: dice qué construir y comprueba que lo construido sea lo
que el diseño decidió. Lo que cambia vuelve a los documentos; lo no decidido se queda en un
documento, nunca como rótulo en la interfaz.

## Verificación de arranque

1. Ciclo de retroalimentación (B1): informe de inicio de otro agente antes de empezar.
2. El paquete tiene UXS y SCR en la KB. Sin ellos: BLOCKED y se devuelve a `em-orquestador-ux`.
3. Si la sesión empezó con el aviso del hook, se atiende primero (modo `SEGUIR`).
4. En `BAJAR`, registrar el paquete: `node scripts/seguir-paquete.mjs registrar --kb <kb> --paquete DSP-NNN`.

## Modos

| Modo | Cuándo lo llaman | Leer |
|---|---|---|
| `BAJAR` | Paso 2 de `orquestador-desarrollo`: antes de construir | `references/armar-el-encargo.md` y `references/estados-de-pantalla.md` |
| `VERIFICAR` | Paso 4: lo construido corre en local; «¿coincide?», «márcala validada» | `references/verificar-lo-construido.md` |
| `ITERAR` | Capturas con ajustes de espacio, tamaño u orden | `references/iteracion-visual.md` |
| `SEGUIR` | Aviso del hook, «¿cambió algo del diseño?» | `references/seguimiento-de-cambios.md` |
| `REGISTRAR` | «Anota esta decisión», «esto se aparta del UXR» | `references/registro-de-decisiones.md` |

Declarar el modo, el paquete y las pantallas en la primera línea.

## Guías por paso

| Cuándo | Leer |
|---|---|
| Al ubicarse en el flujo o decidir a quién le toca algo | `references/quien-lo-usa.md` |
| Al escribir el PRT | `references/anatomia-del-prt.md` |
| Al devolver un cambio a la SCR, el FLW o el UXR | `references/seguimiento-de-cambios.md`, sección 2 |
| Antes de escribir en la KB o marcar un estado | `references/reglas.md` |
| Al cerrar un paso ante Enzo | `references/respuesta-de-cierre.md` |

Plantilla en `templates/PRT.plantilla.md`; ejemplo resuelto en `examples/PRT-004-resumido.md`.

## Cómo se valida

```bash
python scripts/validar_prt.py <kb>/design/plan/PRT-NNN-*.md --kb <kb>   # encargo y verificación
python <em-orquestador-ux>/scripts/audit_ux.py <kb> --compuerta G6       # Validado por pantalla
node --test tests/*.test.mjs                                             # seguimiento de cambios
```

## Reglas de bloqueo

Detalle, excusas comunes y señales de alerta en `references/reglas.md`.

- **B1 — Ciclo de retroalimentación obligatorio.** Inicio y cierre según el [protocolo](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) de `em-orquestador-ux`.
- **B2** — No escribe código ni publica: el código es de `angular-product-builder`; rama, MR, versión y DEV, de `orquestador-desarrollo`.
- **B3** — Lo pendiente del PO no se pinta en la UI: va en el PRT y en las preguntas abiertas.
- **B4** — Un desvío de la fuente se registra como DEC; no se resuelve en silencio.
- **B5** — Todo estado requerido de la SCR está en el encargo; ninguno se deja «para después».
- **B6** — Se verifica en el navegador, en local con datos simulados, contra la SCR y el piloto; nunca en DEV, QA ni con datos reales.
- **B7** — Lo construido se documenta mientras se valida, con el skill dueño de cada artefacto y su validador.
- **B8** — Validado solo con la prueba de Enzo en el navegador, la captura y el ARP implementado de la misma versión.
- **B9** — Un cambio al Design System se explica con evidencia y espera confirmación (`flujo-ds`); subir a la KB necesita la autorización de Enzo.

## Cierre

Seguir `references/respuesta-de-cierre.md`. Dentro de «Lo que hice»: modo y pantallas, PRT creado
o actualizado con su ruta, resultado de `validar_prt.py --kb`, qué volvió a la SCR, el FLW o el UXR
y qué se verificó en el navegador. Lo que falta para el Validado va en «Lo que necesito de ti».
Siguiente: `orquestador-desarrollo` para construir o subir, o `em-ux-entrega-a-desarrollo` cuando todas
las pantallas del paquete tienen el Validado.
