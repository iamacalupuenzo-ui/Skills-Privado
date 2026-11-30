# Anatomía del HOF

## Índice

1. Dónde vive y cómo se llama
2. Frontmatter
3. Secciones
4. Qué no va en el HOF

## 1. Dónde vive y cómo se llama

`design/handoff/HOF-NNN-dsp-NNN-<tema>.md`, un HOF por paquete. Se numera con el siguiente libre
de `design/handoff/`. Si el paquete se entrega por cortes, es el mismo HOF con una sección
`## Corte N (<fecha>)` al final; no se abre otro número.

## 2. Frontmatter

| Campo | Qué lleva |
|---|---|
| `id`, `type` | `HOF-NNN` (igual al archivo) y `UX Development Handoff` |
| `tags` | `ux-ui`, `handoff`, la etiqueta del paquete (`dsp-009`) y el tema |
| `status` | `draft` o `in_review`; nunca `approved` ni `verified` |
| `sources` | La UXS, cada SCR y cada ARP que el HOF cita, con ruta desde la raíz de la KB |
| `handoff.package` | `DSP-NNN` |
| `handoff.uxs` | `UXS-NNN`: sin UXS no hay HOF |
| `handoff.screens` | Lista de `SCR-NNN`, nunca texto |
| `handoff.result` | `READY`, `CONDITIONAL` o `NOT_READY` (ver `prototipo-aprobado.md`, sección 4) |
| `handoff.blocking` | IDs `B1…` de la tabla de bloqueos; vacío si no hay |
| `handoff.conditions` | IDs `C1…` de la tabla; vacío si no hay |
| `handoff.human_review` | `{status: pending, reviewer: Enzo Macalupu}`; al aprobar, Enzo agrega `status: approved` y `date` |

## 3. Secciones

| Sección | Qué responde |
|---|---|
| Antes de leer | Una pregunta cuya respuesta está en el documento |
| En 30 segundos | Resultado, qué falta y quién lo resuelve, en tres líneas |
| Qué se entrega | Paquete, historias, enlace a la UXS, repositorios con rama y commit, versión del DS |
| Prototipo aprobado | Tabla: pantalla, prototipo y versión (código o Figma), preparación |
| Qué construir o conectar | Por pantalla: estados, componentes y brechas, datos simulados a reemplazar, accesibilidad |
| Bloqueos y condiciones | Tabla con `B` (impiden el pase) y `C` (Desarrollo las atiende al construir) |
| Decisiones y preguntas abiertas | DEC que el código respeta y preguntas que no bloquean, con su responsable |
| Revisión humana | Estado y quién revisa |

Tablas de tres columnas como máximo, para que se lean en el celular.

## 4. Qué no va en el HOF

- El contenido de la SCR, del FLW o de la UXS: se enlaza.
- Credenciales, URL de DEV o QA ni datos reales: el prototipo usa datos simulados.
- Una aprobación que Enzo no dio.
- Rutas de un equipo (`C:\…`): la evidencia vive en `design/evidence/`.
