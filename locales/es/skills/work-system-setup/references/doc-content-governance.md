# Gobernanza del contenido de documentación

Cómo mantener sano un espacio de documentación una vez construido: estrategia, tipos de artículo, estándares de calidad, ciclos de revisión, indicadores de salud, una auditoría de contenido y un roadmap de documentación.

Úsalo cuando: las páginas están desactualizadas o duplicadas, se planea una reestructuración, o el patrocinador pregunta qué tan buena es la documentación. La estructura está en `references/doc-space-architecture.md`.

## Estrategia de documentación

1. Evalúa qué existe y quién lo lee.
2. Define objetivos y audiencias.
3. Organiza la taxonomía y la estructura.
4. Crea plantillas y lineamientos (`references/templates-library.md`).
5. Migra el contenido existente.
6. Capacita a los equipos.
7. Monitorea el uso y la adopción.
8. Reporta la salud de la documentación al líder del proyecto.

## Tipos de artículo

Guías prácticas, páginas de solución de problemas, preguntas frecuentes, documentación de referencia, documentación de procesos. Elige un tipo por página; una página que intenta ser dos se divide.

## Estándares de calidad

- Título claro y una descripción de una línea.
- Los encabezados dan estructura.
- Fecha de actualización visible.
- Responsable nombrado.
- Revisada según el calendario.

Lista de verificación del contenido antes de publicar:

- [ ] Título descriptivo
- [ ] Responsable o autor identificado
- [ ] Fecha de última actualización visible
- [ ] Etiquetas aplicadas
- [ ] Los enlaces funcionan
- [ ] Formato consistente
- [ ] Sin datos sensibles

## Ciclos de revisión

| Clase | Cadencia |
|---|---|
| Documentos críticos (runbooks, políticas, accesos) | Mensual |
| Documentos estándar | Trimestral |
| Documentos archivados | Anual |

El contenido archivado se conserva dos años y luego se revisa para su eliminación; mantén un rastro de auditoría.

## Indicadores de salud

| Indicador | Por qué importa |
|---|---|
| Páginas sin actualizar recientemente | La guía obsoleta engaña |
| Páginas sin responsable | Nadie las corrige |
| Contenido duplicado | Verdades que se contradicen |
| Enlaces rotos | Pérdida de confianza |
| Espacios vacíos | Navegación desperdiciada |
| Huérfanas (sin etiqueta, sin enlaces entrantes) | No se pueden encontrar |

Métricas de uso que conviene vigilar: vistas por espacio, páginas más visitadas, consultas de búsqueda, actividad de los colaboradores, páginas huérfanas.

## Auditoría de contenido

La entrada es un inventario con una fila por página: título, última modificación, número de vistas, autor, etiquetas, conteo de palabras. Expórtalo desde la herramienta o constrúyelo a partir del índice de `docs/`.

| Verificación | Umbral por defecto | Hallazgo |
|---|---|---|
| Vigencia | Desactualizada tras 90 días, obsoleta tras 180 | Revisar o archivar |
| Interés | Menos de 5 vistas | Fusionar, mejorar o archivar |
| Organización | Sin etiquetas | Etiquetar o enlazar |
| Tamaño | Más de 5,000 palabras, o menos de 50 | Dividir, o ampliar o fusionar; rango ideal de 200 a 3,000 |
| Completitud | Falta responsable o etiquetas | Asignar |

`scripts/content_audit.py` puntúa estos criterios (vigencia 30%, interés 25%, organización 20%, equilibrio de tamaño 15%, completitud 10%) y lista las páginas por archivar y por actualizar (`references/scripts.md`). Ejecútalo antes de cualquier reestructuración y cada trimestre.

Convierte los hallazgos en dos listas: una lista de archivo (etiquetar, mover, agregar nota, corregir enlaces) y un backlog de actualización con responsables y fechas.

## Rutina de mantenimiento

- Auditoría de contenido trimestral.
- Elimina duplicados; conserva una fuente y enlaza a ella.
- Archiva el contenido obsoleto según las reglas de archivo.
- Revisa las analíticas para detectar secciones sin uso.

## Cómo saber que funcionó

- El script de auditoría se ejecuta sobre el inventario actual y cada página marcada tiene responsable y una decisión (conservar, actualizar, archivar).
- Ninguna página carece de responsable o de fecha de última revisión.
- La fecha y el puntaje de la última auditoría están registrados en el resumen del espacio.
