# Marco de métricas de discovery y de producto

Propósito: elegir un conjunto pequeño de métricas que cambien el comportamiento, organizarlas (north star, entradas, salud, contramétricas) y definir umbrales de alerta y ritmo de revisión.
Úsalo cuando: inicies las métricas de un producto o funcionalidad, audites un tablero que nadie usa o definas lo que va a medir un experimento de discovery. El reporte operativo posterior al lanzamiento vive en `/pm:measure-operate`; el trabajo de análisis, en `/pm:analytics`.

## Vocabulario

- **Métrica:** cualquier cosa medible. **KPI:** pocas métricas cuantitativas clave que se siguen durante un periodo más largo. **North star metric:** un KPI centrado en el cliente que anticipa el éxito del negocio.
- Cuatro pruebas de una buena métrica: comprensible (lenguaje compartido); comparativa (a lo largo del tiempo, no una foto fija); una razón o tasa (dice más que un conteo bruto); que cambie el comportamiento. Si una métrica no va a cambiar lo que haces, es una mala métrica.
- Tipos: de vanidad vs. accionables (solo las accionables cambian el comportamiento); cualitativas vs. cuantitativas (el porqué y el qué; necesitas ambas, sigue hablando con los clientes); exploratorias vs. de reporte; rezagadas vs. adelantadas (una señal adelantada, como las quejas antes de la cancelación, acorta el ciclo de aprendizaje).

## Construir el marco

| Capa | Cantidad | Definición |
|---|---|---|
| North star | 1 | La mejor expresión del valor entregado a los usuarios. Debe medir la entrega de valor, anticipar resultados y ser accionable. Defínela con exactitud: fórmula, fuente, ventana |
| Métricas de entrada | 3-5 | Palancas que impulsan la north star; cada una directamente accionable por un equipo; más o menos mutuamente excluyentes y colectivamente exhaustivas |
| Métricas de salud | 3-5 | Barreras de protección que deben mantenerse estables (errores, latencia, volumen de soporte, satisfacción, cancelaciones); define el rango saludable y el umbral de degradación |
| Contramétricas | 1-2 | Detectan que se está optimizando lo equivocado (para usuarios activos diarios, da seguimiento a la calidad de la sesión) |
| Métricas de negocio | según se necesite | Ingresos, costo, economía unitaria |

Cadena: entrada -> north star -> resultado de negocio. Cuando una métrica se vuelve una meta deja de ser una buena medida, así que toda meta lleva una contramétrica.

## Especificar cada métrica

`Métrica | definición exacta (numerador, denominador, ventana) | fuente de datos | visualización | responsable | meta | valor actual | umbral de alerta`

Umbrales de alerta por métrica: verde (rango saludable), amarillo (investigar), rojo (actuar de inmediato), más la frecuencia de revisión, a quién se alerta, por qué canal y el tiempo de respuesta esperado.

## Diseño del tablero

Banda superior: la north star con su valor actual y la tendencia frente al periodo anterior. Parte media: las métricas de entrada, cada una con una minigráfica (sparkline). Banda inferior: las métricas de salud. Al fondo: las métricas de negocio. Antes del lanzamiento, define las métricas ahora y marca las líneas base que se calibrarán después del lanzamiento.

## Ritmo de revisión

| Cadencia | Qué |
|---|---|
| Diaria | Vistazo a la north star y la salud; flujos operativos |
| Semanal | Tendencias de entrada, discutidas en la reunión del equipo |
| Mensual | North star, métricas de negocio, avance de metas; ¿las entradas siguen impulsando la north star? |
| Trimestral | Recalibrar el marco mismo |

## Pasos para auditar un tablero existente

1. Prueba cada métrica contra los cuatro criterios. 2. Elimina o renombra las métricas de vanidad. 3. Clasifica en adelantadas y rezagadas. 4. Confirma que cada métrica clave sea una buena métrica. 5. Elige un problema y profundiza en los datos. Empieza con menos métricas, bien instrumentadas, en lugar de un tablero desbordado.

## Cómo saber que funcionó

- Una north star con definición exacta, de 3 a 5 entradas con responsables y al menos una contramétrica.
- Cada métrica tiene un umbral y una persona nombrada que actúa cuando pasa a amarillo o rojo.
- El ritmo de revisión está en un calendario y la última revisión cambió una decisión.
