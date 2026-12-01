# Flujo: analyze-data (consultas, cohortes, resultados de experimentos)

Propósito: responder preguntas de producto con datos: escribir consultas a partir de lenguaje natural, analizar la retención por cohorte y decidir si un experimento debe lanzarse, extenderse o detenerse.
Úsalo cuando: tienes datos de uso o resultados de experimentos, o debes hacerle una pregunta precisa a un analista.

Los tres modos corren con `/pm:analytics`; las decisiones posteriores van a `/pm:definition` y `/pm:records`.

## Modo A: escribir una consulta

1. Interpreta la pregunta: métricas, dimensiones, filtros, rango de tiempo y granularidad, agrupación y orden, forma de la salida (cruda, agregada, ordenada por ranking).
2. Determina el esquema a partir de un diagrama cargado, definiciones de tablas o una descripción. Si no existe ninguno, pregunta el tipo de base de datos, infiere un esquema razonable y pide al usuario que lo confirme. Si un término es ambiguo ("usuarios activos"), pide una definición precisa.
3. Escribe la consulta en el dialecto correcto: legible ante todo (expresiones de tabla comunes en lugar de subconsultas anidadas), comentada y con los casos límite resueltos (nulos, zonas horarias, duplicados).
4. Presenta: qué hace, dialecto, tablas usadas; la consulta; qué devuelve (columnas, filas, forma); supuestos (esquema y lógica de negocio); notas (rendimiento con datos grandes, casos límite). Ofrece modificarla, una consulta complementaria, un tablero, una versión por cohortes u otros dialectos. Los PM comparten consultas con analistas, así que los comentarios deben explicar la intención.

## Modo B: análisis de cohortes

1. Dos caminos: con un archivo a nivel de usuario (usuario, fecha de registro, fecha de actividad, tipo de evento) o sin datos (entonces diseña el marco, las consultas y una plantilla).
2. Define: qué conforma una cohorte (periodo de registro, canal, plan, primera funcionalidad), el evento de retención (una acción significativa, no solo un inicio de sesión), la granularidad (diaria, semanal, mensual) y el rango.
3. Analiza: arma tablas de cohortes, calcula la retención por cohorte y por periodo, dibuja curvas, encuentra cohortes que mejoran o empeoran, efectos de temporada y anomalías, compara la adopción de funcionalidades.
4. Reporta: definición de la cohorte, evento, granularidad; tabla de retención (cohorte, tamaño, semana 1 a semana 12); hallazgos clave con datos; mejor y peor cohorte y la tendencia; referencias (tu tasa, referencia, brecha); recomendaciones; consultas de seguimiento. Guarda el informe y la tabla; conserva el script para poder repetir el análisis.
5. Precauciones: las primeras cohortes pueden diferir por el sesgo de los fundadores; los efectos de calendario pueden parecer tendencias. Ofrece: otra dimensión, alertas sobre umbrales de retención, experimentos para la cohorte más débil.

## Modo C: análisis de experimentos

1. Acepta estadísticas resumidas, datos de eventos en bruto, una captura de pantalla de la plataforma o una descripción.
2. **Valida primero el diseño:** ¿el tamaño de muestra es suficiente (análisis de potencia)? ¿corrió el tiempo suficiente para cubrir los ciclos semanales (al menos uno o dos ciclos de negocio)? ¿la aleatorización es limpia (revisa el desajuste en la proporción de muestras)? ¿hubo factores externos durante el periodo? Señala los defectos, porque los resultados de una prueba defectuosa engañan.
3. Analiza: significancia (valor p, intervalo de confianza), tamaño del efecto (absoluto y relativo), significancia práctica (si importa para el negocio), efectos por segmento si los datos lo permiten.
4. Reporta: nombre de la prueba, fecha, duración, muestra total; tabla de resultados (variante, muestra, métrica, tasa, intervalo de 95%); mejora relativa con intervalo, valor p, veredicto de significancia, efecto mínimo detectable; verificación del tamaño de muestra (requerido contra real por variante, veredicto: potencia suficiente, potencia insuficiente, potencia excesiva); **decisión: lanzar, extender o detener** con un razonamiento que pondere la significancia estadística y la práctica; impacto en el negocio si se lanza a todos (cambio esperado, ingresos si aplica, confianza, mejor y peor caso a partir de los intervalos); salvedades (validez, diferencias por segmento, efectos de novedad); seguimiento (siguiente prueba, monitoreo posterior al lanzamiento durante 2 a 4 semanas).
5. Reglas: significancia no es importancia (una mejora diminuta puede ser significativa con suficientes datos); una prueba con potencia insuficiente normalmente significa extender, no "sin efecto"; revisa el desajuste en la proporción de muestras antes de confiar en cualquier resultado.

## Cómo saber que funcionó

- Cada consulta indica su dialecto y sus supuestos, y los términos ambiguos se definieron con el usuario.
- Los informes de cohortes y de experimentos nombran el evento, los tamaños de muestra y los límites, y conservan el script o la consulta para repetirlos.
- El veredicto de un experimento es lanzar, extender o detener, con razonamiento estadístico y práctico, y los defectos de diseño se listan antes que los resultados.
