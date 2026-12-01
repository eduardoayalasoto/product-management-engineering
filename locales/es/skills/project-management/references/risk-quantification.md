# Cuantificación de riesgos: pesos, valor esperado, simulación del cronograma, correlación, apetito

Propósito: los métodos cuantitativos que van más allá del puntaje simple de probabilidad por impacto de `/pm:risks`: pesos por categoría, valor monetario esperado, percentiles del cronograma, correlación, valor en riesgo, opciones reales y apetito de riesgo.
Úsalo cuando: un riesgo necesite una cifra de dinero o de fecha, deba dimensionarse una reserva de contingencia o deba compararse la exposición del portafolio con el apetito de la organización.

El registro de `/pm:risks` sigue siendo el registro de trabajo (P x I, niveles 15/8/4). Usa este archivo para agregar números a las filas que importan y para dimensionar reservas. Un script hace la aritmética: `references/scripts.md` (`risk_analysis.py`).

## 1. Puntaje ponderado por categoría

Puntaje = probabilidad (1 a 5) x impacto (1 a 5) x peso de la categoría.

| Categoría | Peso | Definición |
|---|---|---|
| Técnica | 1.2 | Tecnología, arquitectura, integración, desempeño |
| De recursos | 1.1 | Disponibilidad, habilidades, retención |
| De cronograma | 1.0 | Dependencias, ruta crítica, factores externos |
| De negocio | 1.3 | Mercado, cliente, competencia, estrategia |
| Financiera | 1.4 | Sobrecosto, financiamiento, variabilidad de costos, tipo de cambio |
| Regulatoria | 1.5 | Cumplimiento, legal, gobierno |
| Externa | 1.0 | Proveedor, socio, entorno |

Escala de probabilidad: 1 menos de 10 por ciento, 2 de 11 a 30, 3 de 31 a 60, 4 de 61 a 85, 5 más de 85. Escala de impacto: 1 mínimo, 2 retraso o costo menor, 3 significativo en cronograma o presupuesto, 4 disrupción mayor, 5 fracaso o compromiso crítico.

Niveles del puntaje ponderado: hasta 8 bajo (aceptar), 9 a 15 medio (monitorear), 16 a 20 alto (mitigar), por encima de 20 crítico (urgente). Bandas de respuesta según el puntaje: por encima de 18 evitar, 12 a 18 mitigar, 8 a 12 transferir, por debajo de 8 aceptar con un plan de contingencia. Regla rápida según la forma: probable pero de impacto bajo, mitigar; improbable pero severo, mantener una contingencia; severo y probable, evitar.

Subpuntajes por categoría, cuando quieras más que una suposición:
- Técnico = (madurez de la tecnología x 0.3 + complejidad de la integración x 0.4 + variación del desempeño x 0.3) x 1.2, cada factor de 1 a 5.
- De recursos = (disponibilidad de habilidades x 0.4 + estabilidad del equipo x 0.3 + razón de utilización x 0.3) x 1.1.
- Efectos típicos por calibrar contra tu historial: un límite de escalabilidad suma de 15 a 30 por ciento al cronograma; la falla de una integración con terceros, de 20 a 40 por ciento; la salida de una persona clave toma de 3 a 6 meses en reemplazarse más de 2 a 4 semanas de traspaso; una brecha de habilidades reduce la productividad de 15 a 30 por ciento; la sobreutilización degrada la calidad de 20 a 40 por ciento.

## 2. Valor monetario esperado (EMV)

EMV = suma de probabilidad x costo sobre los escenarios de un riesgo. EMV del portafolio = suma sobre los riesgos abiertos.

Ejemplo resuelto: falla la interfaz con un tercero. Disrupción menor 60 por ciento, costo 50; rediseño mayor 30 por ciento, costo 200; cambio de plataforma 10 por ciento, costo 500 (unidades monetarias). EMV = 30 + 60 + 50 = 140, así que mantén una contingencia de 140 para este riesgo.

