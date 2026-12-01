# Definiciones de métricas

Una especificación de métrica que elimina la ambigüedad: una definición, una fuente, un responsable y umbrales explícitos. Una métrica sin umbral no es un criterio.

Úsalo cuando: agregues una métrica a un dashboard, resuelvas un desacuerdo sobre un número, entregues métricas a otro equipo o antes de escribir una consulta.

## Plantilla de especificación

| Campo | Contenido |
|---|---|
| Nombre | Nombre llano, único en todo el catálogo |
| Pregunta que responde | La decisión que informa |
| Definición | Exacta: numerador, denominador, ventana de tiempo, unidad |
| Inclusiones y exclusiones | Cuentas de prueba, usuarios internos, bots, reembolsos, usuarios de prueba gratuita |
| Fuente del evento o tabla | Sistema de registro, nombres de tablas o eventos, la lógica del campo |
| Grano | Una fila por qué (usuario, cuenta, día) |
| Zona horaria y calendario | Cuál, y cómo se cortan las semanas y los meses |
| Actualización y latencia | Con qué frecuencia se actualiza; cuándo un periodo es definitivo |
| Responsable | Un rol que responde por la definición y la calidad |
| Umbrales | Valores bueno, vigilar y malo; dirección (más alto es mejor o más bajo) |
| Regla de alerta | Condición, destinatario, tiempo de respuesta |
| Métricas relacionadas | Entradas, salvaguardas, contramétricas |
| Límites conocidos | Sesgos, puntos ciegos, brechas de datos |
| Versión y bitácora de cambios | Fecha, cambio, razón, quién aprobó |

## Escribe la definición

- Escríbela como un cálculo que cualquiera pueda reproducir: "usuarios con al menos un [evento] en los últimos 7 días / usuarios con una cuenta creada hace al menos 7 días".
- Nombra la identidad usada (usuario, cuenta, dispositivo) y cómo se manejan las fusiones.
- Indica qué cuenta como activo, calificado o perdido en términos de eventos, no de adjetivos.
- Incluye la semántica del rango de fechas: inclusivo o exclusivo, móvil o de calendario.

## Umbrales

Básalos en el historial y en la decisión que impulsan: bueno (sin acción), vigilar (investigar), malo (actuar). Escribe el razonamiento. Revísalos cuando cambie el producto o el segmento.

## Verificaciones de calidad

- Dos analistas calculan el mismo número solo con la especificación.
- La especificación incluye la consulta o un enlace a ella, mantenida en solo lectura.
- Los cambios en una definición crean una nueva versión y anotan la ruptura en la serie.
- La métrica cambia el comportamiento: alguien sabe qué haría si se moviera (`references/metrics-dashboard.md`).

## Tabla de catálogo

| Métrica | Responsable | Fuente | Bueno | Vigilar | Malo | Versión |
|---|---|---|---|---|---|---|

## Privacidad

Define las métricas sobre agregados o identificadores seudónimos; registra qué campos son datos personales y quién puede acceder a ellos.

## Cómo saber que funcionó

- Dos personas calculan el mismo valor solo con la especificación.
- Cada métrica tiene un responsable, una fuente y umbrales de bueno, vigilar y malo.
- Los cambios de definición se versionan con la fecha y la razón.
