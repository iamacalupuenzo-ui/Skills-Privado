# Prototipo aprobado en Figma

```
SCR-092
 └─ validation.figma   file, node, version, states_covered, breakpoints, approved_by, approved_at
```

| Situación | Qué se hace |
|---|---|
| Figma sin aprobación de Enzo | No se escribe `validation.figma`; el reporte queda pendiente |
| Figma aprobado y cubre todos los `required_states` | Se escribe el bloque; la pantalla queda READY en el HOF |
| Figma aprobado sin algún estado | Se escribe con los estados vistos; la pantalla queda CONDITIONAL |
| El nodo cambió después de aprobarse | La aprobación no vale para la nueva versión: se vuelve a validar |

Comparar estados, estructura, componentes, tokens y textos contra la SCR, y registrar cada diferencia
en el Design Validation Report con su SCR. El contrato completo está en
`em-ux-entrega-a-desarrollo/references/prototipo-aprobado.md`.
