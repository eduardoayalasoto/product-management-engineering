# Artefactos y compromisos

Propósito: los tres artefactos (product backlog, backlog del sprint, incremento), el compromiso de cada uno (objetivo del producto, objetivo del sprint, definición de terminado) y cómo mantenerlos transparentes.
Úsalo cuando: armas un backlog, escribes un objetivo, defines terminado o investigas por qué un equipo no sabe decir qué significa «terminado».

## El emparejamiento

| Artefacto | Compromiso | Responde |
|---|---|---|
| Product backlog | Objetivo del producto | ¿Qué necesita el producto, en qué orden y hacia qué estado futuro? |
| Backlog del sprint | Objetivo del sprint | ¿Por qué es valioso este sprint, qué se selecciona, cómo se va a lograr? |
| Incremento | Definición de terminado | ¿Qué estado debe alcanzar el trabajo para contar como entregado? |

Un compromiso existe para darle enfoque a un artefacto y un estándar de transparencia. Sin él, el artefacto es solo una lista.

## Product backlog y objetivo del producto

El product backlog es una lista emergente y ordenada de lo necesario para mejorar el producto; la única fuente del trabajo que emprende el equipo. El objetivo del producto describe un estado futuro del producto, una meta de largo plazo contra la que el equipo planifica; el equipo lo cumple o lo abandona antes de asumir el siguiente. Los elementos que no sirven al objetivo vigente son candidatos a eliminarse.

El orden usa valor, riesgo, dependencia, aprendizaje y costo; ninguna fórmula única decide (métodos de priorización: `/pm:strategy` y `references/product-owner-craft.md`). El dueño puede delegar la redacción, no la responsabilidad.

Estructura que funciona:

| Sección | Contenido | Ritmo de revisión |
|---|---|---|
| Backlog del sprint | Comprometido para el sprint en curso | Diario |
| Listo | Refinado, estimado y ordenado (cerca de dos sprints) | En cada planificación |
| En refinamiento | Necesita detalle o división | Semanal |
| Congelador | Posible más adelante | Mensual |
| Archivo | Terminado o descartado, con la razón | Trimestral |

Tipos de elemento: funcionalidad, mejora, error, habilitador (trabajo técnico que desbloquea valor para el usuario), spike (aprendizaje con tiempo acotado, cuya salida es una decisión, no una funcionalidad). Niveles de prioridad como atajo: crítica (bloquea a los usuarios, seguridad, pérdida de datos), alta (necesidad central, este sprint), media (los próximos dos o tres sprints), baja (backlog).

Señales de salud del backlog: los primeros elementos cumplen la definición de listo; menos del cinco por ciento de los elementos pesa más de trece puntos; cada elemento tiene un responsable del «porqué»; nada con más de seis meses sin actividad; el orden coincide con lo que se les dijo a los interesados.

## Backlog del sprint y objetivo del sprint

El backlog del sprint es el objetivo del sprint (el porqué), los elementos seleccionados (el qué) y el plan (el cómo). Pertenece a los desarrolladores, es visible en tiempo real y se actualiza durante el sprint conforme se aprende más. Debe tener el detalle suficiente para inspeccionar el avance en el daily scrum.

El objetivo del sprint es la meta única del sprint: una frase, un resultado que se pueda demostrar, creado en la planificación y estable durante el sprint. Da coherencia y permite al equipo renegociar el alcance sin perder el propósito. Bien: «Un usuario puede iniciar sesión con una cuenta externa en todas las plataformas.» Mal: «Terminar los elementos 4, 7 y 9.»

Burndown y burn-up (avance hacia el objetivo; el tablero y el daily siguen siendo las señales reales):

| Patrón | Lectura | Acción |
|---|---|---|
| Inicio plano, caída brusca al final | El trabajo termina en un solo lote al final | Limita el trabajo en curso, termina los elementos uno por uno |
| La línea sube | Se agregó alcance a mitad del sprint | Aplica la regla de alcance, manda los elementos nuevos al backlog |
| Por delante de la línea ideal | Los elementos eran más pequeños de lo planeado | Toma un elemento extra (stretch) que sirva al objetivo |
| Se mantiene por encima de la línea | Sobrecompromiso o bloqueo | Replanifica con el product owner, escala los impedimentos |

## Incremento y definición de terminado

Un incremento es un paso concreto hacia el objetivo del producto: utilizable, verificado y sumado a todos los incrementos anteriores. Se pueden crear varios en un sprint; la suma se muestra en la revisión. El trabajo que no está terminado no forma parte del incremento y no se puede mostrar, y los elementos inconclusos regresan al backlog.

La definición de terminado (definition of done) es una descripción formal del estado del incremento cuando cumple el estándar de calidad. La organización puede aportar un mínimo; si no, el equipo la escribe. Lista de ejemplo para adaptar:

- Código (o contenido) completo y revisado por pares
- Pruebas automatizadas escritas y en verde, incluida integración donde aplique
- Criterios de aceptación verificados
- Documentación actualizada donde la necesiten usuarios o quienes dan mantenimiento
- Desplegado en un ambiente de pruebas o similar a producción
- Aceptado por el product owner
- Sin defectos críticos abiertos
- Revisiones de seguridad, accesibilidad y desempeño aprobadas donde apliquen

Reglas: se aplica a cada elemento y a todo el incremento; solo se endurece con el tiempo (nunca se relaja para que un sprint se vea bien); los elementos que no la cumplen no se muestran en la revisión y no cuentan en la velocidad. Pueden coexistir una definición a nivel de historia y otra a nivel de lanzamiento cuando lanzar es distinto de terminar.

Definición de terminado frente a criterios de aceptación: los criterios son específicos de un elemento («muestra un error cuando el archivo está vacío»); la definición de terminado es general para todos los elementos. Ambos deben cumplirse.

## Cómo hacer transparentes los artefactos

- Un solo lugar visible para cada artefacto; sin copias privadas.
- Palabras compartidas: el mismo significado de «terminado», «listo», «bloqueado», «arrastre».
- Inspección frecuente: el backlog en el refinamiento y la revisión, el backlog del sprint a diario, el incremento en la revisión.
- Informa el avance con lo terminado, no con lo iniciado.

## Fallas comunes

| Falla | Efecto | Solución |
|---|---|---|
| Objetivo del producto ausente u obsoleto | El backlog crece sin dirección | Escribe una frase; quita los elementos que no le sirven |
| El objetivo del sprint es una lista | El alcance no se puede negociar | Reescríbelo como un resultado demostrable en la revisión |
| Definición de terminado poco clara u omitida | Los elementos «terminados» rebotan o fallan en producción | Acuérdala como equipo, publícala, aplícala en cada aceptación |
| El backlog es un basurero | El orden no significa nada | Poda, archiva, mantén corta la zona de listos |
| Crédito parcial | Velocidad inflada | Divide antes de que termine el sprint y cuenta solo la parte terminada |

## Cómo saber que funcionó

- El objetivo del producto y el del sprint caben cada uno en una frase y cada elemento principal se rastrea hasta ellos.
- La definición de terminado está escrita, publicada, y ningún elemento se mostró en la última revisión sin cumplirla.
- La zona de listos contiene cerca de dos sprints de elementos, cada uno con criterios comprobables y una estimación.
- Los elementos arrastrados se reestiman por lo que falta y se cuentan solo cuando están terminados.
