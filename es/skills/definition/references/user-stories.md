# Historias de usuario

Propósito: dividir una funcionalidad en elementos del backlog que sigan las tres C y las verificaciones INVEST, con criterios de aceptación comprobables. También contiene el procedimiento compartido para elegir entre los tres formatos de historia.
Úsalo cuando: escribas historias, descompongas una funcionalidad o un documento de requisitos, o definas criterios de aceptación. Alternativas: `references/job-stories.md`, `references/wwas.md`.

## Elegir un formato

| Formato | Forma | Elígelo cuando |
|---|---|---|
| Historia de usuario | Como <rol>, quiero <capacidad>, para que <beneficio> | Por defecto; el rol importa |
| Job story | Cuando <situación>, quiero <motivación>, para poder <resultado> | El contexto importa más que el rol; equipos de jobs to be done |
| Porqué-qué-aceptación | Porqué (estrategia), qué (entregable), aceptación | Equipos multifuncionales que necesitan contexto de negocio en cada elemento |

Si el equipo no tiene preferencia, usa historias de usuario. La conversión entre formatos conserva los mismos criterios de aceptación.

## Las tres C e INVEST

- **Card (tarjeta):** un título corto y una línea. **Conversation (conversación):** el detalle sale de hablar con el equipo. **Confirmation (confirmación):** criterios de aceptación que lo prueban.
- **INVEST:** Independiente, Negociable, Valiosa, Estimable, Pequeña, Testeable (Independent, Negotiable, Valuable, Estimable, Small, Testable). Una historia es una unidad desplegable de valor; si necesita otra historia para ser útil, únelas. Escribe el manejo de errores y los casos límite como historias propias, no como viñetas dentro de una historia de camino feliz.

## Procedimiento

1. Analiza la funcionalidad a partir del diseño y el contexto proporcionados; identifica los roles de usuario y los recorridos distintos.
2. Descompón en 5 a 15 historias independientes, cada una lo bastante pequeña para un sprint (si la funcionalidad tiene 15 o más, agrúpalas en épicas o fases: `references/epic-hypothesis-and-breakdown.md`). Ordena por dependencia y prioridad.
3. Para cada historia escribe: título, línea de descripción, referencia de diseño (un enlace o archivo del diseño) y de 3 a 6 criterios de aceptación que QA pueda verificar sin interpretación adicional: comportamiento observable, validaciones, caso límite, accesibilidad o rendimiento cuando sea relevante, punto de integración.
4. Usa lenguaje sencillo que un no experto pueda leer.
5. Señala las historias que necesitan insumos de diseño o un spike técnico antes de estimarse. Etiqueta prioridad (P0, P1, P2), esfuerzo (S, M, L) y dependencias.

## Plantilla

```
Historia n: <título>
Como <rol>, quiero <capacidad>, para que <beneficio>.
Diseño: <enlace>
Criterios de aceptación:
- [ ] <claro, comprobable>
- [ ] <caso límite>
Prioridad | Esfuerzo | Dependencias
```

Diseño del backlog: encabezado (funcionalidad, formato, cantidad, esfuerzo estimado), historias, un mapa de historias que ordene imprescindible, deseable y bueno-tener (`references/user-story-mapping.md`), notas técnicas (cambios de API, migración de datos, infraestructura) y preguntas abiertas que bloquean la implementación.

## Ejemplo (solo la forma)

Título: Sección de vistos recientemente. Descripción: como comprador en línea, quiero una sección de "vistos recientemente" en la página del producto, para poder volver a los artículos que consideré. Criterios: se muestra al final para usuarios que vieron al menos un producto; se oculta en la primera página de producto de una sesión; excluye el producto actual; las tarjetas muestran imagen, título, precio y cuándo se vio; al hacer clic en una tarjeta se abre la página de ese producto.

## Siguiente

Escenarios de prueba para cada criterio: `references/test-scenarios.md`. Datos de muestra para desarrollo: `references/sample-data.md`. Verificación de capacidad: `references/sprint-plan.md`.

## Cómo saber que funcionó

- Toda historia pasa INVEST y cabe en un sprint; las demasiado grandes se dividieron o se señalaron.
- Cada criterio de aceptación puede ser verificado por alguien que no lo escribió.
- Los casos límite y los errores tienen sus propias historias.
