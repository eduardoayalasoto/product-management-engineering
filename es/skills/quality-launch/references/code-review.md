# Revisión de código

Propósito: revisar en busca de defectos sustentados con consecuencias concretas, cada uno contrastado con su mejor contraargumento. La mayor parte de lo que produce una revisión es sospecha sin ordenar; esto conserva solo los hallazgos sobre los que alguien puede actuar.

Úsalo cuando: alguien pida "revisa esto", "busca bugs" o "¿es seguro este fix?". El mismo método aplica a cualquier artefacto construido donde dos partes deben coincidir (un pipeline de datos, un conjunto de configuración, un modelo de fórmulas).

## Idea central

Los defectos que los revisores pasan por alto rara vez están dentro de un solo archivo. Son desacuerdos entre participantes que, por separado, se ven razonables: quien llama y quien es llamado, productor y consumidor, quien escribe y quien lee después, dos ramas que deberían terminar en el mismo estado. Revisa el acuerdo, no el archivo.

## Dimensiones

| Dimensión | Ancla | Dónde |
|---|---|---|
| Corrección (por defecto) | Acuerdos entre participantes a través de una frontera | Este archivo |
| Rendimiento | Carga de trabajo, demanda de recursos, crecimiento o contención, consecuencia | `references/performance-audit.md` |
| Seguridad | Fuente, frontera de confianza, destino, con un atacante que controla la fuente | `references/security-audit.md` |

Antes de investigar, declara las dimensiones elegidas, el alcance (por defecto: los cambios en curso; si no hay, el producto completo) y la línea base de comparación. "Revisa esto" significa solo corrección. Nunca reinterpretes en silencio una selección desconocida; pregunta. Al revisar cambios, sigue las dependencias más allá de las líneas modificadas y separa los defectos que el cambio introdujo de los que dejó al descubierto. Reporta; corrige solo si te lo piden. Una causa raíz se reporta una sola vez, con ambos impactos cuando tiene dos.

## Motor

Mapea un flujo, identifica una obligación, inspecciona a cada participante, construye una ejecución que la viole, traza la consecuencia, intenta refutar, reporta. Construye primero un mapa mínimo: entradas, flujos principales, dueños del estado, dependencias externas, efectos observables.

Para cada acuerdo con consecuencias anota: los participantes; el valor o efecto que se intercambia; la autoridad (quién decide la respuesta real); identidad y duración o versión; la relación requerida y la evidencia que la respalda; los órdenes relevantes; la consecuencia observable. Establece la obligación sin inventar intención, a partir de especificaciones, contratos, semántica del lenguaje o del protocolo, pruebas que codifican expectativas, o una relación necesaria entre productor y consumidor. La implementación de un consumidor, por sí sola, no prueba que el consumidor tenga razón.

Fuerza una ejecución que viole el acuerdo siempre que se pueda: haz que un valor solicitado difiera del aceptado; mantén dos operaciones activas y varía el orden en que terminan; cambia la identidad o la generación entre la observación y el uso; compara transiciones que deberían terminar de forma equivalente; inyecta una falla entre efectos; prueba entradas vacías, en el límite exacto y en el límite adyacente. Establece que cada caso es alcanzable.

Dos lentes requieren una prueba explícita, no una simple mención: **reconciliación de autoridad** (un valor solicitado no es un valor aplicado; busca estado posterior que siga derivado de la solicitud) e **identidad y correlación** (cómo encuentra un resultado a la entidad que lo originó; ejecuta dos operaciones a la vez y termínalas en desorden).

## Lentes

