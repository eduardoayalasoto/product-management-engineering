# RAID, respuestas a riesgos, métricas de monitoreo y gobierno de riesgos

Propósito: respuestas elegidas con una regla de decisión, métricas de monitoreo de riesgos, quién decide con qué exposición, sesgos que distorsionan el trabajo de riesgos y una ruta de madurez.
Úsalo cuando: elijas entre evitar, mitigar, transferir y aceptar con números, configures revisiones y comités de riesgos o eleves la madurez de la práctica de riesgos.

Redacción, calificación y el registro en sí: `/pm:risks`. Números y fórmulas: `references/risk-quantification.md`. Las dependencias y los supuestos tienen sus propias skills (`/pm:dependencies`, `/pm:capacity-changes`).

## RAID en una sola vista

| Letra | Elemento | Pregunta | Dónde vive |
|---|---|---|---|
| R | Riesgo | ¿Podría ocurrir? | Registro de `/pm:risks` |
| A | Supuesto | ¿Lo damos por cierto sin prueba? | `/pm:capacity-changes` |
| I | Problema | ¿Ya ocurrió? | Bitácora de problemas (`references/monitoring-control-and-closure.md`) |
| D | Dependencia | ¿Necesitamos algo de alguien más? | `/pm:dependencies` |

Un riesgo que se materializa se convierte en un problema; un supuesto que falla se convierte en un riesgo o un problema; una dependencia tardía es un problema con fecha. Revisa los cuatro juntos cada semana.

## Respuesta según la regla de decisión

1. **Evitar:** para impacto alto con probabilidad alta, cuando evitar cuesta menos que la pérdida esperada y existe una alternativa (tecnología probada en lugar de la más nueva, quitar la función riesgosa, cambiar el enfoque).
2. **Mitigar:** si el EMV del riesgo > costo de la mitigación x 1.5, hazlo; si no, si el impacto supera el umbral de tolerancia, considera una mitigación parcial; si no, acepta. Juzga una mitigación por su eficiencia de costo, su factibilidad (personas y tiempo) y el riesgo residual.
3. **Transferir:** seguro para pérdidas predecibles; los contratos de precio fijo trasladan el riesgo de costo al proveedor; cláusulas de penalización para el cronograma; reparto de ingresos para el riesgo de mercado; acuerdos de servicio o subcontratación para las operaciones. Transferir nunca elimina la responsabilidad por el resultado.

| Tipo de riesgo | Mecanismo de transferencia | Eficiencia de costo | Riesgo que conservas |
|---|---|---|---|
| Técnico | Contrato de precio fijo | Alta | Bajo |
| Cronograma | Cláusulas de penalización | Media | Medio |
| Mercado | Reparto de ingresos | Baja | Alto |
| Operativo | Seguro o acuerdo de servicio | Alta | Bajo |

4. **Aceptar:** impacto bajo y probabilidad baja, o la mitigación cuesta más que el EMV, o está dentro de la tolerancia. La aceptación activa mantiene una reserva y un plan de respuesta; la aceptación pasiva solo monitorea. Una decisión registrada nombra a quién aceptó.

## Métricas de monitoreo

- Velocidad del riesgo = (riesgos nuevos - riesgos resueltos) / periodo.
- Tasa de consumo del riesgo = reducción de EMV / periodo.
- Razón de cobertura = presupuesto de mitigación / EMV total.
- Tasa de éxito de la mitigación = mitigaciones exitosas / intentos; días promedio de resolución; costo de la gestión de riesgos = gasto / presupuesto del proyecto.
- Indicadores adelantados: tendencia de utilización, satisfacción de los interesados, crecimiento de la deuda técnica, variación de la velocidad, consumo del presupuesto frente al plan. Rezagados: retrasos reales, sobrecostos, tasas de defectos, quejas, rotación.
- Metas de revisión que vale la pena sostener: todo riesgo abierto con un plan activo (más de 90 por ciento), resolución en menos de 7 días para los altos y menos de 30 para los medios, gasto de mitigación por debajo de cerca de 20 por ciento del EMV total.

Tableros por audiencia: ejecutivo (mapa de calor, los 10 principales por EMV, apetito frente a exposición), programa (tendencia, estado de las mitigaciones, correlación entre proyectos), proyecto (el registro, acciones, cambios de puntaje, costo de la mitigación).

## Quién decide, según la exposición

| Nivel de EMV | Autoridad | Tiempo de respuesta | Documentación |
|---|---|---|---|
| Menos de 50 | Gerente del proyecto | 24 horas | Actualización del registro |
| 50 a 250 | Gerente del programa | 48 horas | Informe de evaluación |
| 250 a 1000 | Dueño de negocio | 72 horas | Resumen y opciones |
| Más de 1000 | Grupo ejecutivo | 1 semana | Análisis completo y recomendación |

(Moneda en miles; ajusta la escala a tu organización.) Comités: equipo de riesgos del proyecto cada semana; junta de riesgos del portafolio cada dos semanas para los riesgos entre proyectos; grupo ejecutivo de riesgos cada mes para los riesgos estratégicos. Disparadores de escalamiento: el EMV supera un umbral, la probabilidad o el impacto cambian bruscamente, una mitigación falla, aparece una categoría nueva. Asignación de roles: `references/raci-and-contact-matrix.md`.

## Sesgos que distorsionan el trabajo de riesgos

Optimismo (subestimar la probabilidad), anclaje (gana el primer número), disponibilidad (los hechos recientes pesan demasiado), confirmación (buscar apoyo). Contrarréstalos con evaluaciones independientes de varias personas, un abogado del diablo nombrado, historial antes que opinión y un premortem (`/pm:risks`).

## Categorías emergentes por explorar

Digital: privacidad y seguridad, integración con sistemas heredados, adopción, dependencia de un proveedor. Regulatorio: reglas cambiantes, datos transfronterizos, cumplimiento sectorial, evidencia de auditoría. Sostenibilidad y gobierno: expectativas ambientales, sociales y éticas, mantenibilidad a largo plazo. Para las reglas de privacidad consulta `/pm:legal-privacy`.

## Ruta de madurez

1. Ad hoc: listas cualitativas, solo a nivel de proyecto. 2. Gestionado: proceso estándar, algunos números, consolidación en el portafolio. 3. Definido: simulación, decisiones ajustadas por riesgo, interfuncional. 4. Cuantitativo: monitoreo en vivo, indicadores predictivos, reportes automatizados. 5. Optimizado: mejora continua, comparativos externos.

Arranque de noventa días: días 1 a 30, evalúa la madurez, fija el apetito y la tolerancia, define el gobierno, capacita al equipo central; días 31 a 60, introduce el EMV y la simulación del cronograma, plantillas de tablero, estándares del registro, inicia el historial; días 61 a 90, conecta con las revisiones del portafolio, fija el ritmo de reporte, realiza la primera revisión de riesgos del portafolio, planea las mejoras.

## Cómo saber que funcionó

- Cada respuesta del registro indica su regla de decisión (EMV frente al costo de mitigación, tolerancia o reserva) y, en las aceptaciones, quién aceptó.
- El ritmo de revisión de riesgos, el comité y los umbrales están por escrito, y el último escalamiento coincidió con la tabla de autoridad.
- El registro muestra métricas de tendencia (velocidad, consumo, cobertura) y ninguna fila crítica abierta carece de dueño o de mitigación.
