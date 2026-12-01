# Pre-mortem

Propósito: imaginar que el lanzamiento fracasó y trabajar hacia atrás para encontrar los riesgos reales, separarlos de las preocupaciones exageradas y de las que nadie dice, y convertir los que bloquean el lanzamiento en acciones con dueño mientras todavía hay tiempo de actuar.

Úsalo cuando: un plan o especificación va aproximadamente al 80 por ciento y se acerca un lanzamiento; lo bastante temprano para cambiar de rumbo, lo bastante tarde para tener sustancia. Los registros que alimenta están descritos en la skill risks.

## Paso 1: Reúne el plan

Lee la especificación, el plan de lanzamiento o la descripción: el producto, los usuarios objetivo, los supuestos clave, el cronograma. Entre más detalle, más preciso el resultado. Investiga a la competencia o las condiciones del mercado solo si es relevante.

## Paso 2: Imagina el fracaso

Supón que el producto se lanza en 14 días y fracasa: los usuarios no lo adoptan, se incumplen las metas, la confianza se resiente. Pregunta:

- ¿Qué salió mal?
- ¿Qué se nos pasó o ejecutamos mal?
- ¿En qué estuvimos demasiado confiados?

Genera riesgos en estas categorías:

| Categoría | Ejemplos |
|---|---|
| Técnico | Desempeño, escalabilidad, fallas de integración, calidad de datos |
| Usuario | Barreras de adopción, usabilidad, expectativas no cumplidas |
| Negocio | Impacto en ingresos o costos, respuesta de la competencia, momento oportuno |
| Operativo | Carga de soporte, documentación faltante, necesidades de capacitación |
| Dependencias | Otros equipos, servicios de terceros, regulación, traspasos entre equipos |

Incluye perspectivas multifuncionales (ingeniería, diseño, salida al mercado, soporte). Con el equipo, recoge los riesgos de forma anónima antes de discutirlos para que cuenten las voces calladas o junior (`/pm:cadence`, aportes anónimos y votación): los riesgos escritos que otros pueden votar a favor llevan arriba la preocupación más compartida.

## Paso 3: Clasifica cada riesgo

| Tipo | Significado | Qué hacer |
|---|---|---|
| **Tigre** | Un problema real que ves y que podría descarrilar el proyecto; basado en evidencia, experiencia o lógica clara | Actuar |
| **Tigre de papel** | Una preocupación que otros plantean y en la que no crees: improbable o exagerada | Documenta por qué, para que los interesados se alineen; no inviertas en ella |
| **Elefante** | No estás seguro de que sea un problema, pero el equipo no habla lo suficiente de ello: una preocupación no dicha o un supuesto sin validar | Investigar antes del lanzamiento |

Por defecto, elige "tigre" cuando tengas dudas: es mejor atender un riesgo temprano. Los elefantes salen solo cuando las personas pueden plantearlos sin atribución, y son el resultado de mayor valor porque sacan a la luz lo que el equipo evita discutir.

## Paso 4: Clasifica los tigres por urgencia

| Urgencia | Regla | Ejemplo |
|---|---|---|
| Bloquea el lanzamiento | Debe resolverse antes del lanzamiento | Funcionalidad central rota, bloqueo regulatorio, una dependencia del cliente sin cumplir |
| Corrección rápida | Debe resolverse dentro de los 30 días posteriores al lanzamiento | Problemas de desempeño, funcionalidades secundarias incompletas |
| Vigilar | Monitorear después del lanzamiento; resolver si se vuelve un issue | Funcionalidades deseables, casos límite |

Si aparecen demasiados tigres que bloquean el lanzamiento, recomienda posponer o escalonar el lanzamiento.

## Paso 5: Planes de acción

Para cada tigre que bloquea el lanzamiento: describe el riesgo con claridad, nombra una mitigación concreta (específica y asignable, no "ten cuidado"), el dueño (función o rol) y una fecha de decisión o de cumplimiento. Para los tigres de corrección rápida, da la respuesta planeada y el dueño; para los tigres a vigilar, da la condición de disparo que los escalaría. Para los elefantes, recomienda un enfoque de investigación y una frase para abrir la conversación que la enmarque de forma constructiva.

## Resultado

```
## Pre-mortem: [producto o lanzamiento]

Fecha: [hoy]   Estatus: borrador | revisado

### Resumen
Tigres: [n] (bloquean el lanzamiento [a], corrección rápida [b], vigilar [c]); tigres de papel: [n]; elefantes: [n]

### Tigres que bloquean el lanzamiento
| # | Riesgo | Probabilidad | Impacto | Mitigación | Dueño | Fecha |

### Tigres de corrección rápida
| # | Riesgo | Probabilidad | Impacto | Respuesta planeada | Dueño |

### Tigres a vigilar
[Riesgo y condición de disparo]

### Tigres de papel
[Preocupación y por qué es manejable; qué la volvería real]

### Elefantes
[Preocupación no dicha, cómo investigarla, cómo plantearla]

### Lista de verificación de seguir o no seguir
- [ ] Todos los tigres que bloquean el lanzamiento están mitigados
- [ ] El plan de corrección rápida está documentado y asignado
- [ ] Hay monitoreo para los tigres a vigilar
- [ ] El plan de reversión está definido
- [ ] Soporte está informado
```

Guárdalo como Markdown. Registra los tigres y elefantes en el registro de riesgos (`/pm:risks`) y la compuerta de lanzamiento en `/pm:quality-launch`.

## Notas

- Sé honesto y constructivo; el objetivo es la preparación para el lanzamiento, no culpar.
- Ve más allá de los riesgos obvios: los más peligrosos son los que nadie menciona.
- Retoma el pre-mortem de dos a tres semanas antes del lanzamiento para verificar que las mitigaciones van en camino.
- Si revela muchos tigres que bloquean el lanzamiento, ofrece crear escenarios de prueba para las áreas más riesgosas o actualizar el plan con las mitigaciones.

## Cómo saber que funcionó

- Todo riesgo está clasificado como tigre, tigre de papel o elefante, y todo tigre tiene una urgencia.
- Todo tigre que bloquea el lanzamiento tiene una mitigación específica, un dueño y una fecha.
- Se recogió al menos una ronda de aportes anónimos antes de la discusión.
- El pre-mortem se retomó antes del lanzamiento y sus riesgos aparecen en el registro.
