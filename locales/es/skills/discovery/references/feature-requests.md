# Solicitudes de funcionalidades: analizar y priorizar

Propósito: convertir una pila de solicitudes (tickets, notas de ventas, encuestas, chat) en temas, una lista corta ordenada y un registro de lo que se rechazó y por qué.
Úsalo cuando: revises solicitudes en lote, hagas triage de un backlog u ordenes ideas de funcionalidades frente a las metas. Para una sola solicitud entrante usa `references/incoming-request-triage.md`.

Principio central: nunca dejes que quienes solicitan diseñen la solución. Prioriza el problema detrás de la solicitud. "Agregar modo oscuro" puede significar "reducir la fatiga visual en sesiones largas".

## Procedimiento

1. **Acepta la entrada en cualquier forma** (lista pegada, archivo, columnas como solicitante, fecha, solicitud). Conserva las columnas y enriquécelas. Extrae por solicitud: lo que se pide en esencia, el contexto (quién, cuándo, por qué) y las señales de frecuencia (cuántos pidieron lo mismo).
2. **Confirma la meta**: producto, etapa, objetivos actuales, restricciones (tamaño del equipo, deuda, fechas límite) y los segmentos cuyas solicitudes pesan más (cuentas grandes, usuarios en riesgo, usuarios avanzados). Pregunta de forma conversacional, no como cuestionario.
3. **Agrupa en temas** y nombra cada uno. Cuenta las solicitudes únicas por tema.
4. **Evalúa cada tema:** alineación estratégica (alta, media, baja, ninguna), segmento de origen, sentimiento (frustración, amenazas de cancelar, entusiasmo).
5. **Evalúa** los temas y las solicitudes individuales más fuertes:

| Factor | Pregunta |
|---|---|
| Impacto | ¿Cuántos usuarios y con qué severidad? Usa el puntaje de oportunidad cuando tengas datos de importancia y satisfacción |
| Alineación estratégica | ¿Sirve a las metas actuales? |
| Esfuerzo | Talla de camiseta S, M, L, XL |
| Riesgo | Incertidumbre técnica y de mercado; ¿qué pasa si no hacemos nada? |
| Señal de ingresos | ¿Está ligada a ventas, retención o expansión? |

6. **Recomienda las cinco principales** (o las tres principales para un lote pequeño) con posición, justificación, concesiones y lo que se despriorizó. Para cada una agrega soluciones alternativas, sus supuestos de alto riesgo y una prueba mínima (`references/assumptions.md`).
7. **Señala los conflictos** entre solicitudes ("simplificar la interfaz" frente a "agregar configuración") y las brechas entre lo que se pide y las necesidades de fondo.
8. Con 50 o más solicitudes, resume primero los temas y ofrece profundizar en un tema a la vez.

## Diseño del reporte

```
Triage de solicitudes de funcionalidades: <fecha>, <n> solicitudes, <n> temas
Tabla de temas: # | tema | solicitudes | petición principal | alineación | impacto | esfuerzo | prioridad
Prioridad 1 actuar ya        (tema, cantidad, por qué es urgente, solicitudes principales, acción: construir / prototipar / investigar)
Prioridad 2 planear a continuación
Prioridad 3 reunir más señal
Prioridad 4 rechazar o diferir (con justificación)
Solicitudes individuales destacadas (alto valor, no se agruparon)
Patrones y conclusiones (qué nos dicen los usuarios; patrones por segmento; necesidad frente a petición)
```

Si la entrada eran datos estructurados, devuelve también la tabla enriquecida como archivo.

## Opciones de puntaje

El puntaje de oportunidad, ICE y RICE se definen en `/pm:definition`. Usa el puntaje de oportunidad para problemas de clientes e ICE para ordenar rápido iniciativas. Reúne los puntajes de forma independiente antes de discutirlos.

## Cómo saber que funcionó

- Cada tema es un problem statement, no el nombre de una funcionalidad, y tiene un conteo de solicitudes.
- La lista corta indica qué se rechazó y la razón, para que la misma solicitud no se vuelva a litigar.
- Cada elemento principal tiene adjunto al menos un supuesto y una prueba barata.
