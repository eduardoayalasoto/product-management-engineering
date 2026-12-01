# Auditoría de seguridad (estática)

Propósito: mapear los puntos de entrada a las fronteras de confianza y a los destinos peligrosos, comparar la intención con la implementación, refutar cada candidato y reportar solo lo que sobrevive, con evidencia citada.

Úsalo cuando: una versión propone una pasada de seguridad, el control de acceso o la exposición de datos está en duda, o el producto maneja datos o dinero de otras personas. El alcance y las reglas compartidas con la auditoría de rendimiento están en `references/static-audit.md`.

## 1. Mapea los puntos de entrada y los destinos

Lee completo cada archivo del alcance (primero el recall), luego encuentra quién los llama y los destinos posteriores.

- **Puntos de entrada:** handlers de solicitudes y de llamadas remotas, funciones serverless, webhooks, consumidores de colas, handlers de carga de archivos, callbacks de inicio de sesión, endpoints disparados por programadores de tareas.
- **Destinos (sinks):** consultas y filtros en crudo; ejecución de comandos; evaluación dinámica de código e importaciones dinámicas; renderizado de HTML y plantillas; solicitudes salientes; rutas de archivos; escrituras de permisos y roles; logs y analítica; deserializadores y extracción de archivos comprimidos; encabezados de respuesta y directivas de caché; prompts y llamadas a herramientas de agentes automatizados.

Para cada valor que llega a un destino, decide si un atacante puede influir en él y rastréalo hasta su origen.

## 2. Inspecciona las cuatro rutas de mayor valor

Autorización, acceso a datos, sesión e identidad, y codificación de entrada a salida, a través de archivos. Compara handlers hermanos: si uno aplica una verificación que otro omite, la omisión es un hallazgo. La entrada de un módulo que llega a una operación peligrosa en otro es donde se esconden los bugs reales.

## 3. Contrasta con la intención

Aplica `references/intended-vs-implemented.md` contra los documentos del sistema. Una regla documentada pero no aplicada es un hallazgo por sí sola. Si no hay documentos, dilo y recomienda crearlos primero.

## 4. Auto-refuta cada candidato

Conserva el candidato salvo que la evidencia en una ubicación específica muestre alguna de estas: un sanitizador, codificador, validador o verificación de autorización real lo detiene en el destino; el destino no es peligroso (tipado, fijo en el código, aislado); una barrera del lado del cliente se vuelve a aplicar en el servidor; una credencial sin validar se reenvía de inmediato a un sistema que sí la valida; una bandera controla la ruta y los usuarios no pueden influir en ella por solicitud; la ruta es inalcanzable en producción.

Nombra primero al atacante y a la víctima. Refuta solo cuando la única víctima es el atacante en su propio dispositivo, cuenta o datos y no se cruza ninguna frontera de sistema compartido ni de privilegios. Nunca apliques esa refutación a destinos de solicitudes salientes, facturación o cuotas compartidas, exposición de datos, flujos entre clientes o entre principales, ni ejecución y renderizado del lado del servidor. Nunca refutes solo porque el código es viejo.

## 5. Verifica las citas

Vuelve a abrir cada ubicación citada; confirma que la línea y el texto citado están vigentes.

## 6. Reporta con una red de seguridad de cobertura

Asocia cada hallazgo que sobrevive con una lista estándar de las diez categorías principales de riesgo de aplicaciones web. Para cada categoría sin hallazgos escribe "examinada, sin hallazgos" o "no examinada" con el motivo. Tres categorías se subestiman con facilidad: fallas criptográficas (credenciales, tokens o datos personales en texto plano o débilmente protegidos; tokens predecibles), componentes vulnerables (solo donde exista un camino de explotación alcanzable, no por deriva de versiones) y fallas de registro (denegaciones de acceso y acciones privilegiadas que no dejan rastro).

## Checklist de lo que más se escapa

- Clientes de datos con privilegios que se saltan las reglas a nivel de fila: toda decisión de autorización debe estar entonces en el código; señala las consultas que no tengan el filtro de propietario o de tenant.
- Claims de un proveedor de identidad externo en los que se confía sin revisar cómo se asocian con el alcance de los datos.
- Verificación sobre un identificador, acción sobre otro que nunca se demuestra que le pertenezca.
- Señales de solicitud falsificables: endpoints protegidos por un parámetro de consulta, un encabezado adivinable o una carga sin firmar en lugar de una autenticación real; peor cuando modifican datos, envían mensajes o disparan uso de pago.
- Codificar para el destino, no solo validar la entrada; política de seguridad de contenido que falta, usa comodines o permite scripts en línea.
- Inyección de prompts y abuso de agentes: contenido no confiable que llega al prompt de un modelo; texto del atacante que dirige una llamada a una herramienta privilegiada; exfiltración de instrucciones o secretos; salida del modelo sin validar que fluye hacia una consulta, un comando o una página.
- Falsificación de solicitudes del lado del servidor y abuso de renderizadores: direcciones o marcado influidos por el atacante que llegan a un fetch o a un renderizador.
- Diferencias entre validador y consumidor: patrones sin anclar, listas de permitidos por prefijo, normalización en un solo lado.
- Caminos que fallan abierto: ramas de error, timeout, fallo de caché, caché vencida y banderas que por defecto permiten.
- Secretos y datos personales en logs, trazas, analítica o cuerpos de error.
- Violaciones de solo datos públicos: rutas públicas o de bots que traen de más campos privados.

## Anclas de severidad

- **Crítica:** acceso sin autenticar o entre clientes a datos, dinero o ejecución.
- **Alta:** un usuario autenticado cruza una frontera de privilegios o de clientes, o se filtran secretos o datos personales.
- **Media:** una frontera que se sostiene solo por accidente (camino que falla abierto, señal falsificable) o que requiere una precondición poco probable.
- **Baja:** una brecha de defensa en profundidad sin un camino directo de explotación.

Empieza por la mayor severidad; pasados unos doce hallazgos, consolida la cola por causa raíz.

## Formato del hallazgo

```
N. [Severity] [Category] [location]
   Evidence: [location - verbatim snippet]
   Attack scenario: attacker -> sink -> impact, step by step
   Impact: what data or functionality is compromised
   Fix: concrete change
```

No reportes endurecimiento genérico sin impacto concreto, componentes desactualizados sin camino alcanzable, ni código de pruebas que no se entrega.

## Cómo saber que funcionó

- Cada hallazgo cita el código que acusa en una ubicación vigente y nombra al atacante y a la víctima.
- Cada categoría de las diez principales está marcada con hallazgos, "examinada, sin hallazgos" o "no examinada".
- Las excepciones de refutación se aplicaron correctamente (ningún hallazgo entre clientes o saliente se descartó como autodaño).
- La auditoría no modificó lo que auditó.
