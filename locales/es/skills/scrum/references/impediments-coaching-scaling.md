# Impedimentos, coaching y escalamiento

Propósito: cómo maneja un scrum master los impedimentos, qué postura de coaching tomar, los antipatrones típicos del scrum master y qué cambia cuando varios equipos comparten un producto.
Úsalo cuando: un bloqueo se alarga, un equipo necesita otro tipo de ayuda, un scrum master se desliza hacia la gestión de proyectos, o el trabajo necesita más de un equipo.

## Impedimentos

Un impedimento es cualquier cosa que frena o detiene al equipo para alcanzar el objetivo del sprint. El scrum master ayuda a removerlo; el equipo se hace cargo de los que están a su alcance.

Manejo:
1. **Regístralo el mismo día** con descripción, quién lo planteó, impacto (puntos o elemento en riesgo), responsable y fecha de apertura. Registro: `/pm:work-system-setup`, escalera y temporizadores: `/pm:cadence`.
2. **Nombra un responsable** dentro del día; marca el elemento bloqueado en el tablero.
3. **Intenta una solución** primero dentro del equipo; luego pide ayuda a otros equipos o proveedores.
4. **Escala con un temporizador:** si sigue sin resolverse tras un día laboral, sube un peldaño; los severos saltan peldaños. Nota de escalamiento: qué está bloqueado, desde cuándo, qué falta, quién puede aportarlo, qué se intentó, el impacto y la fecha límite, la petición exacta.
5. **Cierra el ciclo:** el responsable confirma que llegó lo que faltaba, se quita la marca, el registro anota la resolución y qué evita que se repita.
6. **Aprende:** las causas repetidas se vuelven una acción de la retrospectiva; las más grandes se vuelven un riesgo (`/pm:risks`).

Categorías que vale la pena etiquetar: externo (otro equipo, proveedor), técnico (ambiente, herramientas), de proceso (aprobaciones, criterios poco claros), de personas (disponibilidad, brecha de habilidades), organizacional (prioridades, dotación de personal). Mide el tiempo de resolución (meta: menos de tres días) y la cantidad de impedimentos abiertos más allá de su temporizador.

Señales de problema: bloqueos mencionados dos veces sin una fila; elementos marcados por más de un día sin escalar; «en espera» usado como estatus; un impedimento cuyo responsable es «el equipo».

## Posturas de coaching

Elige según lo que el equipo necesita ahora, no por costumbre.

| Postura | Úsala cuando | Suena así |
|---|---|---|
| Enseñar | Al equipo le falta conocimiento de Scrum o de una técnica | «Esto es por qué dimensionamos los elementos, y cómo» |
| Mentoría | Alguien necesita ver cómo trabaja una persona con experiencia | «Así prepararía yo esta retrospectiva, y esto es lo que vigilo» |
| Facilitar | El equipo tiene la respuesta pero necesita una estructura | «Listemos opciones y luego votemos» |
| Coaching | El equipo puede encontrar su propia respuesta con preguntas | «¿Qué haría más pequeño este elemento?» |
| Coraje profesional (confrontar) | Un patrón está dañando los resultados o la seguridad | «Noté que nos saltamos los criterios cada vez; ¿qué nos cuesta eso?» |

Ajusta la postura a la etapa de `references/team-dynamics.md`: más enseñanza y estructura al formarse, coaching en la tormenta, apoyo al normarse, delegación al rendir.

Preguntas de coaching útiles: ¿Qué resultado buscamos? ¿Qué aprendimos en este sprint? ¿Qué haríamos si no pudiéramos agregar alcance? ¿Quién más necesita participar? ¿Cuál es el cambio más pequeño que podríamos probar el próximo sprint? ¿Cómo sabremos que funcionó?

## Antipatrones del scrum master

| Antipatrón | Por qué daña | Reemplázalo con |
|---|---|---|
| Actuar como gerente de proyecto (asigna tareas, lleva horas, reporta estatus) | Quita la autogestión | Ayuda al equipo a planificarse y darse seguimiento solo |
| Secretario de reuniones | Los eventos se vuelven rituales | Haz coaching sobre el propósito y la salida de cada evento |
| Único punto de contacto para todo | El equipo sigue siendo dependiente | Enseña al equipo a manejar a los interesados y los impedimentos |
| Arreglar todos los problemas | Indefensión aprendida | Pregunta primero, arregla solo lo que el equipo no pueda |
| Métricas como garrote | Manipulación, miedo | Usa los números como preguntas |
| Ocultar impedimentos hacia arriba | La organización nunca aprende | Hazlos visibles y escálalos con responsables |
| Mezclar roles sin acuerdo | Conflictos de interés | Haz explícitos y con límite de tiempo los roles dobles |

Antipatrones del product owner con los que el scrum master ayuda: un escribano de requisitos sin decisiones, un dueño ausente, un comité, un backlog usado como lista de deseos.

## Notas de escalamiento

Empieza con un equipo y un producto. Cuando el producto necesita más gente de la que un equipo puede coordinar, agrega equipos alrededor del mismo objetivo del producto.

- Un product backlog, un product owner (posiblemente con dueños de área para las partes), una definición de terminado compartida y una cadencia de integración compartida.
- Cada equipo mantiene su propio backlog y objetivo del sprint y lleva sus propios eventos.
- Agrega un foro entre equipos para dependencias e integración (una reunión al estilo «scrum de scrums», corta, solo con representantes) y una revisión conjunta para que los interesados vean un incremento integrado.
- Mantén los equipos multifuncionales y alineados al flujo de valor; divide por componente solo cuando no haya remedio.
- Trata las dependencias entre equipos en `/pm:dependencies` y los riesgos entre equipos en `/pm:risks`; planifica pronósticos combinados con las notas multiequipo de `references/velocity-forecasting.md`.
- Los marcos escalados construidos sobre Scrum agregan capas de planificación y roles; adopta uno solo cuando el problema de coordinación sea real, y sin quitar los eventos centrales.

Cuando Scrum encaja mal: el flujo continuo con llegadas impredecibles (soporte, operaciones) se acomoda a un sistema de flujo con límites al trabajo en curso y las métricas de `references/estimation-and-flow.md`; los proyectos únicos de alcance fijo se acomodan a una entrega planificada (`/pm:project-management`). No llames «Scrum» a un enfoque de flujo o de proyecto solo porque tiene una reunión diaria.

## Cómo saber que funcionó

- Cada impedimento planteado en un daily tiene una fila en el registro con un responsable el mismo día, y ninguno pasa de su temporizador sin una entrada de escalamiento.
- El scrum master puede nombrar qué postura de coaching usó en la última retrospectiva y por qué.
- Ninguna actividad del scrum master en el último sprint coincide con una fila de antipatrones sin una nota de por qué.
- Una configuración multiequipo tiene un backlog, una definición de terminado y una lista visible de dependencias.