Lentes de diagnóstico que se traslapan, no una cuota: 1 reconciliación de autoridad; 2 identidad y correlación; 3 frescura (valores capturados antes de una espera y usados después); 4 ciclo de vida y estado derivado (caminos que deberían terminar de forma equivalente); 5 atomicidad y falla parcial; 6 repetición y conteo de efectos (reintentos, entrega duplicada, alcance de la deduplicación); 7 composición y precedencia (reglas de mezcla y sobrescritura); 8 límites, unidades y contabilidad; 9 delimitación y procesamiento incremental (elementos partidos, el último elemento); 10 representación y pérdida de información (la clase más frecuente: pendiente, ausente, vacío, cero, falso y fallido que se confunden entre sí; campos que se pierden entre productor y consumidor; valores sin resolver guardados como resueltos; casts y advertencias suprimidas en las fronteras); 11 propiedad, finalización y progreso; 12 decisiones y despacho (condiciones que se traslapan, pruebas invertidas, ramas inalcanzables, handlers que nunca se conectan, jobs que nunca arrancan); 13 verificación y observabilidad (verificaciones que no pueden fallar, errores tragados, efectos cuya ausencia nada detectaría).

## Refutación

Un hallazgo necesita las cinco condiciones: una obligación sustentada; una ejecución factible que el sistema real permite; una contradicción concreta; una consecuencia observable; un contraargumento examinado.

| Resultado | Regla |
|---|---|
| Conservar | La evidencia establece el defecto y el contraargumento revisado no lo impide |
| Descartar | La evidencia citada desmiente la ejecución, la obligación o la consecuencia |
| Sin resolver | Se desconoce un contrato o un hecho de ejecución esencial; se lista aparte |

- Un defecto de corrección puede dañar solo a quien lo provocó y aun así ser grave; no importes a corrección la prueba de atacante y víctima propia de seguridad.
- Absorber no es prevenir: una caché que casi siempre acierta o un reintento que casi siempre funciona es una coincidencia con buenas probabilidades. Descarta solo con un mecanismo nombrado que haga imposible la ejecución.
- "Casi siempre funciona" describe una condición de carrera, no una refutación.
- Un hallazgo raro sigue siendo un hallazgo; su arreglo es una elección (acotar un supuesto, eliminar el caso, rechazarlo con claridad), salvo que cruce una línea como pérdida de datos o un secreto filtrado (`references/independent-review.md`, Triaje).
- Deduplica por acuerdo violado, nunca por archivo. No hay cuota; cero hallazgos sustentados es un resultado válido.

## Trabajo en paralelo

Reparte flujos completos o grupos de acuerdos conectados, nunca archivos ni clases de lentes. El coordinador construye el mapa; cada trabajador recibe un flujo acotado, inspecciona ambos lados de sus acuerdos y devuelve candidatos con evidencia, refutaciones completadas y relaciones sin resolver; el coordinador reconcilia las relaciones que cruzan asignaciones, y los candidatos sólidos pasan por una verificación aparte. Permite lecturas que se traslapan. Usa al mejor revisor disponible, una sola familia de modelos por corrida para que los resultados sean atribuibles, y avisa a los trabajadores que están leyendo, no editando.

## Reporte

```
Review scope / baseline / dimensions:

[Severity] [Dimension] Concrete consequence
  Expectation: required behavior and its evidence
  Trigger: feasible preconditions and execution
  Defect: the violated relationship
  Evidence: location for EVERY participant
  Impact: observable consequence and scope
  Refutation: strongest counterargument checked, and why it fails
  Remedy: minimal correction to the violated relationship
  Verification: executed versus established from source

Coverage / unexamined areas and essential unknowns:
```

Cobertura significa trabajo realizado: por dimensión, examinada con hallazgos, examinada sin hallazgos, no aplicable, o no examinada con su motivo. Di "sin hallazgos sustentados en el alcance examinado", nunca que el trabajo está libre de bugs. Indica qué está bien construido y los límites de la revisión estática.

## Cómo saber que funcionó

- Cada hallazgo nombra una ejecución que rompe un acuerdo, sobrevivió a la refutación y cita ambos lados.
- Nada de lo reportado es estilo ni una sospecha sin fundamento.
- La cobertura indica qué se examinó y qué no, por dimensión.
- Los pendientes sin resolver se listan aparte de los hallazgos.
