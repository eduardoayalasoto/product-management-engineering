---
name: quality-launch
description: "Úsala antes de entregar algo a un cliente o usuario, antes de un lanzamiento, o al auditar si lo construido coincide con lo previsto. Cubre la auditoría de lo previsto frente a lo implementado, los niveles de verificación de un entregable (Declarado, Visto, Probado, Aceptado), el checklist de QA previo a la entrega, el registro de aprobaciones, la compuerta de lanzamiento (evidencia, revisión independiente, vista previa del dueño, plan de rollback, comunicación) y las notas de versión para el usuario. Incluye plantillas del checklist de QA y de aprobaciones."
---

# Calidad, aprobación y lanzamiento

## Calidad: lo previsto frente a lo implementado

Los defectos más costosos viven en la brecha entre lo que se quiso y lo que existe. Un verificador genérico no sabe qué se quiso; esta revisión sí, siempre que la intención esté escrita.

1. **Establece la intención.** Lee los documentos del producto (artefactos, especificaciones, reglas de acceso, política de datos) como **afirmaciones por verificar**, no como prueba. Si faltan o están desactualizados, ese es el primer hallazgo.
2. **Reúne evidencia de lo implementado.** Cita el archivo, la tabla o la pantalla que cumple o incumple cada afirmación. "Probablemente se resuelve en otro lado" no es evidencia.
3. **Compara una frontera a la vez** (quién accede a qué, qué datos se guardan, qué se cobra, qué se muestra).
4. **Ordena por importancia.** Importa si permite que alguien llegue a datos, dinero, infraestructura u otro cliente a los que no debería; lo cosmético no.
5. **Cada hallazgo cita ambos lados:** la intención documentada y la evidencia de lo implementado. Si no se puede citar uno de los lados, es una pregunta, no un hallazgo.
6. Todo lo que existe pero no está documentado también se señala: la documentación está desactualizada.

Nunca inventes una intención para fabricar una brecha. Si el documento calla, di que calla.

## Niveles de verificación de un entregable

| Nivel | Significado |
|---|---|
| Declarado | Alguien lo dijo |
| Visto | Observado funcionando en el entorno acordado |
| Probado | Se ejecutó una prueba o caso y se conservó el resultado |
| Aceptado | Validado por escrito por quien lo va a usar o lo aprueba |

"Terminado" exige como mínimo **Visto** para trabajo interno y **Aceptado** para un entregable al cliente.

## Checklist previo a la entrega

Plantilla: `assets/qa-delivery-checklist.md`. Mínimos:

- El criterio de "Terminado cuando" está demostrado.
- Los datos son correctos y tienen fuente.
- No hay información fuera del límite autorizado.
- Estándares del cliente auditados (`/pm:client-governance`).
- La documentación coincide con lo construido.
- Revisión independiente hecha (alguien que no lo construyó).

## Aprobaciones

Plantilla: `assets/approvals.md`. Para cada entregable registra: quién aprueba, qué se le mostró, cuándo, cómo quedó registrado (correo, ticket, minuta) y cualquier fecha límite contractual. Si un área que debe aprobar no responde, escala el mismo día y documenta la ruta alterna acordada.

## Compuerta de lanzamiento

Aplica a todo lo que entra en uso real, no solo a un despliegue web.

1. **Etapa completa:** las compuertas anteriores están demostradas o tienen una excepción registrada.
2. **Evidencia propia:** quien lanza vuelve a ejecutar las verificaciones; un reporte heredado es solo una afirmación. Lee el código de salida real, no el resumen.
3. **Revisión independiente:** alguien (o algo) distinto del autor revisa todo lo que se entrega, y se repite tras cada corrección hasta que no queden hallazgos graves.
4. **Vista previa del dueño:** quien aprueba ve el producto como lo verá el usuario antes del lanzamiento.
5. **Plan de rollback:** cómo volver al estado anterior, quién decide y con qué rapidez.
6. **Comunicación:** quién avisa a quién, cuándo y con qué mensaje; el soporte está listo.
7. **Lo omitido se declara:** las precondiciones que el dueño dispensa se registran como dispensadas, nunca como cumplidas.
8. **Sin lanzamientos en los días que el perfil prohíbe** (por ejemplo, los viernes).
9. **Verifica el servicio:** después del lanzamiento, confirma que lo que se está sirviendo es lo que se revisó.

## Notas de versión

Se escriben para el usuario, no para el equipo: qué cambió para él, cómo le afecta y qué debe hacer. Sin jerga ni identificadores internos. El procedimiento completo y la plantilla están en `/pm:cadence`.

## Revisiones y auditorías

