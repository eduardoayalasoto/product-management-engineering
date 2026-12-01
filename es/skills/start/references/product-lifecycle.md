# Ciclo de vida del producto y compuertas

Un producto pasa por siete etapas. Pueden traslaparse: el caso normal es una **etapa principal** y una o dos en paralelo (por ejemplo, construir el módulo B mientras se valida el módulo A). Cada etapa termina en una **compuerta**: un conjunto de criterios que se demuestran, no se declaran.

| Etapa | Pregunta que responde | Compuerta de salida (se muestra con evidencia) | Artefactos típicos |
|---|---|---|---|
| 1. Descubrir | ¿Hay un problema que valga la pena resolver y para quién? | Problema y usuario descritos con evidencia de primera mano; supuestos críticos priorizados | Entrevistas, árbol de oportunidades, supuestos |
| 2. Definir | ¿Qué se va a construir y cómo sabremos que funcionó? | Alcance, criterios de éxito medibles y casos de uso aceptados por quien aprueba | Visión, casos de uso, artefactos por área, metas |
| 3. Planear | ¿Cómo y cuándo, con quién y con qué dependencias? | Plan con ruta crítica, capacidad calculada, línea base de riesgos y dependencias con fecha | Plan, hitos, registros de riesgos y dependencias |
| 4. Construir | ¿Avanzamos al ritmo del plan? | Cada entregable cumple su criterio de "Terminado cuando", demostrado | Planeación, daily, review, artefactos con avance |
| 5. Validar | ¿Quien lo va a usar dice que funciona? | Aceptación de las áreas (registro escrito) y calidad verificada de forma independiente | Lista de verificación de calidad, aprobaciones, pruebas de aceptación |
| 6. Lanzar | ¿Está listo para uso real y se puede revertir? | Compuerta de lanzamiento superada; plan de reversa; comunicación lista | Compuerta, notas de versión, plan de adopción |
| 7. Operar | ¿Se usa, funciona, mejora? | Métricas de adopción y calidad dentro del rango; soporte y responsables definidos | Tablero de métricas, bitácora de incidentes, backlog de mejoras |

## Cómo se determina la etapa

1. Parte de `current_stage` en el perfil (y de `parallel_stages`).
2. Verifica con evidencia: ¿se superó la compuerta de la etapa anterior? Si no, la etapa real es la anterior, sin importar lo que diga el calendario.
3. Si corre trabajo de dos etapas a la vez, indica cuál es la ruta crítica; esa es la etapa principal.
4. Regla de regreso: si durante Validar un cambio de alcance invalida un criterio de Definir, la etapa regresa a Definir para ese módulo y se registra como cambio (`/pm:capacity-changes`).

## Qué hace el plugin en cada etapa

| Etapa | Skills que se activan | Pregunta que hace el diagnóstico |
|---|---|---|
| Descubrir | `/pm:discovery`, `/pm:stakeholders` | ¿Qué supuesto, si es falso, mata el producto? ¿Cuál es la prueba más barata? |
| Definir | `/pm:discovery`, `/pm:definition`, `/pm:capacity-changes` | ¿Quién aprueba y cómo se registra? ¿Qué se queda fuera? |
| Planear | `/pm:definition`, `/pm:risks`, `/pm:dependencies`, `/pm:capacity-changes` | ¿Qué depende de quién y para cuándo? ¿Cuál es la ruta crítica? ¿Hay capacidad? |
| Construir | `/pm:cadence`, `/pm:risks`, `/pm:dependencies`, `/pm:client-governance` | ¿Qué se demostró y qué solo se dijo? ¿Qué está atorado y por qué? |
| Validar | `/pm:stakeholders`, `/pm:quality-launch` | ¿Quién falta por aceptar? ¿Qué pasa si un área no responde? |
| Lanzar | `/pm:risks`, `/pm:client-governance`, `/pm:quality-launch` | ¿Qué puede salir mal el primer día? ¿Cómo se revierte? ¿Quién le avisa a quién? |
| Operar | `/pm:measure-operate`, `/pm:risks` | ¿Qué métrica dice que funciona? ¿Quién atiende un incidente? ¿Qué se retira o se mejora? |

## Tamaño del producto

El método no cambia con el tamaño; cambia la cantidad de skills que se usan:

| Tamaño | Se usa | Se omite |
|---|---|---|
| Pequeño (menos de 4 semanas, 1 o 2 personas) | Ciclo de vida, riesgos, dependencias, decisiones, fuente única de verdad | Estrategia formal, mapa completo de interesados, plan de comunicación |
| Mediano | Todo lo anterior más cadencia semanal, interesados y visto bueno | Métricas avanzadas de operación |
| Grande o con cliente | Todas las skills, incluido el gobierno del cliente | Nada |

## Cómo saber que funcionó

- Para la etapa actual del producto hay una lista de criterios de compuerta, cada uno con su estado y evidencia.
- Nadie pasa a la siguiente etapa a menos que la compuerta anterior esté demostrada o se registre una excepción con su decisión.
- Cuando las etapas se traslapan, la etapa de la ruta crítica se nombra como principal.
