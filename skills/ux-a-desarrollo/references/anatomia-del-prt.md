# Anatomía del PRT

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Secciones
4. Estados de cada pantalla
5. Qué revisa el validador

## 1. Dónde vive y cómo se llama

`design/plan/PRT-NNN-<slug>.md` en la KB, con el número siguiente al último PRT (PRT-001 a 003
existen). Uno por paquete o por corte del paquete. Plantilla: `templates/PRT.plantilla.md`.

## 2. Frontmatter

```yaml
id: PRT-004
type: Prototype Build Plan
tags: [ux-ui, prototipo, dsp-009, identidad-visual]
status: active                 # draft mientras se arma; active mientras se construye; closed con todo Validado
generated: {by: "ux-a-desarrollo/2.0", at: "2026-11-28T22:00:00-05:00"}
prototype:
  package: DSP-009
  uxs: UXS-007
  screens: [SCR-092, SCR-093]  # lista, nunca texto
  ds: "1.17.0"
  repos:
    - {repo: web-flotas, commit: c1b7b9a}           # rama opcional; commit cuando ya hay código
    - {repo: microui-monitoring, commit: 7d8cfc8}
  open_questions: [UXR-140-Q1]
```

## 3. Secciones

| Sección | Qué lleva |
|---|---|
| `## En 30 segundos` | Qué se construye, en qué estado está y qué falta, en tres líneas |
| `## Qué construir` | Una `### SCR-NNN — <nombre>` por pantalla: estados, reglas, componentes, textos y dónde va |
| `## Datos simulados` | Qué datos y rutas del mock usa cada pantalla; lo que no existe es «lo define Desarrollo» |
| `## Decisiones y preguntas abiertas` | DEC que se respetan (y los de mejora futura que no se aplican) y preguntas con su responsable |
| `## Verificación` | Tabla: pantalla, versión probada y estado con lo que falta |
| `## Cambios devueltos a la documentación` | Qué cambió en SCR, FLW, UXR o DEC por lo construido, o «ninguno» |

Arriba de todo, la pregunta previa («**Antes de leer:**»). Tablas de tres columnas como máximo.

## 4. Estados de cada pantalla

En la tabla de verificación, la tercera columna empieza con uno de estos estados:

| Estado | Significa |
|---|---|
| Por construir | Aún no hay código |
| En construcción | Hay código; falta compararlo con la SCR |
| Por validar | Coincide con la SCR; falta la prueba de Enzo, la captura o el ARP en pass |
| Validado | La SCR tiene `status: validated` con prueba, captura y ARP de la misma versión |
| Devuelta | Salió un defecto que corrige `angular-product-builder` |

## 5. Qué revisa el validador

`scripts/validar_prt.py <PRT> [--kb <kb>]`:

- **Errores:** id y nombre de archivo distintos; `type` distinto; sin etiqueta `dsp-NNN` del paquete;
  `screens` como texto; una pantalla sin su subsección o sin su fila de verificación; un estado fuera
  de la lista; una sección que falta; una ruta absoluta del equipo; una URL de DEV o QA; una
  instrucción de pintar «PENDIENTE» en la interfaz (B3).
- **Con `--kb`:** la UXS existe; cada SCR existe; cada estado requerido de la SCR (sin `-no-aplica`)
  aparece en su subsección (B5); una fila en Validado exige `status: validated` en la SCR (B8).
- **Avisos:** `generated.by` de otro generador; una pantalla en Por validar sin ARP citado.
