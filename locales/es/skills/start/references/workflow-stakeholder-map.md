# Flujo: stakeholder-map (mapa, plan de comunicación, notas de reunión)

Propósito: identificar a todos los afectados por una iniciativa, ubicarlos en una matriz de poder e interés, planear la comunicación por grupo y registrar las reuniones como decisiones y acciones con dueño.
Úsalo cuando: una iniciativa arranca o cambia de fase, un lanzamiento o un cambio de precios afecta a muchos grupos, o una reunión necesita una minuta estructurada.

## Parte 1: mapa de interesados y plan de comunicación

1. **Entiende la iniciativa:** qué es, su fase (planeación, construcción, lanzamiento, posterior al lanzamiento), los interesados ya conocidos, dinámicas políticamente sensibles. (`/pm:stakeholders`)
2. **Identifica a los interesados**, incluidos los que el usuario pueda pasar por alto. Internos: ingeniería, diseño, calidad, datos, legal, finanzas, marketing, ventas, soporte, dirección. Externos: clientes, socios, proveedores, reguladores, consejo. Los que más se olvidan: equipos adyacentes, ingenieros de guardia, éxito del cliente, documentación, habilitación de ventas.
3. **Mapea en la matriz:** poder alto e interés alto, gestionar de cerca; poder alto e interés bajo, mantener satisfechos; poder bajo e interés alto, mantener informados; poder bajo e interés bajo, monitorear. Registra la postura (a favor, neutral, resistente) para priorizar el esfuerzo de relación.
4. **Salida:** tabla de la matriz (interesado, rol, poder, interés, cuadrante, postura); plan de comunicación por cuadrante (interesado, canal, frecuencia, contenido, dueño), con las personas de solo monitoreo cubiertas por actualizaciones generales; posibles conflictos con su mitigación; ruta de escalación para decisiones bloqueadas; matriz de responsabilidades (área de decisión; responsable, quien rinde cuentas, consultado, informado). Usa roles, no nombres de personas, en los documentos compartidos.
5. **Ofrece:** la primera actualización para el grupo de gestionar de cerca, un brief de preparación para las conversaciones clave, una lista de verificación de comunicación recurrente. Planea el reporte semanal en `/pm:cadence`. Actualiza el mapa conforme cambie la fase.

El cuadrante de gestionar de cerca es donde se gasta la mayor parte del capital político. No olvides a los grupos posteriores (soporte, documentación, habilitación de ventas) a los que los lanzamientos suelen tomar por sorpresa.

## Parte 2: notas de reunión

1. **Acepta** una transcripción, notas preliminares, un resumen de una herramienta de transcripción o varios insumos a la vez. Si hay poco, trabaja con lo que exista y señala los vacíos. (`/pm:records`)
2. **Extrae:** participantes, temas, decisiones (acuerdos explícitos), acciones con dueño y fecha límite si se indicaron, preguntas abiertas, citas clave, contexto (tipo de reunión, proyecto).
3. **Escribe:** fecha, participantes, tipo de reunión (standup, planeación, review, uno a uno, interesados), tema; resumen (3 a 5 oraciones); decisiones clave, cada una con contexto y fundamento; tabla de acciones (número, acción, dueño, fecha límite, estado); aspectos destacados de la discusión por tema; preguntas abiertas con quién debe responderlas; siguientes pasos y siguiente reunión.
4. **Reglas:** las decisiones son la salida más valiosa; una acción sin dueño no sirve, así que señálala; mantén el resumen legible en 30 segundos para alguien que no estuvo; para reuniones de más de 60 minutos ofrece primero una versión corta; distingue "se habló" de "se decidió". Ofrece enviar las notas por correo, crear tickets o una actualización para interesados, todo como borradores para que el usuario apruebe. Registra las decisiones en el registro de decisiones y las acciones en el registro de trabajo (`/pm:records`).

## Cómo saber que funcionó

- Cada interesado tiene un cuadrante, una postura, y un canal con una frecuencia y un rol responsable.
- El plan nombra dónde chocan los intereses y quién decide cuando hay bloqueo.
- Cada acción de las notas tiene un dueño y una fecha límite o una marca explícita de pendiente, y las decisiones están separadas de los temas que solo se comentaron.
