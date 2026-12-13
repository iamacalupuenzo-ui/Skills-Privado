# Consumo de tokens

Se lee al planificar cualquier edición. Enzo lo marcó como muy importante (2026-12-12).

| Lo que más gasta | Cómo evitarlo |
|---|---|
| Modificar muchas páginas en una llamada: el linter devuelve avisos de todas (una respuesta pasó de 25 000 tokens) | Una página a la vez; agrupar los cambios de esa página en un solo `exec` |
| Capturas repetidas de página completa | Capturar solo la sección cambiada, una vez al final, por tamaño |
| Serializar nodos enteros | Devolver líneas `id|nombre|tipo` filtradas en el script |
| Releer guías ya leídas | Leer cada guía una vez por sesión |

Si una tarea exige un gasto alto (por ejemplo, traducir 17 páginas), avisar antes con una
estimación y proponer hacerlo por tandas.
