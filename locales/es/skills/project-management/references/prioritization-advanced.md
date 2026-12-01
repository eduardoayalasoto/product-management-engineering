# Priorización a nivel de portafolio: Kano, calificación multicriterio, horizontes, frontera eficiente

Propósito: modelos para el balance del portafolio y para los compromisos entre criterios incomparables, además de formas híbridas y dinámicas de combinarlos.
Úsalo cuando: un solo puntaje no sea suficiente, el portafolio se vea desbalanceado (todo operaciones o todo apuestas arriesgadas) o el modelo deba adaptarse a condiciones cambiantes.

Los modelos de puntaje único (WSJF, RICE, ICE, MoSCoW) están en `references/prioritization-models.md`.

## Análisis de Kano (guiado por el cliente)

| Categoría | Significado | Respuesta | Acción |
|---|---|---|---|
| Básica (indispensable) | Esperada; su ausencia molesta, su presencia no deleita | «Claro que hace eso» | Hacerla; previene pérdidas |
| De desempeño | Más es mejor, satisfacción lineal | «Más rápido es mejor» | Competir aquí |
| De entusiasmo | Deleite inesperado | «No esperaba eso» | Invertir de forma selectiva |
| Indiferente | A nadie le importa | «Da igual» | Descartar o diferir |
| Inversa | Molesta a algunos usuarios | «Por favor quítenlo» | Quitarla |

Clasifica preguntando a cada participante dos cosas por función (cómo se sentiría si existiera, si no existiera). Ordena: primero las básicas, luego las de desempeño por costo, luego las de entusiasmo por potencial y al final las indiferentes.

## Calificación multicriterio (matriz ponderada)

1. Define criterios y pesos que sumen 100 por ciento. Ejemplo: estratégico 40 por ciento (alineación 15, oportunidad de mercado 10, ventaja competitiva 15); financiero 35 por ciento (retorno 20, recuperación 10, eficiencia de costo 5); riesgo y factibilidad 25 por ciento (riesgo técnico 10, disponibilidad de recursos 10, factibilidad del cronograma 5).
2. Califica cada proyecto de 1 a 5 por criterio (en los criterios de riesgo define el sentido para que 5 sea bueno).
3. Puntaje del proyecto = suma de puntaje x peso. Ejemplo: alineación 4x0.15 = 0.60, mercado 5x0.10 = 0.50, ventaja 3x0.15 = 0.45, retorno 4x0.20 = 0.80, recuperación 3x0.10 = 0.30, costo 5x0.05 = 0.25, riesgo técnico 2x0.10 = 0.20, recursos 4x0.10 = 0.40, cronograma 4x0.05 = 0.20; total 3.70.
4. Haz una verificación de sensibilidad: cambia cada peso en más o menos 5 puntos; si el orden se invierte, dilo.

## Tres horizontes (balance del portafolio)

| Horizonte | Enfoque | Tiempo | Riesgo | Proporción típica |
|---|---|---|---|---|
| 1 Núcleo | Mejorar lo que existe | 0 a 2 años | Bajo | Cerca de 70 por ciento |
| 2 Emergente | Extenderse a áreas adyacentes | 2 a 5 años | Medio | Cerca de 20 por ciento |
| 3 Transformacional | Nuevas capacidades o modelos | 5 años o más | Alto | Cerca de 10 por ciento |

Asignación según la postura: conservadora 80/15/5, orientada al crecimiento 60/25/15, líder en innovación 50/30/20. El horizonte 1 financia los experimentos de los horizontes 2 y 3; los éxitos del 2 escalan hasta convertirse en el nuevo núcleo; los fracasos del 3 deben dejar aprendizaje.

## Frontera eficiente (riesgo frente a retorno)

1. Retorno por proyecto: valor presente neto esperado o tasa interna de retorno, puntaje estratégico, tamaño de mercado. Riesgo: probabilidad de fracaso, varianza del resultado, incertidumbre técnica y de mercado.
2. Grafica retorno contra riesgo. La frontera es el conjunto que ofrece el mayor retorno para cada nivel de riesgo; los proyectos por debajo están dominados (ejemplo: una actualización de sistema heredado con riesgo 7 y retorno de 12 por ciento pierde frente a una expansión de mercado con riesgo 5 y retorno de 25 por ciento).
3. Elige a lo largo de la frontera según el apetito: el conservador toma el extremo de bajo riesgo, el agresivo el otro (`references/risk-quantification.md`).

## Enfoques híbridos y dinámicos

- **Dos etapas:** filtra primero por criterios estratégicos (MoSCoW o alineación, elimina de 40 a 60 por ciento de los candidatos) y luego califica el resto en detalle.
- **Combinación ponderada:** combinado = 0.4 x WSJF + 0.3 x estratégico + 0.3 x riesgo, tras normalizar las escalas; reduce el sesgo de un solo modelo pero puede ocultar compromisos, así que mantén visibles los componentes.
- **Cadencia dinámica:** calificación ligera (ICE) cada mes, calificación profunda (multicriterio) cada trimestre, balance de horizontes cada año. Repriorizar ante disparadores: cambio de mercado, éxito o fracaso de una tecnología, cambio de capacidad, cambio de estrategia, movimiento de un competidor.

## Calibración y gestión del cambio

- Valida contra el historial: compara las predicciones con los resultados; busca sesgos sistemáticos.
- Validación cruzada: ejecuta dos modelos sobre el mismo conjunto e investiga las grandes diferencias de posición.
- Valida con los interesados: explica las clasificaciones sorprendentes y ajusta los pesos con aportes estratégicos.
- Genera adhesión: involucra a los interesados en la elección del modelo, capacita, haz un piloto con un grupo, muestra logros tempranos, ofrece una vía de apelación con criterios claros y deja claro que el modelo apoya el criterio en lugar de reemplazarlo.
- Escenarios hipotéticos: recorte de presupuesto, límite de capacidad, giro estratégico, disrupción del mercado; muestra el efecto en el orden y en el balance.

## Cómo saber que funcionó

- Los pesos suman 100 por ciento, las escalas de los criterios están escritas y una verificación de sensibilidad dice si el orden es estable.
- La distribución actual del portafolio entre horizontes está declarada y comparada con la postura elegida.
- La repriorización ocurrió con una cadencia programada o un disparador nombrado, con el motivo registrado en `/pm:records`.
