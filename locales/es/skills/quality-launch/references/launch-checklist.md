# Checklist de lanzamiento

Propósito: todo lo necesario alrededor de un lanzamiento más allá de la compuerta técnica: primera promoción, personas y comunicación, preparación del soporte, monitoreo, día de lanzamiento y primeros días posteriores.

Úsalo cuando: un producto o una funcionalidad importante entra en uso real por primera vez, o para una audiencia que aún no lo ha usado. Las precondiciones técnicas están en `references/release-readiness.md`; los principios, en `references/release-gate.md`.

## 1. Decide que está listo

- El dueño ha dicho que el producto está listo para una audiencia real, una vez que existen la puerta de entrada y las páginas legales.
- Las compuertas anteriores están demostradas o tienen una excepción registrada.
- Los criterios de éxito y las primeras métricas están definidos (`/pm:measure-operate`).
- El lanzamiento no se programa en un día que el perfil del proyecto prohíbe (por ejemplo, un viernes), ni cuando las personas que resolverían los problemas están ausentes.

## 2. Recursos de producción, separados de desarrollo

- Dominio, certificados y acceso a proveedores acotados y registrados.
- Una instancia de producción del proveedor de identidad con sus propias llaves, registros de correo y consentimiento expreso a los documentos legales requeridos al registrarse.
- Una cuenta de pagos real conectada cuando el producto cobra.
- Un almacén de datos de producción, creado vacío; sus migraciones esperan al go, como todo cambio en producción.
- Secretos de producción generados desde cero, nunca copiados de desarrollo; se colocan en el entorno de producción solo en el momento de la promoción, después de fijar la línea de trabajo a los valores de desarrollo (si no, la siguiente publicación lee y escribe en producción).
- Cada cambio en un proveedor tiene una captura de pantalla con fecha.

## 3. La primera promoción

Ejecuta el procedimiento de preparación de versión con el producto completo como rango. La ronda de revisión cubre todo lo que el producto contiene, antes de que exista la línea de versión, y el brief dice que aún nada está en vivo, de modo que cada hallazgo cuenta como introducido. En orden, desde una copia limpia en la versión revisada: aplica cada cambio de datos y vuelve a leer el registro; fija la línea de trabajo a los valores de desarrollo; crea la línea de versión con la versión revisada y apunta producción a ella; coloca los valores de producción y lanza un deploy de producción nuevo (un cambio de configuración solo surte efecto en un deploy nuevo, un valor compilado solo en una reconstrucción); asocia el dominio propio y espera el certificado. Reapuntar un registro que ya sirve algo se nombra en el mensaje de go y espera al go.

Terminado cuando: producción sirve la versión revisada (sondas de lo agregado y de lo quitado); cada runtime junto a la app ejecuta la compilación de producción con las llaves de producción; la ruta de salud responde; un desconocido puede registrarse desde un teléfono con el consentimiento visible y la cuenta se lee de vuelta desde los almacenes de identidad y de datos de producción; cada token pertenece a un solo entorno, está acotado y registrado, y los de duración limitada se revocan; nada de lo que se vende está sin construir; las páginas legales coinciden con el producto y el dueño aprobó su texto; ningún documento sigue describiendo producción como no construida; el registro de entornos tiene el mapeo verificado y la fecha.

## 4. Personas y comunicación

| Elemento | Verificación |
|---|---|
| Interesados | A cada grupo se le dijo qué cambia, cuándo y qué debe hacer (`/pm:stakeholders`) |
| Usuarios | Notas de versión redactadas en términos del usuario (`/pm:cadence`); capacitación o guía lista para los primeros usuarios |
| Soporte | Canal, horario, escalamiento y problemas conocidos entregados al soporte antes del lanzamiento; una forma de reportar problemas |
| Equipos internos | Ventas, éxito, operaciones y documentación informados; quienes mantienen lo que se reemplaza conocen la fecha |
| Dueños de los mensajes | Quién envía cada mensaje, cuándo y por qué canal; todos los borradores aprobados |
| Rollback | Quién decide, con qué rapidez y si se ha ensayado |

## 5. Monitoreo

- Una ruta de salud que responde éxito solo cuando la configuración se leyó y el almacén de datos respondió, y que devuelve un conteo, nunca una fila.
- Una sonda externa de esa ruta que verifica el campo del almacén de datos, no solo el código de estado, confirmada desde una segunda ubicación; un latido para cada job programado; una ruta de alertas comprobada con una falla controlada. Mientras no se haya hecho ese simulacro, reporta el monitor como aún no comprobado.
- Decide si habrá una página de estado y quién puede verla antes de que el servicio de monitoreo cree una.
- Registra qué sondea el monitor y a quién alerta, porque eso vive en un servicio que el repositorio no muestra.
- Incorpora las nuevas guardas que fallan cerrado (verificaciones estrictas que bloquean una compilación) como un cambio aparte después de confirmar el producto, nunca junto con el producto que protegen; propón automatización alojada cuando haya una audiencia o un segundo colaborador.

## 6. Día de lanzamiento

- Vuelve a ejecutar tú mismo las verificaciones sobre la versión exacta; lee los códigos de salida reales.
- Promueve, verifica en orden y haz el smoke al final.
- Vigila las métricas y el canal de soporte en los intervalos acordados; mantén localizable a quien decide el rollback.
- Anuncia solo después de que la verificación muestre que la versión nueva está sirviendo. Nunca anuncies una publicación como en vivo antes de que sirva la versión.

## 7. Primeros días

- Revisa la adopción y los incidentes a diario al principio (`/pm:measure-operate`).
- Registra los problemas como registros (`/pm:risks`), decisiones (`/pm:records`) y cambios (`/pm:capacity-changes`).
- Realiza la revisión posterior al lanzamiento en la fecha acordada.

## Cómo saber que funcionó

- El "terminado cuando" de la primera promoción se cumple con evidencia, no con intención.
- El soporte, los interesados y los usuarios fueron informados antes de que el cambio los alcanzara.
- El monitor se comprobó con una falla controlada, o se reporta como no comprobado.
- Una persona con nombre es dueña de la decisión de rollback y la revisión de los primeros días está programada.
