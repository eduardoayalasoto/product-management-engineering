# Flujo: plan-launch (salida al mercado, precios, crecimiento, posicionamiento)

Propósito: construir un plan de salida al mercado desde los primeros principios y, según se necesite, sumar precios, mecanismos de crecimiento y materiales de marketing.
Úsalo cuando: un producto, funcionalidad, nivel o expansión de mercado está por lanzarse, cambian los precios o el crecimiento se estancó.

## Parte 1: plan de salida al mercado

1. **Entender el lanzamiento:** qué (producto nuevo, funcionalidad, nivel, expansión), etapa (prelanzamiento, inminente, posterior al lanzamiento), clientes existentes o cero, plazos y fechas fijas, presupuesto y tamaño del equipo. (`/pm:go-to-market`)
2. **Segmento cabeza de playa:** puntúa los segmentos candidatos por dolor urgente, disposición a pagar (presupuesto y autoridad), participación ganable y potencial de recomendación. Recomienda un segmento de partida con su razón; mapea los segmentos adyacentes para más adelante. "Todos" no es un segmento.
3. **Perfil de cliente ideal:** tamaño de empresa, industria, geografía, tecnologías que usa; comportamientos (descubrimiento, proceso de compra, quienes deciden); trabajos por resolver; alternativas actuales y por qué se quedan cortas; señales de calificación lo bastante específicas para reconocer a un prospecto en 30 segundos.
4. **Estrategia:** posicionamiento, mensajes por interesado (comprador, usuario, influenciador) en el lenguaje del cliente, canales ordenados por retorno esperado, tácticas de lanzamiento (prelanzamiento, semana de lanzamiento, posterior), alineación de precios, métricas de éxito.
5. **Salida:** fecha y tipo de lanzamiento; cabeza de playa (quién, por qué primero, estimación de TAM, SAM y SOM); tabla del perfil de cliente ideal; declaración de posicionamiento ("Para [quién] que [necesidad], [producto] es [categoría] que [beneficio]. A diferencia de [alternativa], nosotros [diferenciador]"); tabla de mensajes (audiencia, mensaje, prueba); tabla de canales (canal, táctica, alcance, costo, prioridad); cronograma (fase, momento, acciones, dueño); métricas a 30 y 90 días; riesgos (probabilidad, impacto, mitigación, con `/pm:risks`); plan de expansión. La actividad de prelanzamiento, como la lista de espera o la beta, importa tanto como el día del lanzamiento, y los primeros 90 días marcan la trayectoria.
6. Corre las verificaciones de preparación de `/pm:quality-launch` y una prueba de estrés (`references/workflow-pre-mortem.md`) antes de la fecha.

## Parte 2: precios

Pregunta: valor entregado, precios y empaquetado actuales, detonante (producto nuevo, cambio, presión competitiva, estancamiento), contexto de presupuesto del cliente, restricciones. Luego:

- **Modelos:** tarifa fija (producto básico), por usuario (colaboración), por uso (infraestructura, interfaces), por niveles (mercados segmentados), freemium (efectos de red), híbrido. Para cada uno: ventajas, desventajas, ajuste, enfoque de proyección.
- **Referencia** de 3 a 5 competidores mediante investigación en la web: modelo, rango, posicionamiento; anota si los precios son públicos.
- **Disposición a pagar:** con datos de encuesta usa un análisis de sensibilidad al precio por segmento; sin datos estima a partir del valor entregado, anclas y normas, y diseña una encuesta que el usuario pueda correr.
- **Recomendación:** modelo y por qué; tabla de niveles (precio, qué incluye, segmento, límite clave); estrategia de gratuidad o prueba; tabla de referencias; escenarios (conservador, esperado, optimista: supuestos, ingresos del año 1 y 2); plan de migración si hay cambio (respeto de condiciones vigentes, comunicación, plazo); experimentos de precios; riesgos; métricas (conversión por nivel, ingreso por usuario, mejoras y bajas de nivel, cancelación por sensibilidad, señales de elasticidad). El precio basado en valor supera al de costo más margen; protege siempre la confianza de los clientes existentes.

## Parte 3: crecimiento

Evalúa cinco ciclos: viral, de uso, de colaboración, de contenido generado por usuarios, de recomendación (mecanismo, requisitos, impacto, esfuerzo). Evalúa siete movimientos: entrante, saliente, de pago, de comunidad, de socios, basado en cuentas, guiado por producto (ajuste, costo de adquisición, tiempo a resultados, herramientas). Salida: tabla de ciclos con prioridad, un ciclo principal y uno secundario (cómo funciona, requisitos, métricas clave, plan), mezcla de movimientos, experimentos, métricas (métrica estrella, salud del ciclo, costo de adquisición por canal, periodo de recuperación), un plan a 90 días (mes 1 experimentos, mes 2 escalar lo que funciona, mes 3 optimizar). Señala el costo de adquisición que supere un tercio del valor de vida del cliente. Los ciclos se acumulan; las tácticas no.

## Parte 4: materiales de marketing y battlecard

Opciones de posicionamiento frente a cinco competidores, cinco ideas de campañas de bajo costo (canal, enfoque, esfuerzo), textos en tres longitudes (eslogan, pitch, página de aterrizaje) por segmento, cinco candidatos de nombre (razón, riesgo, revisar conflictos). Para una battlecard de ventas ver `references/workflow-competitive-analysis.md`. Prueba el posicionamiento en lugar de darlo por hecho y ata cada mensaje a un trabajo del cliente.

## Cómo saber que funcionó

- La cabeza de playa es un solo segmento con nombre y criterios puntuados, y el perfil de cliente ideal es lo bastante específico para calificar rápido a un prospecto.
- Las recomendaciones de precios muestran escenarios con supuestos explícitos y una ruta de migración para los clientes existentes.
- Cada canal y ciclo tiene una métrica y un dueño o experimento; nada se publica ni se envía sin aprobación.
