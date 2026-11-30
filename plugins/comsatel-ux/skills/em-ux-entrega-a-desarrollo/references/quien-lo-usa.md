# Quién lo usa

## Índice

1. Dónde está el handoff en el flujo
2. Quién lee el HOF
3. Compuertas

## 1. Dónde está el handoff en el flujo

```
UXR → FLW → SCR → IB → UXS → prototipo (código con orquestador-desarrollo y ux-a-desarrollo, o Figma) → ARP → Validado → HOF → Desarrollo
```

El HOF es el último paso del diseño: el pase a los desarrolladores cuando el prototipo está
terminado y aprobado. Antes, `orquestador-desarrollo` dirige la construcción del prototipo en
código y `ux-a-desarrollo` deja en el PRT el encargo y la verificación de cada pantalla; el HOF
toma de ahí las versiones validadas y los datos simulados. Si el HOF devuelve una pantalla, vuelve
a ese mismo camino. Después del HOF, `orquestador-desarrollo` ordena la conexión con el backend.

## 2. Quién lee el HOF

| Quién | Para qué |
|---|---|
| `em-orquestador-ux` | Compuerta G7 y cierre del paquete |
| `em-ux-especificacion` | Lo enlaza en la UXS y en la preparación de Desarrollo |
| `orquestador-desarrollo` | Decide la secuencia de construcción o conexión |
| Los desarrolladores | Saben qué construir, qué datos reemplazar y qué falta |
| QA | Ve qué estados se probaron en el prototipo y cuáles no |

## 3. Compuertas

| Comando | Qué exige |
|---|---|
| `validar_hof.py <HOF> --kb <kb>` | Forma del HOF y una preparación que no supera la calculada |
| `audit_ux.py <kb> --compuerta G7` | Un HOF del paquete con `result` READY o CONDITIONAL |
| `audit_ux.py <kb> --compuerta G6` | Cada pantalla validada en código o con `validation.figma` aprobado |
