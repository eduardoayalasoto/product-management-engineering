# Enrutamiento y secuencia

Cómo elige el orquestador la skill a ejecutar a partir de la intención del usuario, la etapa del producto y sus compuertas, y cómo ordena y paraleliza la cola. Úsalo al planear elementos o cuando una solicitud no nombra una skill.

## De la intención a la skill

| El usuario quiere... | Pon en cola |
|---|---|
| Saber cómo van las cosas | `/pm:start` (diagnóstico) |
| Abrir la semana o conducir una ceremonia | `/pm:cadence` |
| Sprints, backlog, estimaciones | `/pm:scrum` |
| Un acta de constitución, plan, RACI, control de cambios | `/pm:project-management` |
| Costos, financiamiento, pronóstico | `/pm:budget` |
| Herramientas, accesos, plantillas, espacio de documentación | `/pm:work-system-setup`, `/pm:access-control` |
| Un riesgo o una dependencia | `/pm:risks`, `/pm:dependencies` |
| Un informe o un plan de interesados | `/pm:stakeholders`, `/pm:writing` |
| Saber si se puede lanzar | `/pm:quality-launch` |
| Un cambio de alcance o de capacidad | `/pm:capacity-changes` |
| Registros y propagación | `/pm:records` |

Si la intención coincide con dos filas, pon en cola ambas como elementos separados. Si no coincide con ninguna, haz una pregunta antes de poner en cola.

## De la etapa a las skills requeridas

Las skills que normalmente deben haberse ejecutado (o ejecutarse) antes de salir de una etapa.

| Etapa | Skills requeridas |
|---|---|
| Descubrir | `/pm:discovery`, `/pm:market-research` |
| Definir | `/pm:definition`, `/pm:strategy`, `/pm:project-management` (acta de constitución), `/pm:stakeholders` |
| Planear | `/pm:project-management`, `/pm:risks`, `/pm:dependencies`, `/pm:budget`, `/pm:capacity-changes`, `/pm:work-system-setup` |
| Construir | `/pm:cadence`, `/pm:scrum`, `/pm:risks`, `/pm:dependencies`, `/pm:quality-launch` |
| Validar | `/pm:quality-launch`, `/pm:stakeholders`, `/pm:records` |
| Lanzar | `/pm:quality-launch`, `/pm:go-to-market`, `/pm:app-lifecycle`, `/pm:risks` |
| Operar | `/pm:measure-operate`, `/pm:analytics` |

La detección de la etapa sigue a `/pm:start`; la etapa declarada en el perfil es un punto de partida que se verifica contra los archivos. Una skill que no aplica (por ejemplo `/pm:budget` para una herramienta interna sin financiamiento) se Omite con un motivo, nunca se deja fuera.

## Secuencia

1. Primero los cimientos: perfil, acta de constitución y registros antes que las ceremonias; accesos y herramientas antes de la planeación del sprint.
2. Los riesgos y las dependencias se vuelven a ejecutar siempre que otra skill cambie el alcance, el plan o el equipo.
3. Los elementos de calidad y lanzamiento dependen de los elementos de construcción que verifican.
4. Usa `Depende de` solo para un orden real; no encadenes elementos por costumbre.

## Paralelismo

Los elementos se ejecutan en paralelo cuando no hay dependencia entre ellos, escriben archivos distintos y caben en el límite de trabajo en curso. Ejemplo: `/pm:market-research` y `/pm:stakeholders` pueden correr juntas; `/pm:budget` espera al plan.

## Traspasos entre roles

Cuando un elemento cambia de manos, quien lo entrega produce un paquete de entrega (`/pm:delegation`) y quien lo recibe es el Dueño del elemento. El orquestador acepta el paquete solo si trae evidencia, y entonces cierra o continúa el elemento. Ver `references/orchestrating-agents.md`.

## Conflictos

Si los resultados de dos skills no coinciden (fechas del plan vs capacidad), pon en cola un elemento de `/pm:capacity-changes` o de `/pm:records` y muestra ambas fuentes; no elijas una.

## Cómo saber que funcionó

- Cada elemento en cola se rastrea a una solicitud del usuario o a una skill requerida de la etapa.
- Ninguna skill requerida por la etapa falta sin una fila Omitida y su motivo.
- Los elementos en paralelo no comparten dependencia ni archivo de salida.
- Una solicitud que no coincidió con ninguna skill produjo una pregunta, no una suposición.
