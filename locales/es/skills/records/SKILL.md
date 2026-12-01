---
name: records
description: "Úsala al mantener al día la fuente única de verdad del producto y los registros vivos: el documento maestro (SSOT) con su bitácora de sesiones, los registros de decisiones, supuestos y cambios de alcance, los niveles de evidencia E0-E3 para cada hecho reportado, el versionado de documentos (MAJOR.MINOR), el checklist para propagar un cambio a todas las piezas derivadas y el changelog del proyecto. Incluye plantillas del SSOT, la bitácora de decisiones, el registro de supuestos y el registro de cambios."
---

# SSOT, registros, versiones y propagación

## Documento maestro (SSOT)

Un solo archivo en la raíz del producto, que se lee primero para saber en qué punto está todo sin abrir cada carpeta. Contiene el estado actual, el inventario de entregables (qué existe, en qué etapa, en qué estado) y la **bitácora de sesiones**. Plantilla: `assets/ssot.md`.

Dos reglas:

1. **La bitácora de sesiones nunca se edita ni se borra.** Si algo cambia, agrega una entrada nueva.
2. **El inventario de entregables vive dentro del SSOT**, no en otro archivo; si se mantiene aparte, se desfasa.

## Registros vivos (uno por tema)

| Registro | Contiene | Formato |
|---|---|---|
| Riesgos | Riesgos con puntaje, señal y mitigación | `/pm:risks` |
| Dependencias | Lo que otros equipos deben entregar | `/pm:dependencies` |
| Supuestos | Lo que se da por cierto sin evidencia | `assets/assumption-register.md` |
| Decisiones | Qué se decidió, quién, por qué y qué se descartó | `assets/decision-log.md` |
| Cambios de alcance | Qué cambió, quién lo pidió, efecto en plazo y capacidad | `assets/change-register.md` |
| Bitácora de horas | Horas por actividad, si el cliente las factura | la del perfil |

Los registros de riesgos y dependencias pertenecen a `/pm:risks` y `/pm:dependencies`. Las claves `paths.*` del perfil dicen dónde vive cada registro. Si el perfil ya apunta a un documento para un tema, úsalo y agrégale las columnas que falten; no crees un duplicado.

`log_append` agrega una sección con fecha y está pensado para bitácoras narrativas (bitácora de sesiones, narrativa de decisiones); las bitácoras con forma de tabla se editan como filas.

Una **decisión de gestión o de producto** va en la bitácora de decisiones. Una **decisión técnica de implementación** (framework, librería, patrón) va en su propio registro técnico si el perfil lo tiene; no la dupliques entre los dos.

## Niveles de evidencia

Cada hallazgo, estado o cifra que este plugin reporta lleva uno:

| Nivel | Significado | Puede reportarse como |
|---|---|---|
| E0 | Dicho de memoria o heredado de otro reporte | Una pregunta, no un hecho |
| E1 | Está en un documento del proyecto, sin corroborar | "Según el plan..." |
| E2 | Corroborado por una segunda fuente o por la minuta de la reunión | Hecho, con su fuente |
| E3 | Verificado directamente (archivo, sistema, prueba ejecutada) | Hecho verificado |

Un reporte que contradice a otro se trata como una **contradicción** y se muestra con ambas fuentes (`/pm:capacity-changes`).

## Versiones de documentos

- Esquema **MAJOR.MINOR**. La versión sube **cuando el usuario acepta**, no en cada edición.
- Un archivo vigente por documento; las versiones anteriores pasan a la carpeta de archivo (una carpeta graveyard o la que indique el perfil) con fecha.
- Antes de escribir un documento compartido, revisa el autor y la fecha de la última edición; nunca sobrescribas lo que guardó otra persona.

## Propagación de cambios

Cuando cambia el plan, un hito, un registro o una decisión, actualiza **todas** las piezas que lo repiten. Checklist:

1. El documento fuente del cambio.
2. Hojas, diagramas y vistas derivadas (hoja de cálculo del plan, Gantt, ruta crítica, diagramas de arquitectura o equivalentes, los scripts que los generan): regénéralas, no las edites a mano.
3. Los índices de carpetas y del SSOT.
4. Los registros afectados (riesgos, dependencias, decisiones).
5. Los reportes pendientes de enviar.
6. Busca texto desactualizado en todas las piezas.

Los perfiles listan sus piezas derivadas concretas en `profile.md`.

## Changelog del proyecto

Un `CHANGELOG` a nivel de hito: qué cambió y dónde. No sustituye a la bitácora de sesiones ni al registro de decisiones; es el mapa rápido.

## Cómo saber que funcionó

- Cualquiera puede leer el SSOT y llegar al estado real sin preguntar.
- Ningún par de documentos dice cosas distintas sobre el mismo tema sin una contradicción registrada.
- Cada hecho reportado muestra su nivel de evidencia.
- Tras un cambio de plan, buscar el valor anterior no encuentra nada.
