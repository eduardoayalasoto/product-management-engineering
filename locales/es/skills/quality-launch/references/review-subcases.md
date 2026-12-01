# Subcasos de revisión: anclas de rendimiento y seguridad

Propósito: las dos especializaciones del motor de revisión de `references/code-review.md`. El ancla cambia; la disciplina de refutación y el contrato del reporte no. Una regla de refutación se invierte para seguridad, así que lee esa sección antes de ejecutar ambas en una misma revisión.

Úsalo cuando: seleccionas rendimiento o seguridad como dimensión de una revisión de código, o el producto no tiene superficie web (una herramienta de línea de comandos, una biblioteca, un daemon) y las auditorías basadas en datos no aplican.

## Revisión de rendimiento

**Ancla:** carga de trabajo, luego demanda de recursos, luego crecimiento o contención, luego una consecuencia material. El acuerdo que se prueba es entre lo que el código supone sobre su carga de trabajo y lo que será la carga de trabajo; el código escrito contra datos semilla concuerda con un mundo que no existirá en producción.

El núcleo universal, antes de cualquier lista de verificación por tecnología:

- **Trabajo repetido:** escaneos, análisis, serialización, asignación, inicialización o E/S que se realizan de nuevo donde bastaría una sola pasada, un hoist o una reutilización.
- **Relaciones de crecimiento:** cómo escala el uso de recursos con el tamaño de entrada, la concurrencia y el tiempo transcurrido. El crecimiento superlineal en cualquiera de los tres es el hallazgo; el factor constante no.
- **Retención:** colas, búferes, cachés y colecciones que crecen sin límite, política de expulsión o contrapresión. La retención sin límite es una falla con un retraso.
- **Copia y conversión** en un camino caliente, especialmente en una frontera donde ambos lados podrían acordar una sola representación.
- **Serialización y contención:** duración y alcance de bloqueos, cuellos de botella de un solo hilo, bloqueo de cabeza de línea, trabajo retenido dentro de una sección crítica que no lo necesitaba.
- **Amplificación:** reintentos, sondeo, abanico de salida y fallos de caché que multiplican una solicitud en muchas. Verifica el multiplicador bajo falla, no bajo éxito.

Aplica las especializaciones por tecnología solo donde la tecnología exista (no reportes la ausencia de un concepto de base de datos en un programa sin base de datos). Para aplicaciones respaldadas por datos la lista de verificación está en `references/performance-audit.md`.

**Un hallazgo de rendimiento necesita los tres:** una carga de trabajo alcanzable establecida a partir del código y el contexto, un costo de recursos o relación de crecimiento, y una consecuencia material (latencia que un usuario siente, un costo pagado, un límite alcanzado, una falla). Refuta contra límites reales, amortización, reutilización, frecuencia de llamada y compromisos deliberados: un bucle anidado sobre una colección limitada a cuatro no es un hallazgo; la falta de caché en código llamado una vez al arrancar no es un hallazgo. **Etiqueta medición frente a deducción estática, nunca inventes un tiempo,** y nunca reportes caché ausente, un bucle anidado o un índice faltante como hallazgo por sí solos; sin una carga de trabajo son observaciones.

## Revisión de seguridad

**Ancla:** fuente, luego frontera de confianza, luego destino (sink), con un atacante que controla la fuente. Donde la corrección pregunta "¿puede pasar esto?", la seguridad pregunta "¿puede alguien hacer que esto pase a propósito?": un adversario construye deliberadamente la ejecución improbable.

El procedimiento completo (mapeo de puntos de entrada, los caminos de alto valor, la regla de conservar o descartar, el respaldo de cobertura, la lista de verificación de alto riesgo de omisión) está en `references/security-audit.md`; ejecútalo en lugar de repetirlo. Lo que sobrevive cuando el producto no tiene superficie web:

- **Fronteras de confianza:** cada punto donde los datos pasan de un origen menos confiable a un contexto más confiable: argumentos, entorno, archivos de configuración, entrada estándar, nombres de archivo, miembros de archivos comprimidos, respuestas de red, superficies de plugins, estado deserializado y salida de modelos.
- **Destinos (sinks):** donde un valor se convierte en una instrucción: ejecución de procesos, evaluación dinámica, construcción de consultas, resolución de rutas, renderizado de plantillas, deserialización, solicitudes salientes, escrituras de permisos y registro.
- **Inyección por confusión de representación:** un valor interpretado en la sintaxis del destino en lugar de como datos opacos; codifica para el destino, no en la entrada (el mismo desacuerdo del lente 10 de corrección, con un adversario dirigiéndolo).
- **Diferenciales entre validador y consumidor:** la verificación y el uso discrepan sobre qué significa el valor: patrones sin anclar, listas de permitidos por prefijo, normalización de un lado, validación sobre una representación y ejecución sobre otra.
- **Caminos que fallan abiertos:** ramas de error, tiempo de espera, cancelación, fallo de caché y de borde que por defecto permiten (el lente 12 de corrección los encuentra; seguridad decide qué cuestan).
- **Secretos y datos sensibles en tránsito al lugar equivocado:** registros, traces, cuerpos de error, archivos temporales, volcados de fallas, cualquier cosa que un usuario local sin privilegios pueda leer.
- **Privilegio e identidad:** como qué principal se ejecuta una operación, y si la verificación y la acción nombran el mismo objeto.

### La regla de refutación invertida

Bajo corrección, un defecto que solo daña a quien lo activó sigue siendo un defecto. Bajo seguridad normalmente no es un hallazgo: si la única víctima es el atacante, en su propia máquina, cuenta, inquilino o datos, y no se cruza ningún sistema compartido ni frontera de privilegio, descártalo. **La refutación está prohibida** para destinos de red saliente, facturación o cuota compartida, exposición de datos, flujos entre inquilinos o entre principales, y ejecución o renderizado del lado del servidor.

Mantén las pruebas separadas por hallazgo al ejecutar ambas dimensiones: un defecto descartado como hallazgo de seguridad aún puede ser un hallazgo de corrección con una consecuencia real, y se reporta como tal.

**Un hallazgo de seguridad necesita cinco cosas,** con el disparador leído de forma adversarial: una obligación sustentada (el supuesto de confianza y qué lo establece); una ejecución factible que incluya quién es el atacante y qué controla; una contradicción concreta (la frontera que no se sostiene); una consecuencia observable que nombre a la víctima, que no debe ser solo el atacante; y un contraargumento examinado (una verificación real en el destino, un camino inalcanzable, un validador previo, un destino no peligroso). Los hallazgos son resultados de revisión, no exploits confirmados; dilo.

## Cómo saber que funcionó

- Cada hallazgo de rendimiento declara su carga de trabajo, su relación de crecimiento y su consecuencia, y etiqueta medido frente a deducido.
- Cada hallazgo de seguridad nombra atacante, fuente, destino y víctima, y uno descartado declara qué refutación aplicó.
- Cuando se ejecutaron ambas dimensiones, un elemento descartado por seguridad aun así se consideró como hallazgo de corrección.
