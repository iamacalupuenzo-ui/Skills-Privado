---
name: figma-design-validator
description: Usar cuando un diseño en Figma deba validarse contra el bundle OKF y registrarse como diseño gobernado de un SCR-*, o cuando el nodo de Figma difiera de su SCR.
metadata:
  version: "1.1.2"
---

# figma-design-validator

## Purpose
Validar Variables, componentes, estados, naming y correspondencia con conceptos OKF, y registrar en la SCR (`validation.figma`) el prototipo en alta fidelidad que Enzo aprobó. Stitch y Claude Design son exploración.

## Course
UX-105

## Input contract
- Figma (archivo/nodo por SCR) + bundle OKF: SCR, FLW, CMP, TKN.
- Lectura de Figma con las herramientas Figma MCP; si no hay acceso autorizado, el resultado es `BLOCKED` (no se asume el contenido).
- MUST receive a governed Context Pack or canonical source artifacts.

## Output contract
- Design Validation Report (`type: Design Validation Report`, OKF v0.2, `status: draft`, `generated.by: figma-design-validator/2.0`, nunca `verified`).
- Bloque `validation.figma` en la SCR (raíz o la pantalla dentro de `screens`) con `file`, `node`, `version`, `states_covered`, `breakpoints`, `approved_by` y `approved_at` (contrato en `em-ux-entrega-a-desarrollo/references/prototipo-aprobado.md`).
- Diferencias entre el nodo de Figma y su SCR listadas; las que piden una elección de diseño quedan abiertas hasta un DEC humano.

## Preconditions
El SCR existe con `flow`, requisitos, `required_states`, `responsive`, componentes y tokens. Cada nodo Figma corresponde a un SCR; un nodo sin SCR es huérfano y no se registra.

## Invariants
- `approved_by` y `approved_at` solo transcriben una aprobación de Enzo que ya ocurrió; sin ella el bloque no se escribe.
- Registrar `states_covered` y `responsive_covered` solo con lo que se observó en Figma.
- Al aprobar Figma, `exploration_design` pasa a `superseded` y se conserva.
- Referencias Figma: `file_ref`, `node_ref` y `version` reales. Si Figma no expone versión, documentar la limitación; no inventar.
- Al verificar en vivo, fijar `latest_known_version`; si difiere de `version`, la referencia queda obsoleta (`STALE_FIGMA_REFERENCE`).

## Workflow
1. Leer la SCR; leer el nodo Figma.
2. Comparar con el SCR (estados, responsive, CMP, TKN, naming); listar diferencias. La exploración (Claude Design u otra) es antecedente, no referencia de aprobación.
3. Si una diferencia pide elegir entre alternativas: pedir una decisión humana (DEC; puede producirla `em-ux-exploracion`). Sin decisión, la pantalla queda `BLOCKED`.
4. Con la aprobación de Enzo, escribir `validation.figma` en la SCR y correr `em-ux-pantallas/scripts/validar_scr.py` sin errores.
5. Emitir el reporte, actualizar `index.md` y `changelog.md`, y detenerse para revisión humana.

## Quality gates
- Cada SCR del alcance tiene `validation.figma` o un `BLOCKED` explícito.
- Sin diferencias con la SCR pendientes de decisión ni referencias obsoletas.
- Tokens vinculados a Variables Figma, no a valores crudos.

## Failure / blocking behavior
`BLOCKED`: sin acceso a Figma, divergencia sin decisión, nodo sin SCR, aprobación humana ausente. El agente no aprueba: sin aprobación de Enzo no hay `validation.figma`.

## Downstream consumers
`em-ux-entrega-a-desarrollo` (preparación de la pantalla en el HOF), `em-ux-accesibilidad` (diagnóstico preliminar sobre el nodo).

## Must NOT
- DO NOT INVENT MISSING INFORMATION.
- DO NOT TREAT EXPLORATION DESIGN AS GOVERNED DESIGN.
- DO NOT CREATE ORPHAN DESIGN ARTIFACTS. DO NOT BYPASS FLW/SCR TRACEABILITY.
- PRESERVE IDS AND PROVENANCE. HUMAN DECISIONS MUST REMAIN EXPLICIT.
- No resolver divergencias por su cuenta; no fabricar aprobaciones ni evidencia.

## Definition of Done
Reporte de validación y `validation.figma` en cada SCR aprobada, con referencias Figma reales y los estados observados.

## Comportamientos bloqueantes

- **B1 — Ciclo de retroalimentación obligatorio.** Al inicio y al cierre de cada desarrollo, mejora, análisis o definición, invocar a `em-orquestador-ux` y leer su [protocolo canónico](https://github.com/iamacalupuenzo-ui/Skills-Privado/blob/main/skills/em-orquestador-ux/references/ciclo-retroalimentacion.md) (resolver primero la versión local de ese skill o la fuente central). Sin informe de un agente de verificación previa distinto de quien construye, no empezar; sin sincronización comprobada, no declarar terminado. El orquestador conserva los formatos y dueños de artefactos; si falta el protocolo, detenerse y reportarlo.

## Racionalizaciones comunes

| Racionalización | Realidad |
|---|---|
| «Es solo un artefacto o una revisión; sincronizo después» | Invocar al orquestador conserva su autoridad y exige las dos compuertas también en encargos directos (B1). |
