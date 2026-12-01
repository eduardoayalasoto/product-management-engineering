# Matriz RACI y directorio de «a quién dirigirse para qué»

Propósito: una plantilla que responde dos preguntas en un solo lugar: quién es responsable y quién rinde cuentas por cada entregable, decisión y evento (RACI), y a quién dirigirse, en qué orden, para cada tipo de tema (directorio de contactos y ruta de escalamiento).
Úsalo cuando: inicies un proyecto, agregues un entregable o un equipo nuevo, resuelvas «¿de quién es esta decisión?» o prepares un escalamiento.

Los roles se escriben como roles (patrocinador, líder de entrega). Pon nombres en tu propia copia de la plantilla, nunca en una compartida. Análisis de interesados, mapas y planes de comunicación: `/pm:stakeholders`.

## 1. Códigos y reglas

| Código | Significado | Regla |
|---|---|---|
| R | Responsable (Responsible): hace el trabajo | Al menos uno por fila |
| A | Rinde cuentas (Accountable): responde por el resultado y decide | Exactamente uno por fila |
| C | Consultado (Consulted): aporta antes de la decisión, en ambos sentidos | Pocos; cada C frena la fila |
| I | Informado (Informed): se le avisa después, en un solo sentido | Solo quien de verdad necesita saber |

Lista de validación (ejecútala cuando cambie la matriz):
- Cada fila tiene exactamente una A y al menos una R.
- La A de una fila realmente puede decidir (la autoridad presupuestal, de alcance o técnica coincide con la fila).
- Ningún rol tiene A en más filas de las que puede manejar; ningún rol es R en todo.
- Las columnas C e I son mínimas; una celda en blanco es una decisión, no un olvido.
- La ruta de escalamiento es realista en tiempo y cada nivel tiene un suplente cuando la persona está ausente.

## 2. Registro de roles (registro de interesados)

| Rol | Grupo | Autoridad de decisión | Disponibilidad | Interés | Influencia | Canal de contacto | Suplente |
|---|---|---|---|---|---|---|---|
| Patrocinador | Ejecutivo | Presupuesto, dirección estratégica | | Alto | Alta | | |
| Dueño de negocio | Negocio | Requisitos, aceptación, beneficios | | Alto | Alta | | |
| Dueño técnico | Ingeniería | Arquitectura, estándares | | | | | |
| Gerente del proyecto | Entrega | Plan, reportes, cambios dentro de la tolerancia | | | | | |
| Dueño de producto | Producto | Orden del backlog, compromisos de alcance | | | | | |
| Líder técnico | Ingeniería | Diseño técnico, calidad del código | | | | | |
| Líder de calidad | Calidad | Estrategia de pruebas, preparación para el lanzamiento | | | | | |
| Líder de diseño | Diseño | Diseño de la experiencia y de la interfaz | | | | | |
| Operaciones o soporte | Operaciones | Operación, monitoreo, soporte | | | | | |
| Proveedor externo | Tercero | Sus entregables | | | | | |

Agrega columnas de zona horaria y horario laboral si los equipos están dispersos. El interés y la influencia alimentan el mapa de interesados de `/pm:stakeholders`.

## 3. RACI por entregable y fase

Una fila por entregable o actividad de la WBS (`references/schedule-and-critical-path.md`); una columna por rol. Filas de ejemplo por fase (adapta las columnas):

| Fase | Entregable o actividad | Patrocinador | Dueño de negocio | Gerente del proyecto | Dueño de producto | Líder técnico | Líder de calidad |
|---|---|---|---|---|---|---|---|
| Inicio | Caso de negocio | A | R | R | C | C | I |
| Inicio | Acta de constitución | A | C | R | C | C | I |
| Inicio | Registro de interesados | I | C | A/R | C | I | I |
| Planeación | Línea base del alcance | C | A | R | R | C | C |
| Planeación | Cronograma y ruta crítica | I | C | A/R | C | R | C |
| Planeación | Registro de riesgos | C | C | A | C | R | C |
| Ejecución | Requisitos e historias | I | C | C | A/R | C | C |
| Ejecución | Diseño técnico | I | I | C | C | A/R | C |
| Ejecución | Construcción y revisión | I | I | I | C | A/R | C |
| Ejecución | Plan de pruebas y ejecución | I | C | C | C | R | A/R |
| Monitoreo | Reporte de estado | I | I | A/R | C | C | C |
| Monitoreo | Decisión sobre solicitud de cambio | A | R | R | C | C | C |
| Cierre | Firma de aceptación | I | A | R | R | C | R |
| Cierre | Paquete de traspaso | I | C | A | C | R | C |
| Cierre | Lecciones aprendidas | I | C | A/R | R | R | R |

A/R significa que un solo rol tiene ambas. Las decisiones también pueden ser filas:

| Decisión | Patrocinador | Dueño de negocio | Gerente del proyecto | Dueño técnico |
|---|---|---|---|---|
| Cambio de presupuesto superior a 10 por ciento | A | C | R | C |
| Cambio mayor de alcance | A | R | R | C |
| Cambio de cronograma superior a 2 semanas | A | R | R | C |
| Cambio de tecnología | C | C | R | A |
| Seguir o no seguir (go / no-go) | A | R | R | R |
| Reasignación de recursos | A | C | R | C |

### Reuniones y artefactos

| Reunión o artefacto | Frecuencia | Gerente del proyecto | Equipo | Interesados | Patrocinador |
|---|---|---|---|---|---|
| Revisión diaria | Diaria | A | R | I | I |
| Planeación de la iteración | Por iteración | A | R | C | I |
| Revisión de la iteración | Por iteración | R | R | A | C |
| Actualización a interesados | Semanal | A/R | C | R | A |
| Reunión del comité directivo | Mensual | R | I | C | A |

| Artefacto | Creador (R) | Aprobador (A) | Revisores (C) | Destinatarios (I) |
|---|---|---|---|---|
| Reporte de estado | Gerente del proyecto | Dueño de negocio | Líderes de equipo | Todos los interesados |
| Registro de riesgos | Gerente del proyecto | Patrocinador | Dueños de riesgos | Comité directivo |
| Solicitud de cambio | Solicitante | Dueño de negocio | Gerente del proyecto | Equipos afectados |
| Bitácora de decisiones | Gerente del proyecto | Quien decide | Partes consultadas | Todos los interesados |

## 4. A quién dirigirse para qué (directorio)

| Tema | Dirígete primero a | Luego a | Informa a | Canal y tiempo de respuesta esperado |
|---|---|---|---|---|
| Duda o cambio de alcance | Dueño de producto | Gerente del proyecto, luego dueño de negocio | Patrocinador si excede la tolerancia | |
| Bloqueo técnico | Líder técnico | Dueño técnico | Gerente del proyecto | |
| Retraso de fecha o dependencia | Gerente del proyecto | Patrocinador | Dueño de negocio | |
| Presupuesto o recursos | Gerente del proyecto | Patrocinador | Contacto de finanzas | |
| Calidad o aceptación | Líder de calidad | Dueño de negocio | Gerente del proyecto | |
| Acceso, seguridad o privacidad | Dueño técnico | Contacto de seguridad | Gerente del proyecto | |
| Operaciones o soporte | Contacto de operaciones | Líder técnico | Gerente del proyecto | |
| Conflicto entre equipos | Gerente del proyecto | Patrocinador | Ambos líderes | |
| Contrato o proveedor | Gerente del proyecto | Patrocinador | Contacto de compras | |

## 5. Ruta de escalamiento

| Nivel | Alcance | Quien resuelve | Escala a | Tiempo límite |
|---|---|---|---|---|
| 1 | Tarea o técnico | Integrante del equipo, luego líder técnico | Dueño de producto | 24 horas |
| 2 | Sprint o función | Líder técnico y dueño de producto | Gerente del proyecto | 48 horas |
| 3 | Impacto en el proyecto (presupuesto, plazo) | Gerente del proyecto con el dueño de negocio | Patrocinador | 72 horas |
| 4 | Estratégico | Patrocinador | Comité directivo | La siguiente reunión, máximo 1 semana |

Reglas: indica a quién se avisó dentro de las 4 horas siguientes a un escalamiento; comunica la decisión a todos los afectados en un plazo de 24 horas; registra el escalamiento y el resultado en `/pm:records`. Un mensaje de escalamiento declara la causa, el efecto, la decisión que se pide y la fecha límite; envíalo solo con la aprobación del usuario.

Propiedad de riesgos y problemas según la severidad: los problemas críticos son propiedad del gerente del proyecto y los resuelve el líder técnico con el patrocinador informado; los altos, el líder técnico; los medios, el líder de equipo; los bajos, el integrante.

## 6. Mantenimiento

Revisa la matriz en cada puerta o cada mes, y cada vez que cambien las personas, el alcance o la autoridad. Los cambios requieren al gerente del proyecto y al patrocinador; avisa a todos en un plazo de 48 horas. Da seguimiento a la salud: rapidez de decisión (decisiones rutinarias en menos de 48 horas), tasa de escalamiento (menos de 10 por ciento de los problemas), claridad de roles (más de 90 por ciento en una encuesta rápida), tiempo de resolución de conflictos (menos de 72 horas).

## Cómo saber que funcionó

- Cada fila de entregable y de decisión tiene exactamente una A y al menos una R, y la lista de la sección 1 se cumple.
- Una persona recién llegada puede encontrar, en menos de un minuto, a quién dirigirse primero, después y para informar sobre cualquier tema de la sección 4.
- Los últimos tres escalamientos siguieron la ruta, dentro de los tiempos límite, y cada uno está registrado con su resultado.
