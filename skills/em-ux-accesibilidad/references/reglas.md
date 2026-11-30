# Reglas

## Índice

1. Reglas de bloqueo en detalle
2. Racionalizaciones comunes
3. Señales de alerta

## 1. Reglas de bloqueo en detalle

| Regla | Qué exige | Por qué |
|---|---|---|
| B1 | Informe de inicio del ciclo y sincronización al cerrar | Quien evalúa no se valida a sí mismo |
| B2 | Evaluar lo construido mientras se construye | Un defecto encontrado al final llega tarde a Desarrollo |
| B3 | SCR o Figma nunca dan pass | El contrato del DS orienta, no prueba su integración |
| B4 | `version` con commits y versión del DS | La compuerta compara la versión del ARP con la de la SCR |
| B5 | Lo no medido queda como no evaluado | Un pass presunto llega a QA como verdad |
| B6 | draft o in_review; Enzo acepta riesgos | Aprobar es de una persona con nombre y fecha |
| B7 | Evidencia en la KB con ruta relativa | Una ruta de una laptop no la abre nadie más (16 ARP la tenían) |
| B8 | Dueño de cada hallazgo; lo del DS a GAPS.md | La pantalla no puede arreglar un componente del DS |
| B9 | Un bloqueante abierto es fail | Bajarlo a observación esconde la brecha del DS |
| B10 | Evaluar no autoriza corregir ni subir | El front, el DS y la KB tienen su propio flujo y GitLab de Comsatel |

## 2. Racionalizaciones comunes

| Excusa | Realidad |
|---|---|
| «El componente del DS ya es accesible, según su guía» | Se mide la integración; la guía no es evidencia (B3). |
| «Es del DS, no de la pantalla: le pongo pass» | La pantalla se entrega con ese defecto: fail, con el DS como dueño (B9). |
| «No pude probar el lector de pantalla, pero seguro pasa» | No evaluado, y queda para la prueba con Enzo (B5). |
| «Reviso la SCR y adelanto el pass» | Un diagnóstico preliminar es inconclusive (B3). |
| «Hago un ARP nuevo para la nueva versión» | Mismo ARP, nueva iteración; el historial muestra qué se corrigió. |
| «Ya que estoy, corrijo el template» | Se propone la corrección; la hace `angular-product-builder` por `orquestador-desarrollo` y `ux-a-desarrollo` la anota en el PRT (B10). |

## 3. Señales de alerta

- `screen` escrito como texto («SCR-092 y SCR-093»).
- Un pass sin `version` o con `version` distinta a la de la SCR.
- Capturas en `C:\Users\…` o fuera de la KB.
- Un `fail` sin bloqueantes o un pass con bloqueantes.
- Un hallazgo del DS que no está en GAPS.md.
- Un informe sin «No evaluado».
