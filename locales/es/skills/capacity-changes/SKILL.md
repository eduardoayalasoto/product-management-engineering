---
name: capacity-changes
description: "Úsala al planear un periodo largo, cuando alguien pide agregar, quitar o cambiar alcance, cuando dos fuentes se contradicen o cuando se están posponiendo decisiones. Cubre capacidad y calendario (mapa de disponibilidad, carga contra capacidad, puntos únicos de falla, semana de cierre antes de una pausa), el ciclo de vida de los supuestos, el control de cambios de alcance, las contradicciones entre fuentes y la deuda de decisiones."
---

# Capacidad, supuestos y control de cambios

Tres áreas que muchas veces no tienen dueño y causan sorpresas.

## Capacidad y calendario

**Problema típico:** un plan que asume que las personas están disponibles todos los días e ignora vacaciones, feriados, pausas y personas compartidas con otros proyectos.

1. **Calendario del perfil** (`calendar` en `.pm/profile.json`): feriados, pausas y fechas de cierre. Cada semana, marca los días no laborables.
2. **Mapa de disponibilidad:** días disponibles por rol por semana. Pídelo a cada área al inicio de la planeación de un periodo largo; si falta, regístralo como una dependencia interna vencida (`/pm:dependencies`).
3. **Carga contra capacidad:** días de trabajo comprometidos divididos entre días disponibles. Por encima de 85% se recorta el plan; por encima de 100% no es creíble.
4. **Puntos únicos de falla:** cualquier entregable que solo una persona puede hacer se marca como riesgo en la categoría "Capacidad" (`/pm:risks`).
5. **Antes de una pausa larga:** una semana de cierre con congelamiento de alcance, una entrega de pendientes de cada área y verificación de lo que corre sin supervisión.

## Supuestos

Un supuesto es algo que el plan necesita que sea cierto y que nadie ha verificado. Documento vivo: plantilla `assumption-register.md` en `/pm:records`.

| Campo | Contenido |
|---|---|
| ID, supuesto | Una oración afirmativa y falsable |
| Categoría | Valor, Uso, Viabilidad, Factibilidad, Contrato, Datos |
| Si es falso | Qué se rompe |
| Evidencia hoy | Qué lo respalda, con su nivel (E0 a E3) |
| Cómo validar | La prueba más barata |
| Dueño y fecha límite | Rol y fecha antes de que se necesite |
| Estado | Abierto, Validado, Refutado |

Un supuesto refutado genera un riesgo o un cambio. Un supuesto sin evidencia que sostiene un hito crítico se trata como riesgo. Todo lo que en los documentos del proyecto aparezca como "por confirmar" se mueve aquí para que no se pierda.

## Control de cambios de alcance

Todo cambio al alcance acordado (agregar, quitar, modificar el criterio de un entregable) se registra antes de ejecutarse. Documento vivo: plantilla `change-register.md` en `/pm:records`.

1. **Registra:** qué cambia, quién lo pidió, por qué y en qué fecha.
2. **Evalúa:** efecto en plazo, capacidad, riesgos y dependencias; qué sale si algo entra.
3. **Decide:** quien tenga la autoridad (según el perfil) aprueba, rechaza o difiere; la decisión va en la bitácora de decisiones.
4. **Propaga:** plan, hitos, criterios y reportes (`/pm:records`).
5. **Un cambio posterior al congelamiento de un hito** se trata como cambio de alcance y requiere una decisión explícita.

## Contradicciones entre fuentes

Dos documentos o dos reuniones que dicen cosas distintas se registran como contradicción hasta que el usuario decida cuál prevalece. Lista ambas fuentes con sus fechas y no la resuelvas en silencio. Mientras tanto, el reporte usa la más reciente, marcada como "por confirmar".

## Decisiones pendientes (deuda de decisiones)

Una decisión pospuesta traslada su costo al futuro. Lista cada decisión abierta con: quién decide, fecha límite, qué queda bloqueado mientras tanto y la recomendación. Revisa la lista en cada sesión de planeación (`/pm:cadence`).

## Cómo saber que funcionó

- Cada periodo largo tiene un mapa de disponibilidad antes de que empiece la planeación.
- Cada supuesto detrás de un hito crítico tiene una prueba de validación y una fecha.
- Ningún cambio de alcance se ejecuta sin una entrada en el registro.
- Cada contradicción abierta y cada decisión pendiente indica sus fuentes, su dueño y su fecha límite.
