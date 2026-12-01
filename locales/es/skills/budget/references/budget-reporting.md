# Reporte del presupuesto

Propósito: mostrar el estado del presupuesto en una actualización ejecutiva, en pocas líneas que el lector pueda verificar.

Úsalo cuando: prepares un reporte a mitad del proyecto, una puerta de fase o una actualización para el comité directivo (`/pm:stakeholders`).

## Qué mostrar

| Elemento | Contenido |
|---|---|
| Total aprobado | Presupuesto y moneda |
| Gastado | Monto y % del total |
| Comprometido | Monto aún no gastado |
| Pronóstico al término | Monto y variación frente al total |
| Posición en el tiempo | Proporción del cronograma transcurrida, junto a la proporción del presupuesto gastada |
| Nivel | Verde, Ámbar o Rojo según los umbrales de `references/variance-and-forecast.md` |
| Razón | Una frase, causa primero |
| Decisión necesaria | Solo si es Ámbar o Rojo: las opciones y una fecha |

Línea de ejemplo: «Se gastaron 25,000 de 50,000 (50%) en la semana 4 de 8 (50%); pronóstico de 52,000, 4% por encima; Ámbar, causado por una revisión externa adicional; decisión necesaria antes de la próxima revisión: absorber con la contingencia o recortar una partida.»

## Las cifras siguen la guía de voz

Si una actualización muestra números lo decide la guía de voz declarada (`.pm/voice.md`, sección de interesados). Si dice que no hay cifras, la actualización expresa el estado del presupuesto con palabras (en plan, en riesgo, excedido) y los números van en un adjunto o a solicitud. Si permite cifras, la actualización muestra lo gastado, lo comprometido y el pronóstico.

## Reglas

1. La causa antes que el impacto.
2. Gasto y avance juntos: un porcentaje gastado solo dice poco.
3. Cita la fecha del registro y la fuente (`assets/budget-register.md`).
4. Muestra la contingencia usada y la restante.
5. Si la guía de voz dice que no hay cifras, usa el nivel con palabras y la fecha; deja el detalle en un adjunto.
6. Nunca escondas un Ámbar redondeando.

## Por fase

Agrega una tabla pequeña (fase, planeado, gastado, pronóstico, nivel). Úsala en las puertas de fase para aprobar los fondos de la siguiente fase.

## Al cierre

Reporta lo gastado final frente a lo aprobado, la variación y su razón, la contingencia usada y los costos recurrentes que continúan (`/pm:measure-operate`).

## Cómo saber que funcionó

- El reporte muestra lo gastado, lo comprometido y el pronóstico frente al total, con la fecha del registro.
- El avance del presupuesto está junto al avance del cronograma.
- Todo Ámbar o Rojo lleva una causa y una decisión solicitada.
- El lector puede rastrear cada cifra hasta el registro.
