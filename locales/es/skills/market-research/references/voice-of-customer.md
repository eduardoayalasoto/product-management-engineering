# Voz del cliente

Propósito: montar y operar un programa continuo que recopile, organice y actúe sobre lo que dicen los clientes, para que llegue a las decisiones de producto de forma regular y no a ráfagas.
Úsala cuando: la retroalimentación esté dispersa en bandejas de entrada y herramientas, nadie sea su responsable, los temas solo salgan a la luz durante crisis, o quieras un insumo regular de clientes para la planeación.

## Fuentes y para qué sirve cada una

| Fuente | Sirve para | Ten cuidado con |
|---|---|---|
| Tickets y chats de soporte | Dolores, defectos, confusión, costo del soporte | Sesgo hacia quienes contactan a soporte |
| Notas de ventas y de éxito del cliente | Razones de compra, objeciones, pérdidas, expansión | Interpretación del representante; captura las palabras textuales |
| Encuestas (de relación y por evento) | Tendencias, comparación entre segmentos | No respuesta, cobertura (`references/survey-design.md`) |
| Entrevistas | Razones y contexto | Muestras pequeñas (`/pm:discovery`) |
| Reseñas y foros públicos | Lenguaje sin filtro, comparaciones con competidores | Los extremos están sobrerrepresentados |
| Avisos de retroalimentación dentro del producto | Retroalimentación contextual en el momento de uso | Interrumpir tareas |
| Datos de uso y cancelaciones | Lo que la gente realmente hace; por qué se va | Requiere captar la razón al salir |
| Paneles asesores o de clientes | Profundidad con clientes comprometidos | No son representativos |

## Diseño del programa
1. **Propósito y responsable**: nombra las decisiones que alimenta y un responsable (un rol, no una persona).
2. **Captura**: una vía de entrada por fuente hacia un único repositorio; campos obligatorios: fecha, fuente, segmento, tipo de cliente, texto textual, área del producto. Elimina los datos personales o guárdalos por separado con acceso limitado.
3. **Etiqueta**: una taxonomía compartida (área del producto, trabajo, tema, sentimiento, gravedad, solicitud o dolor). Revisa y fusiona etiquetas cada mes.
4. **Vincula con cuentas y segmentos** para poder ponderar el volumen según quién habla (ingresos, antigüedad, segmento).
5. **Analiza** con una cadencia fija: triaje semanal de lo urgente, revisión mensual de temas (`references/sentiment-analysis.md`), síntesis profunda trimestral (`references/research-synthesis.md`).
6. **Actúa y cierra el ciclo**: cada tema principal se convierte en una decisión, un elemento del backlog, un "ahora no" documentado con su razón, o una pregunta de investigación. Informa a los clientes que lo plantearon qué pasó.
7. **Mide el programa**: tiempo de la retroalimentación a la decisión, proporción de los temas principales con una decisión registrada, tasa de cierre del ciclo, cobertura por segmento.

## Reglas de triaje
- **Urgente** (pérdida de datos, seguridad, protección, caída del servicio): encamínalo de inmediato a la ruta de incidentes (`/pm:measure-operate`).
- **Dolor de alta gravedad o frecuencia**: a la revisión mensual con evidencia.
- **Solicitud de función**: captura el trabajo de fondo y el contexto; no registres ideas de solución como demanda.
- **Elogio**: etiqueta y comparte; muestra qué proteger.

## Rituales
- Semanal: revisión de cinco minutos de los temas nuevos en la reunión del equipo.
- Mensual: reporte de temas para el liderazgo de producto con los cinco temas principales, la tendencia y las decisiones.
- Trimestral: presentación de conclusiones de clientes; alimenta la planeación (`/pm:cadence`, `/pm:definition`).
- En cada lanzamiento: revisa la retroalimentación sobre el área modificada a las dos y a las seis semanas.

## Plantilla de reporte (mensual)
`Periodo | Volumen por fuente | Temas principales con conteos y segmentos | Tendencia de sentimiento | Citas notables (por segmento) | Decisiones tomadas | Elementos cerrados con clientes | Brechas (segmentos o fuentes subrepresentados)`

## Errores comunes
- Una taxonomía de etiquetas que crece sin límite.
- Contar el volumen por el canal más ruidoso en lugar de por valor del cliente y segmento.
- Recopilar sin responsables ni decisiones.
- Usar citas textuales con nombres adjuntos.
- Tratar las solicitudes como especificaciones.

## Cómo saber que funcionó
- Cada fuente fluye a un solo repositorio con los mismos campos obligatorios, y un rol es dueño del programa.
- Los temas mensuales tienen conteos, segmentos y una decisión registrada o un aplazamiento razonado.
- A los clientes que dieron retroalimentación sobre los temas principales se les informó el resultado, y el cierre del ciclo se mide.
