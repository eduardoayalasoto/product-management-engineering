# Planeación estratégica: ciclo trimestral, roadmap de varios horizontes y análisis de pivote

Propósito: correr el ciclo de planeación recurrente que convierte la estrategia en metas e iniciativas alineadas, y decidir con estructura si un pivote está justificado.
Úsalo cuando: se cierra un trimestre, una visión necesita un plan de varios horizontes que la respalde, o las señales de crecimiento, de ajuste o de competencia sugieren un cambio de dirección.

## 1. Planeación trimestral (alrededor de una semana, al final del trimestre anterior)

1. **Revisa la estrategia de la empresa:** metas de la empresa u objetivos anuales, expectativas del consejo y de los inversionistas, metas de ingresos y de crecimiento, resultados y lecciones del trimestre pasado.
2. **Lee el mercado:** movimientos de la competencia en el último trimestre, tendencias y oportunidades, temas de la retroalimentación de clientes (`/pm:market-research`; comparación puntuada en `/pm:market-research`).
3. **Elige el énfasis** (`references/strategy-types.md`) y baja las metas en cascada (`references/okr-cascade.md`).
4. **Fija dos o tres objetivos de producto**, cada uno cualitativo, ligado a un objetivo de la empresa y retador para el trimestre; de tres a cuatro resultados clave cada uno, con línea base y meta, mezclando adelantados y rezagados; apunta a un logro de alrededor del 70%.
5. **Asigna las iniciativas a los resultados clave** y ordénalas (`/pm:definition`, RICE con capacidad). Las iniciativas que no sirven a ningún resultado clave son candidatas a descartarse.
6. **Planea la capacidad:** capacidad de ingeniería, diseño y datos por periodo; un colchón de alrededor del 20% para errores, soporte e imprevistos; dependencias externas (`/pm:dependencies`).
7. **Evalúa el riesgo:** técnico (escala, desempeño), de mercado (competencia, demanda), de ejecución (dependencias, velocidad), cada uno con una mitigación (`/pm:risks`).
8. **Revisa con las partes interesadas:** metas e iniciativas de apoyo, la razón del orden, asignación de recursos, riesgos, cómo se dará seguimiento al avance (`/pm:stakeholders`).
9. **Da seguimiento:** revisiones semanales o quincenales, escalación temprana de bloqueos, repronóstico a mitad del trimestre.

Resultado esperado: dos o tres objetivos con ocho a doce resultados clave, iniciativas asignadas a ellos, un plan de capacidad y una lista de riesgos, con la alineación de ingeniería, marketing y dirección anotada.

## 2. Visión y roadmap de varios horizontes (de dos a cuatro semanas, se actualiza cada año)

1. **Insumos:** misión de la empresa, tendencias del mercado, investigación de clientes y necesidades no atendidas, habilitadores tecnológicos, panorama competitivo.
2. **Preguntas que la visión debe responder:** qué mundo creamos para los usuarios; qué será fundamentalmente distinto en tres a cinco años; cómo lo habilita el producto de forma única; qué creemos que otros no creen.
3. **Postura:** líder de categoría, retador o seguidor rápido; fosos defensivos (tecnología, efectos de red, datos, marca); tres o cuatro pilares estratégicos que organizan el roadmap.
4. **Horizontes:**

| Horizonte | Ventana | Contenido |
|---|---|---|
| 1 | Ahora a unos 6 meses | Prioridades actuales y trabajo comprometido |
| 2 | Unos 6 a 18 meses | Oportunidades emergentes y apuestas por hacer |
| 3 | Unos 18 a 36 meses | Ideas transformadoras e inversiones de visión |

5. **Valida** con ingeniería (factibilidad de las apuestas de largo plazo), equipos comerciales (resonancia en el mercado), dirección (alineación y recursos) y clientes (el problema futuro).
6. **Documenta:** un resumen de una página, una versión detallada con evidencia, el roadmap por horizonte y principios estratégicos para las decisiones. Formatos: comunicación del roadmap en `/pm:definition`. Redacción de la visión: `references/vision-and-strategy.md`.

## 3. Análisis de pivote (de dos a tres semanas)

**Señales que justifican la pregunta:** crecimiento o interacción estancados, dificultad persistente para lograr el ajuste, un competidor disruptivo, un cambio de segmento o del patrón de abandono, un cambio de tecnología. Una señal pide monitoreo; varias juntas piden el análisis de abajo.

1. **Establece la línea base del presente:** trayectoria de ingresos y economía unitaria, tendencia del costo de adquisición, retención e interacción, cambio en la posición competitiva, portafolio de iniciativas actual puntuado en una misma escala.
2. **Enumera las opciones** (incluye siempre mantener el rumbo):

| Pivote | Qué cambia | Qué se queda |
|---|---|---|
| De cliente | El segmento atendido | El producto |
| De problema | El problema que se aborda | El cliente |
| De solución | El enfoque | El problema |
| De canal | La distribución | El producto |
| De tecnología | La tecnología subyacente | El valor entregado |
| De modelo de ingresos | Cómo se monetiza | El producto |

3. **Puntúa cada opción** con criterios y pesos acordados primero: tamaño y crecimiento del mercado, intensidad competitiva en la nueva dirección, inversión y tiempo necesarios, aprovechamiento de los activos existentes (equipo, tecnología, marca, clientes), riesgo y reversibilidad. Usa el ayudante de matriz ponderada de `/pm:market-research` (`scripts/weighted_matrix.py`), puntuando de forma independiente antes de comparar.
4. **Si un pivote está justificado, hazlo por etapas:**

| Fase | Duración | Propósito |
|---|---|---|
| 1 Validar la nueva dirección | 2-4 semanas | Gasto mínimo, probar los supuestos más riesgosos |
| 2 Construir una primera versión | 4-8 semanas | Lo más pequeño que pueda mostrar demanda |
| 3 Medir las primeras señales | Unas 4 semanas | Comparar con los umbrales acordados de antemano |
| 4 Comprometerse o revertir | Punto de decisión | Con base en los umbrales, no en el esfuerzo ya gastado |

   Agrega un plan de comunicación para el equipo, los clientes y quienes financian, y fija objetivos para la nueva dirección (`references/okr-cascade.md`).
5. **Registra** la decisión, las opciones descartadas y las condiciones de reversión (`/pm:records`); corre una revisión adversarial de la recomendación (`/pm:discovery`, red team).

## 4. Revisión mensual de la estrategia

Movimientos de la competencia (`/pm:market-research`), avance en los resultados clave, iniciativas fuera de rumbo, supuestos invalidados, decisiones necesarias. Cambia el plan cuando cambia la evidencia, no solo por calendario.

## Cómo saber que funcionó

- Cada iniciativa se asigna a un resultado clave, y cada resultado clave a un objetivo que sirve a una meta de la empresa.
- El plan de capacidad muestra el colchón, y los riesgos tienen mitigaciones con responsables.
- Una decisión de pivote enumera cada opción puntuada (incluido mantener el rumbo), los umbrales para continuar y las condiciones para revertir.
