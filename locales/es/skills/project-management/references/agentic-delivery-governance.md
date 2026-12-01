# Gobernar la entrega cuando contribuyen agentes de IA

Propósito: las reglas de responsabilidad para el trabajo de entrega en el que agentes de software ejecutan tareas: quién es dueño, quién revisa, qué cuenta como terminado y cómo terminan los ciclos con honestidad.
Úsalo cuando: delegues tareas a un agente, planees un ciclo de entrega automatizado o revises si el trabajo producido por un agente puede aceptarse.

La guía de nivel producto para trabajar con agentes está en `/pm:ai-in-product`; la delegación de trabajo entre personas, en `/pm:delegation`. Un script hace cumplir las reglas de abajo: `references/scripts.md` (`loop_gate.py`).

El modo de falla no es la mala salida sino la salida sin dueño: trabajo del que ninguna persona responde, que nadie verificó y que se cerró con el optimismo de lo que lo produjo.

## Modelo de delegación

Delegar transfiere la ejecución, nunca la responsabilidad. La persona sigue siendo la dueña; el agente es un colaborador. Cada acción queda registrada y es auditable. Los planes de varios pasos se detienen ante una persona en los puntos de decisión. Puertas:

- **G1:** cada tarea nombra a una persona dueña.
- **G2:** cada tarea ejecutada por un agente nombra además a una persona revisora que no sea el agente (la persona dueña puede revisar, pero un segundo par de ojos es mejor para el trabajo crítico).

## Disciplina de verificación

- **G3, aceptación verificable:** la aceptación es un comando que devuelve éxito o fallo, o un criterio que contiene un umbral (un número). «Se ve bien» o «mejoró» no pueden ser una puerta.
- **G4, evidencia antes que estado:** una tarea está terminada solo con evidencia registrada; una dispensa necesita un motivo registrado por una persona. Nunca registres un éxito que no observaste.
- Quien actúa no juzga su propio trabajo. El verificador lo ejecuta o lo lee alguien o algo distinto, y el verificador nunca se edita para que pase.

## Honestidad al terminar

- **G5:** un ciclo no puede cerrarse mientras alguna tarea no esté ni terminada ni dispensada.
- **G6:** un presupuesto agotado (intentos por tarea o iteraciones por meta) con trabajo pendiente es un escalamiento a la persona nombrada con el registro de evidencia, nunca un reporte de éxito. Los presupuestos se activan de forma mecánica, no cuando quien actúa siente que terminó.

## Acciones que requieren aprobación

Las acciones destructivas o difíciles de revertir (borrar registros, cambiar permisos, configuraciones de toda la organización, enviar mensajes externos, mover trabajo a terminado sin evidencia) son estados de detención que requieren aprobación, no pasos del ciclo. Nombra a quien aprueba antes de empezar. Reglas de acceso: `/pm:access-control`.

## Principios de diseño

1. **Flujos de trabajo antes que agentes:** la mayor parte de la automatización de gestión es una rutina fija (clasificar, ejecutar una verificación, reportar). Usa un ciclo abierto solo cuando cada vuelta necesite retroalimentación nueva.
2. **Criterios claros hacen funcionar los ciclos de evaluación:** un generador y un crítico solo mejoran los resultados cuando la aceptación es verificable, por eso G3 va antes de que empiece el ciclo.
3. **Contexto estructurado, no relleno:** dale al agente el estado mediante un archivo guardado o una consulta estructurada que pueda releer, de modo que una sesión nueva pueda continuar cualquier iteración.
4. **La higiene de datos es una condición previa:** los agentes amplifican la calidad del tablero que leen. Campos completos, criterios de aceptación en las descripciones y estados honestos son requisitos previos.
5. **Rastro de auditoría:** registra quién lo pidió, qué agente, qué cambió, la evidencia y quién lo aceptó.

## Forma del plan

Un plan de ciclo es una meta, presupuestos y tareas. Cada tarea: id, título, dueño, ejecutor (persona o agente), revisor, aceptación (comando o criterio), estado (por hacer, en curso, terminada, bloqueada, dispensada), evidencia, intentos, motivo de dispensa. Ejecuta la puerta antes de ejecutar (modo plan) y otra vez antes de cerrar (modo cierre).

## Roles en el RACI

Agrega una fila por cada entregable ejecutado por un agente: el agente como R, el dueño como A, el revisor como C con poder de veto, el patrocinador como I. Consulta `references/raci-and-contact-matrix.md`.

## Cómo saber que funcionó

- Cada tarea de un plan de ciclo tiene una persona dueña, las tareas de agentes tienen una persona revisora y el plan pasa la puerta antes de ejecutarse.
- Ninguna tarea se marca como terminada sin evidencia y ninguna puerta se editó durante la ejecución.
- Todo ciclo que agotó su presupuesto produjo un escalamiento con la evidencia adjunta, no una nota de éxito.
