# Quién lo usa

## Índice

1. Dónde está el handoff en el flujo
2. Quién lee el HOF
3. Compuertas

## 1. Dónde está el handoff en el flujo

```
UXR → FLW → SCR → IB → UXS → prototipo (código con ux-a-desarrollo, o Figma) → ARP → Validado → HOF → Desarrollo
```

El HOF es el último paso del diseño: el pase a los desarrolladores cuando el prototipo está
terminado y aprobado. `ux-a-desarrollo` trabaja antes, mientras se construye el prototipo en
código, y vuelve a entrar si el HOF devuelve una pantalla. `orquestador-desarrollo` toma el HOF
para ordenar la construcción o la conexión con el backend.

## 2. Quién lee el HOF

| Quién | Para qué |
|---|---|
| `em-orquestador-ux` | Compuerta G7 y cierre del paquete |
| `ux-context-builder` | Lo enlaza en la UXS y en la preparación de Desarrollo |
| `orquestador-desarrollo` | Decide la secuencia de construcción o conexión |
| Los desarrolladores | Saben qué construir, qué datos reemplazar y qué falta |
| QA | Ve qué estados se probaron en el prototipo y cuáles no |

## 3. Compuertas

| Comando | Qué exige |
|---|---|
| `validar_hof.py <HOF> --kb <kb>` | Forma del HOF y una preparación que no supera la calculada |
| `audit_ux.py <kb> --compuerta G7` | Un HOF del paquete con `result` READY o CONDITIONAL |
| `audit_ux.py <kb> --compuerta G6` | Cada pantalla validada en código o con `validation.figma` aprobado |
