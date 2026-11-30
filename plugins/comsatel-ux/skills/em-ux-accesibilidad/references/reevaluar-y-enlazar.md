# Reevaluar y enlazar

## Índice

1. Reevaluar sin perder el historial
2. Enlazar desde la SCR
3. Compuertas que lo leen
4. Orden de propagación

## 1. Reevaluar sin perder el historial

- Mismo ARP y mismo número. `version` pasa a la nueva y la anterior queda en `previous_version`.
- Se agrega `## Iteración N (<versión>)` con qué se corrigió, qué se volvió a medir y el nuevo
  resultado. Las tablas de arriba se actualizan; lo que ya no aplica se tacha, no se borra.
- Un H corregido cambia a «Cerrado en <versión>» y sale de `blocking`.
- Se vuelve a correr axe en los estados afectados, no solo en el que se arregló.

## 2. Enlazar desde la SCR

En la SCR (raíz o la pantalla dentro de `screens`):

```yaml
validation:
  accessibility:
    target: implemented
    status: fail               # pass si el informe da pass o pass-with-observations
    report: design/accessibility/ARP-NNN-<slug>.md
    version: "<la misma cadena que a11y_review.version>"
    blocking: [H1]
    note: "<quién corrige cada bloqueante>"
```

`version` es la misma cadena, letra por letra: la compuerta las compara. `validar_arp.py --kb`
avisa si difieren.

## 3. Compuertas que lo leen

| Quién | Código | Qué exige |
|---|---|---|
| `audit_ux.py --compuerta G5` | CONSTRUCCION_SIN_ARP | SCR en construcción con `validation.accessibility` implemented y el ARP existente |
| `audit_ux.py --compuerta G5` | A11Y_SIN_PASS | `status: pass` en la SCR |
| `audit_ux.py` en Validado | VALIDADO_SIN_A11Y_IMPLEMENTADA | ARP implemented con pass, la pantalla en `screen` y la misma versión que `iteration.version` |
| `em-ux-entrega-a-desarrollo` | `validar_hof.py --kb` | Validado con ARP implemented en pass, la pantalla en `screen` y la misma versión |

El Validado además pide la prueba con Enzo en el navegador y su captura (`validation.by`,
`browser`, `screenshot`): el ARP no la reemplaza.

## 4. Orden de propagación

Un cambio en la SCR que toca estados o requisitos de accesibilidad vuelve a abrir el ARP: se
reevalúa la versión construida que lo implementa. El ARP no se adelanta a la SCR.
