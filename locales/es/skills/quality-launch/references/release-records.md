# Registros de versión y verificaciones de documentación

Propósito: definir los registros que un producto mantiene alrededor de las versiones, el formato del historial de versiones y cómo usar los modos de verificación sin sobrescribir registros que se mantienen con cada cambio.

Úsalo cuando: preparas los registros de un producto, escribes una entrada del historial de versiones, o una auditoría recomienda reescribir un documento o el mapa de cobertura.

## Los registros

Usa estos significados aunque el producto nombre los registros de otra forma.

| Registro | Contiene |
|---|---|
| Plan | Fases de etapas, cada etapa con su "terminado cuando", el estado de vista previa de la fase y el único estado actual |
| Backlog | Trabajo diferido, cada uno con su razón y el disparador que lo reabre |
| Mapa de cobertura | Qué se verificó, con qué corrida (`references/coverage-map.md`) |
| Registro de integraciones | La configuración del panel de cada proveedor, con capturas de pantalla |
| Registro de entornos | Qué deploy usa qué almacén de datos, instancia de identidad y llaves, más un registro de eventos con fechas |
| Historial de versiones | Una sección con fecha por versión, nunca reescrita |

Nombres sugeridos de scripts, compartidos con el arnés de pruebas: `gate`, `smoke -- <address>`, `visual` y `agents:live`. Usa los nombres propios del producto.

## El plan lleva el estado; el historial lleva la historia

- **El estado se escribe en un solo lugar: el plan.** En cada versión la narrativa de la versión anterior sale de él hacia el historial de versiones, y los encargos de etapas terminadas también pasan al historial, de modo que el estado nunca crece.
- **El registro del registro de entornos** contiene solo los eventos de entorno que causó una versión (un cambio de datos aplicado a producción, una rotación, cada runtime desplegado fuera del push, con su versión de origen), nunca la versión en sí.

## La entrada del historial de versiones

Una sección por versión, la más reciente primero, encabezada con la etiqueta de la versión para que otros documentos puedan enlazarla.

- **Shipped:** lo que recibieron los usuarios, en una o dos frases.
- **Data:** cambios aplicados a producción, cómo, con el destino, y cualquier ventana en que el código desplegado encontró el esquema nuevo.
- **Rounds and gates:** qué encontraron la revisión independiente y la compuerta, qué se corrigió y qué se aceptó, con su entrada del backlog.
- **Rules it taught:** cada una ya trasladada a las instrucciones del asistente o a los documentos; nómbrala con un puntero en lugar de repetirla.
- **Evidence:** la sección del mapa de cobertura que registra las corridas.

**Un recibo, no un resumen:** con fecha, con referencias, nunca reescrito. Una corrección entra como una corrección con fecha junto a la frase que corrige. El historial existe para que una sesión que necesita la historia la busque, y una que no la necesita nunca la pague.

## Verificaciones para registros mantenidos durante el cambio

Cuando los documentos se escriben con cada cambio y la evidencia de cobertura pertenece a quien ejecutó la compuerta, usa las herramientas de documentación solo para tres cosas:

- las definiciones de documentos en `references/shipping-artifacts.md`;
- las auditorías de seguridad y rendimiento (`references/static-audit.md`);
- los **modos de verificación** de `references/document-app.md` y `references/derive-tests.md`, que no escriben nada y listan cada desacuerdo entre documentos, cobertura y código.

**Para registros mantenidos con los cambios, rechaza la recomendación de una auditoría de reescribirlos.** Los modos de escritura de document-app y derive-tests reescriben documentos y cobertura a partir del código, y la verificación de entrega también reescribe las instrucciones del asistente y ejecuta su propia revisión. Si el dueño nombra uno explícitamente, explica qué sobrescribiría y ofrece la vía de versión anterior antes de ejecutarlo.

- Corrige cada desajuste que lista una verificación antes del adelante, del lado que elija el dueño. Registra como rechazada una verificación que el dueño rechazó; si se rechazan ambas, la casilla descansa en los documentos del cambio, la evidencia de cobertura y la búsqueda por frase, y el mensaje de adelante dice "checks declined: no mismatch list".
- **Un documento desactualizado nunca se difiere.** Cuando una versión cambia un estado que todos los documentos describen, busca en cada documento las frases del estado anterior y corrígelas en una sola pasada.
- Los reportes de auditoría se escriben en una carpeta de reportes ignorada por git: un reporte de seguridad no pertenece al historial del repositorio.
- `scripts/coverage_check.py` es una primera pasada mecánica de la verificación del mapa de cobertura (`references/scripts.md`).

## Cómo saber que funcionó

- El plan contiene un estado actual y ninguna narrativa vieja; el historial contiene una sección por versión en el formato anterior.
- Cada verificación que la versión ejecutó o rechazó está registrada como tal, y ningún modo de escritura se ejecutó sobre un registro mantenido sin que se pidiera.
- Una corrección en el historial tiene fecha y está junto a la frase que corrige.
