# Quién lo usa

## Índice

1. Dónde está en el flujo
2. Quién hace qué en la construcción
3. Quién lee el PRT
4. Compuertas

## 1. Dónde está en el flujo

```
UXR → FLW → SCR → IB → UXS ─┐
                            ▼
orquestador-desarrollo (dirige la construcción del front con datos simulados)
 ├─ paso 2  ux-a-desarrollo, modo BAJAR      → PRT: qué construir, pantalla por pantalla
 ├─ paso 3  angular-product-builder          → escribe el código con el PRT
 ├─ paso 4  verificar-calidad                → pruebas y navegador
 │          ux-a-desarrollo, modo VERIFICAR  → ¿coincide con la SCR? lo que cambió vuelve a los
 │                                             documentos; prueba de Enzo + captura + ARP = Validado
 ├─ paso 6  flujo-producto                   → versión, MR a integration y DEV
 └─ con todas las pantallas en Validado: em-ux-entrega-a-desarrollo arma el HOF
                                          → el equipo de Desarrollo conecta el backend real
```

En CL2 el «prototipo en código» es el mismo front que sube a `integration` con datos simulados.
Por eso la construcción la dirige `orquestador-desarrollo`, no este skill.

## 2. Quién hace qué en la construcción

| Pregunta | Quién la responde |
|---|---|
| ¿En qué repositorio, rama y orden? ¿Cuándo se sube? | `orquestador-desarrollo` |
| ¿Qué estados, reglas, textos y componentes lleva la pantalla? | `ux-a-desarrollo` (PRT) |
| ¿Cómo se escribe el código y en qué capa va cada archivo? | `angular-product-builder` |
| ¿Pasan las pruebas, el lint y el navegador? | `verificar-calidad` |
| ¿Lo construido es lo que decidió el diseño? | `ux-a-desarrollo` (VERIFICAR) |
| ¿Cumple WCAG sobre lo construido? | `em-ux-accesibilidad` (ARP) |
| ¿Está validada? | Enzo, en el navegador |
| Versión, MR y despliegue en DEV | `flujo-producto` |

Un hallazgo de accesibilidad o un ajuste visual de la pantalla lo **corrige** `angular-product-builder`;
este skill lo escribe en el PRT, lo verifica al volver y pide la reevaluación del ARP.

## 3. Quién lee el PRT

| Quién | Para qué |
|---|---|
| `angular-product-builder` | Sabe qué construir sin leer todas las historias |
| `orquestador-desarrollo` | Ve qué pantallas faltan antes de abrir el MR |
| `em-ux-accesibilidad` | Sabe qué versión evaluar y qué estados recorrer |
| `em-ux-entrega-a-desarrollo` | Toma las versiones validadas y los datos simulados para el HOF |
| Enzo | Sabe qué probar en el navegador y qué decidir |

## 4. Compuertas

| Comando | Qué exige |
|---|---|
| `validar_prt.py <PRT> --kb <kb>` | Forma del PRT, todos los estados de cada SCR en el encargo y un Validado que la SCR respalda |
| `audit_ux.py <kb> --compuerta G5` | ARP sobre lo implementado durante la construcción |
| `audit_ux.py <kb> --compuerta G6` | Cada pantalla con prueba de Enzo, captura y ARP de la misma versión |
| `audit_ux.py <kb> --compuerta GI` | Al cerrar una iteración, la propuesta de cambios a UXR, FLW, SCR y DEC con su captura |
| `paridad_kb_codigo.py` (`paridad-diseno-desarrollo`) | Documentación y código coinciden antes del MR |