La revisión independiente aplica a cualquier tamaño de cambio: un revisor nuevo, un sujeto calculado mecánicamente, triaje de cada hallazgo antes de actuar y una regla de paro (ningún hallazgo introducido por encima de Bajo, ningún Alto o Crítico de cualquier antigüedad abierto). Las auditorías estáticas de seguridad y rendimiento se proponen en cada versión y se ejecutan solo si se piden. La verificación de entrega encadena documentos, instrucciones de operación, revisiones, auditorías y el mapa de cobertura en un solo paquete para la firma.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/release-gate.md` | Alguien dice "súbelo"; necesitas las compuertas por etapa, fase y promoción, qué cuenta como evidencia, o el checklist de cualquier versión |
| `references/release-readiness.md` | Se promueve a producción: precondiciones, mensaje de go/no-go, orden de promoción, verificación, historial de versiones, rollback |
| `references/launch-checklist.md` | Primer lanzamiento o lanzamiento a una audiencia nueva: recursos, personas, soporte, monitoreo, día de lanzamiento, primeros días |
| `references/independent-review.md` | Preparar o ejecutar una ronda de revisión, hacer el triaje de hallazgos, decidir cuándo parar |
| `references/code-review.md` | Revisar trabajo en busca de defectos donde dos partes deben coincidir; los lentes de corrección |
| `references/intended-vs-implemented.md` | Comparar la intención documentada con lo que existe |
| `references/shipping-artifacts.md` | Definir los documentos que hacen revisable un producto construido |
| `references/document-app.md` | Escribir documentos del sistema a partir del producto, o verificarlos sin escribir |
| `references/derive-tests.md` | Construir el mapa de cobertura y los casos de prueba a partir de reglas documentadas, o verificar el mapa |
| `references/test-harness.md` | Escribir o ejecutar pruebas, una corrida en rojo o inestable, o responder "¿está verificado?" |
| `references/static-audit.md` | Elegir y acotar una auditoría de seguridad o rendimiento |
| `references/security-audit.md` | Auditar fronteras de confianza, control de acceso y exposición de datos |
| `references/performance-audit.md` | Auditar consultas, cargas, índices y caché pensando en el crecimiento |
| `references/ship-check.md` | El usuario quiere la pasada completa de "¿es seguro entregarlo?" y un paquete |
| `references/release-runbook.md` | Publicar algo más que un solo deploy (paquete, extensión, instalador, ficha, cliente más back end): un checklist con registro, quién decide, el back end primero |
| `references/release-docs-and-backend.md` | Pasos 5 a 7 del registro de una versión: pasada de documentos desactualizados, barrido del backlog, el back end primero |
| `references/release-channels.md` | Publicar en un registro, tienda, directorio o fuente de plugins: revisión de fugas, artefactos, disponibilidad, instalaciones en campo, incidencias, colaboradores |
| `references/release-deployments.md` | Demostrar que la nueva compilación sirve, que código y esquema coinciden, que todo runtime que el push no compila está actualizado; cambios de datos, vistas previas, rollback por runtime |
| `references/release-data-and-rollback.md` | Cambios de datos, vistas previas tempranas, canarios autenticados, rollback por runtime |
| `references/go-live-guards.md` | La primera promoción en orden, la verificación de lanzamiento de pago (vende solo lo que funciona), la ruta de salud y el monitor, nuevas protecciones y verificaciones alojadas |
| `references/release-records.md` | Preparar el plan, el backlog, el registro de entornos y el historial de versiones; modos de verificación sin sobrescribir registros mantenidos |
| `references/edge-and-hosting.md` | Límites del borde, direcciones de clientes, trabajo diferido, redirecciones, o un deploy que cambia el comportamiento sin ningún diff |
| `references/test-harness-layout.md` | Agregar un arnés, definir la compuerta, probar un cliente con su back end, construir la suite con sesión iniciada |
| `references/test-authenticated-suite.md` | Construir o reparar la suite que inicia sesión con cuentas reales |
| `references/test-rules-reading-runs.md` | Una corrida en rojo, inestable o sospechosamente verde; escribir aserciones y fixtures; probar la denegación en la capa de datos |
| `references/test-rules-environment.md` | Se sirvió la compilación equivocada, diferencias por máquina, corridas detenidas, aserciones de diseño, archivos de prueba generados |
| `references/test-rules-browsers.md` | Aserciones de diseño, viewports, esperas en formularios y listas, verificaciones de mismo origen |
| `references/captures-and-exploration.md` | Preparar capturas, leer una galería, planear la revisión previa al lanzamiento |
| `references/coverage-map.md` | Escribir la evidencia de una versión, decidir quién puede editar el mapa, sus secciones |
| `references/external-creates.md` | Un cambio que crea objetos en un sistema que no controlas |
| `references/vendor-surfaces.md` | Componentes o respuestas de terceros, contratos de API, vistas previas de enlaces, íconos |
| `references/correctness-lenses.md` | Los trece lentes de corrección con sus sondeos; una ronda limpia de la que dudas |
| `references/review-subcases.md` | Rendimiento o seguridad como dimensión de revisión, o un producto sin superficie web |
| `references/review-subject-scope.md` | Sujetos de revisión de primera versión o demasiado grandes, merges, revisar junto a la siguiente fase |
| `references/review-triage-cases.md` | Decidir cuánto vale un hallazgo, reparar o eliminar, un mecanismo que sigue generando hallazgos |
| `references/reviewer-setup.md` | Elegir un revisor o su alternativa, verificaciones de aislamiento, una ronda que se detuvo antes de tiempo |
| `references/scripts.md` | Los scripts del sujeto de revisión, del registro de versión y de la verificación de cobertura |

## Skills relacionadas

`/pm:records` para los niveles de evidencia y el registro de decisiones, `/pm:capacity-changes` para los cambios de alcance que surjan en la revisión, `/pm:risks` para los riesgos que la revisión descubra.

## Cómo saber que funcionó

- Ningún entregable llega al cliente sin un checklist completo y una aprobación registrada.
- Cada hallazgo de calidad cita tanto la intención documentada como la evidencia de implementación.
- Cada lanzamiento tiene un plan de rollback escrito y una lista de precondiciones dispensadas (posiblemente vacía).
- Las notas de versión no contienen identificadores internos.
