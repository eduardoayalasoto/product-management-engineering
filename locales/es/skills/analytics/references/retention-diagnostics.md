# Diagnóstico de retención

Descubre por qué la retención es baja o cambió, pasando de la forma de la curva a una causa específica y a una prueba.

Úsalo cuando: la retención cayó, una cohorte se ve débil, el churn va en aumento o necesitas un plan para mejorarla. Construye primero las tablas con `references/cohort-analysis.md`.

## Paso 1: Lee la curva

| Forma | Lectura | Revisa |
|---|---|---|
| Caída temprana pronunciada, luego plana | Usuarios tempranos que no encontraron valor; el resto es estable | Activación y onboarding |
| Descenso gradual y constante | Hábito débil o el valor se desvanece | Profundidad de engagement, disparadores recurrentes |
| Caídas en puntos fijos (fin de la prueba, renovación) | Fricción comercial | Precios, flujo de renovación, fallas de cobro |
| La curva sube después (sonrisa) | Usuarios que regresan, uso estacional | Lógica de resurrección; estacionalidad |
| Las cohortes nuevas peor que las antiguas | Cambió la mezcla o el producto retrocedió | Mezcla de canales; línea de tiempo de versiones |

## Paso 2: Separa las causas

Divide la retención por dimensión y compara las líneas:

- Canal de adquisición y campaña (¿están llegando usuarios de baja intención?).
- Plan, tamaño de la empresa, rol o caso de uso.
- Primera acción realizada, tiempo al primer valor, funcionalidades usadas en la primera semana.
- Plataforma o versión; región e idioma.
- Contacto con soporte y exposición a incidentes.

Si un segmento explica la mayor parte de la brecha, enfócate ahí. Si todos los segmentos se mueven juntos, sospecha de un cambio de producto, un problema de datos o estacionalidad.

## Paso 3: Descarta problemas de medición

Cambios o caídas del rastreo; cambió la definición del evento de retención; último periodo incompleto; ids duplicados o fusionados; cambios de zona horaria; bots o cuentas de prueba.

## Paso 4: Formula hipótesis

| Hipótesis | Evidencia a favor | Evidencia en contra | Prueba |
|---|---|---|---|
| Llegan usuarios equivocados tras un cambio de canal | | | Comparar la mezcla de canales; segmentar la retención |
| El primer valor tarda demasiado | | | Distribución del tiempo al valor; experimento de onboarding |
| Una versión rompió un flujo clave | | | Datos de errores y del embudo alrededor de la fecha de la versión |

## Paso 5: Agrega el "por qué"

Entrevista a usuarios perdidos y retenidos de la misma cohorte; revisa una muestra de grabaciones de sesiones; lee los temas de soporte y las razones de cancelación. La cantidad encuentra dónde, la calidad encuentra por qué.

## Paso 6: Actúa

Elige la prueba más barata que confirmaría la hipótesis principal, ejecútala como un experimento (`references/experiment-design.md`) y da seguimiento a un indicador adelantado (activación, uso de la primera semana) para no esperar a la retención mensual. Ideas de intervención: activación y jugadas de ciclo de vida en `/pm:go-to-market`.

## Entregable

```
Pregunta: [qué cambió o qué está débil]   Definición de retención: [..]
Hallazgo de la curva: [forma y dónde]
Cortes por segmento: [dimensión | segmentos | brecha]
Verificaciones de medición: [hechas / problemas]
Hipótesis ordenadas: [..]
Evidencia cualitativa: [..]
Prueba recomendada e indicador adelantado: [..]
```

## Cómo saber que funcionó

- La forma de la curva se nombra y se liga a una familia de causas probables.
- Los problemas de medición se descartaron antes de culpar al producto.
- Una hipótesis ordenada tiene una prueba y un indicador adelantado.