Úsalo para decidir:
- Mitiga cuando EMV > costo de la mitigación x 1.5; considera una mitigación parcial cuando el impacto supere la tolerancia aunque el EMV sea menor; en otro caso, acepta.
- Eficiencia de costo de una mitigación = costo de la mitigación / reducción del EMV.
- Presupuesto ajustado por riesgo = presupuesto base x (1 + prima de riesgo), donde prima = puntaje de riesgo del portafolio x factor de tolerancia al riesgo.

## 3. Riesgo de cronograma: tres puntos y simulación

Esperado = (O + 4M + P) / 6; desviación = (P - O) / 6. Simula la cadena de tareas miles de veces con duraciones tomadas entre O y P alrededor de M, y lee P50, P80, P95. Margen = P80 - P50 (por ejemplo, 6 y 7.5 meses dan 1.5 meses, 25 por ciento). Comprométete en P80. Detalles: `references/schedule-and-critical-path.md`.

## 4. Correlación del portafolio

Los riesgos que se mueven juntos se acumulan más rápido que los independientes. Con EMV individuales r_i y correlación c_ij entre -1 y +1:

Exposición del portafolio = raíz cuadrada de ( suma de r_i al cuadrado + 2 x suma de c_ij x r_i x r_j ).

Correlación positiva: un evento golpea a varios proyectos (un proveedor compartido, un recorte de fondos). Negativa: mutuamente excluyentes o compensatorios. Cero: independientes. Busca la concentración: la misma causa en muchos proyectos merece una sola mitigación compartida.

## 5. Valor en riesgo y opciones reales

- Valor en riesgo: la pérdida que no se excede durante un periodo con una confianza declarada (por ejemplo, una cifra mensual al 95 por ciento). Métodos: a partir del historial, a partir de un supuesto normal o por simulación.
- Opciones reales, para valorar la flexibilidad: expandir (escalar lo que funciona), abandonar (detener pronto), diferir (esperar mejores condiciones), cambiar (cambiar el enfoque). El valor de la opción se adapta de la valuación de opciones: valor = S x N(d1) - K x exp(-r x T) x N(d2), donde S es el valor actual del proyecto, K la inversión necesaria, r la tasa libre de riesgo, T el tiempo hasta el punto de decisión. Úsalo solo para argumentar a favor de un financiamiento por etapas, no como un número preciso.

## 6. Apetito y tolerancia al riesgo

| Apetito | Puntaje meta | Conviene a | Reserva de contingencia | Confianza necesaria para decisiones grandes |
|---|---|---|---|---|
| Conservador | 0 a 8 | Operaciones centrales, cumplimiento, de cara al cliente | 20 a 30 por ciento del presupuesto | 90 por ciento o más |
| Moderado | 8 a 15 | Mejoras de procesos o tecnología, expansión | 15 a 20 por ciento | 70 a 80 por ciento |
| Agresivo | 15 o más | Innovación, mercados nuevos | 10 a 15 por ciento | 60 a 70 por ciento |

Tolerancia según la pérdida potencial (ajusta a tu moneda y tamaño): nivel 1 menos de 100 k, decide el equipo del proyecto; nivel 2 de 100 k a 500 k, aprueba la unidad de negocio; nivel 3 de 500 k a 2 M, el grupo ejecutivo; nivel 4 más de 2 M, el órgano de gobierno superior. Tolerancia de cronograma: menos de 5 por ciento monitorear, de 5 a 15 por ciento mitigación activa, más de 15 por ciento escalar y replanear.

Valor ajustado por riesgo = NPV estándar x (1 - puntaje de riesgo x tasa de penalización), penalización por punto de puntaje: conservador 0.8 por ciento, moderado 0.5, agresivo 0.2.

## Cómo saber que funcionó

- Cada riesgo cuantificado muestra sus escenarios, probabilidades y EMV, y la reserva del presupuesto es igual a la suma que elegiste mantener.
- La fecha comprometida sale de una cifra P80 e indica el margen, y las tareas de mayor varianza tienen una mitigación nombrada.
- La exposición del portafolio se compara con el apetito declarado y los riesgos correlacionados comparten un solo dueño de la mitigación.
