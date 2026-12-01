# Métricas de adopción y de lanzamiento

Propósito: definir, antes del lanzamiento, qué números mostrarán si el producto se está usando y entregando valor, con fuentes, dueños y umbrales, para que las primeras semanas se lean contra criterios y no contra impresiones.

Úsalo cuando: planeas un lanzamiento, armas un tablero o reporte, o necesitas explicar si la adopción va por buen camino. Los tipos de métrica están listados en la skill measure-operate; la revisión que las lee está en `references/post-launch-review.md`.

## Paso 1: Parte de la promesa

Escribe en una oración el valor que promete el producto y para quién es. Luego pregunta qué comportamiento observable, si aumentara, mostraría que esa promesa se está cumpliendo. Ese comportamiento es el candidato a estrella del norte. Evita los conteos de vanidad (registros, vistas de página) salvo que se conecten con el comportamiento.

## Paso 2: Define el conjunto de métricas

Usa un conjunto pequeño: una estrella del norte, unas pocas métricas de adopción, una o dos de calidad, una de resultado y métricas de entrega para el equipo. Para cada una, llena la ficha:

| Campo | Contenido |
|---|---|
| Nombre y definición | Fórmula exacta, qué cuenta y qué no |
| Pregunta que responde | La decisión que apoya |
| Fuente | Sistema, tabla o reporte; quién lo produce; qué tan fresco está |
| Dueño | Quién la vigila y actúa |
| Frecuencia | Cuándo se mide y se revisa |
| Línea base | Valor antes del lanzamiento, o "ninguna, primera medición el [fecha]" |
| Umbrales | Bueno, vigilar, malo, con la acción que dispara cada uno |
| Cortes por segmento | Por área, rol, cohorte, canal |

Una métrica sin umbral no es un criterio. Una métrica sin fuente nombrada no es confiable.

## Paso 3: Embudo de adopción

Define las etapas para tu producto y mide cada una:

1. **Alcance:** personas que podrían usarlo y a quienes se les dijo cómo.
2. **Activación:** personas que completaron la primera acción significativa.
3. **Hábito:** personas que regresan al ritmo esperado (semanal para una tarea semanal).
4. **Profundidad:** cuánto del producto usan y para qué tareas.
5. **Promoción o dependencia:** personas que piden más, lo recomiendan o dejaron de hacerlo a la manera anterior.

Da seguimiento también a lo inverso: áreas o personas sin uso, puntos de abandono, tiempo hasta el primer valor y tiempo desde el último uso. Habla con quienes no lo usan: los números muestran quién se fue, no por qué.

## Paso 4: Métricas de la ventana de lanzamiento

Para los primeros días y semanas, agrega una lista corta que se lea con frecuencia:

- Activación en los primeros días después de dar acceso.
- Contactos de soporte por usuario activo, y los motivos principales.
- Errores, intentos fallidos y momentos lentos que afectan a los usuarios.
- Incidentes y tiempo de resolución.
- Retroalimentación recibida y su clasificación (error, cambio, necesidad nueva, pregunta).
- Entrega: hitos, dependencias a tiempo (`/pm:cadence`).

Fija un ritmo de revisión: diario al principio, luego semanal, luego en la fecha de revisión posterior al lanzamiento acordada.

## Paso 5: Barandales

Empareja cada métrica de crecimiento con un barandal para que no se manipule ni sea dañina: velocidad con calidad, uso con satisfacción, automatización con tasa de error. Define de antemano qué resultado dispara pausar, corregir o revertir (`/pm:quality-launch`).

## Paso 6: Reporta con honestidad

Muestra el número, su definición, su umbral, el segmento y la tendencia. Indica lo que el número no muestra. Di cuándo un cambio está dentro de la variación normal. El reporte de una métrica sin umbral, o con una fórmula sin definir, es un borrador. Las cifras ejecutivas siguen las reglas de voz del proyecto (`/pm:stakeholders`): siempre fechas, cifras solo donde se piden, el detalle en un adjunto.

## Errores comunes

- Medir lo que es fácil en lugar de lo que muestra valor.
- Sin línea base, así que el primer número no se puede interpretar.
- Promedios que esconden un área con uso cero.
- Contar las cuentas creadas como adopción.
- Cambiar la definición a medias sin registrarlo.

## Cómo saber que funcionó

- La métrica estrella del norte tiene definición, fuente, dueño, línea base (o fecha de primera medición) y umbrales con acciones.
- Cada etapa de adopción se mide, incluidos quienes no han empezado.
- Cada métrica de crecimiento tiene un barandal.
- Los reportes muestran definición, umbral y tendencia, y todo cambio de definición queda registrado.
