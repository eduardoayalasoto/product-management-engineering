# Activación y retención

Define el momento en que un usuario nuevo obtiene valor por primera vez (activación), encuentra dónde se van cayendo y elige las correcciones. La medición de la retención en sí vive en `/pm:analytics`.

Úsalo cuando: los registros no se convierten en usuarios activos, la retención temprana es débil o el onboarding necesita rediseñarse.

## Define la activación

La activación es la primera acción que predice la permanencia, no un registro ni un inicio de sesión. Encuéntrala comparando usuarios retenidos y usuarios perdidos: ¿qué acción temprana (en los primeros días) los separa más? Exprésala como un evento con una ventana de tiempo, por ejemplo "completa la tarea principal dentro de los siete días posteriores al registro".

| Campo | Contenido |
|---|---|
| Evento de activación | La acción precisa |
| Ventana | Tiempo permitido después del registro |
| Evidencia | Comparación de cohortes que lo respalda |
| Tasa y línea base | Proporción de usuarios nuevos que lo alcanzan |
| Tiempo al valor | Mediana del tiempo del registro al evento |

## Diagnostica la caída

Construye el embudo del registro a la activación y anota la caída más grande. Luego clasifica la causa:

| Causa | Señal típica | Corrección típica |
|---|---|---|
| Valor poco claro | Salida rápida; sin primera acción | Promesa más nítida en la página; guía en la primera ejecución |
| Demasiada fricción | Se estanca en formularios, configuración o integraciones | Menos pasos; valores predeterminados; herramientas de importación |
| Usuario equivocado | Nunca encaja con el perfil | Afinar la segmentación y la calificación |
| Falta de disparador | Nunca regresa después del primer día | Recordatorios ligados al avance, no ruido |
| No llega al valor | Lo intenta y luego se desvanece | Camino más corto al primer resultado; plantillas; ejemplos |

Combina los números con evidencia cualitativa: grabaciones de sesiones, entrevistas breves con quienes abandonaron.

## Palancas de retención

- Hábito: una razón recurrente para volver (una tarea, un reporte o una notificación periódica de algo relevante).
- Profundidad: descubrir más del valor del producto (segundo y tercer caso de uso).
- Costo de cambio: datos, integraciones y colaboradores que hacen costoso irse, ganado por valor y no con trucos de dependencia forzada.
- Contacto de soporte y de éxito para las cuentas con señales de riesgo.

## Plantilla de plan

| Paso | Métrica | Línea base | Meta | Intervención | Responsable | Prueba |
|---|---|---|---|---|---|---|

Prioriza por impacto en la tasa de activación y por costo de construcción; prueba un cambio a la vez con un experimento (`/pm:analytics`).

## Salvaguardas

No infles la activación con acciones triviales. Da seguimiento a la retención posterior de los usuarios activados para confirmar que el evento realmente predice la permanencia.

## Cómo saber que funcionó

- La activación es un solo evento con una ventana de tiempo, respaldado por una comparación de cohortes.
- La caída más grande del embudo tiene una causa diagnosticada y una prueba con responsable asignado.
- Los usuarios activados muestran mayor retención posterior que el resto, lo que confirma la definición.
