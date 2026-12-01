# El plan del producto

Propósito: las fases y etapas que llevan el producto desde su primera pantalla hasta el release y más allá, cada una con su alcance y estado. El estado vive aquí y solo aquí.

Úsalo cuando planees la siguiente etapa, cuando te pregunten qué está hecho o qué sigue, y en cada release.

## Reglas

- Las fases parten de las etapas por defecto (`references/stages-brief-to-design.md`, `references/stages-sample-screens-and-setup.md`, `references/stages-slice-and-proof.md`, `references/stage-publish.md`, `references/stage-front-door.md`, `references/stages-go-live-to-next.md`) o de una fila de capacidad (`references/capability-proposals.md`). El plan de un producto puede fusionar, dividir o reordenar las etapas por defecto; su plan manda.
- Los saltos y aplazamientos de etapa nombran la decisión del dueño y un disparador de regreso. Un visto bueno general no exime a una etapa sin nombre. Ejemplo: "El dueño aplazó la prueba de permisos en el navegador hasta que exista el segundo rol; retomar antes de que ese rol se publique." Una etapa que queda "sin iniciar" detrás de trabajo posterior, sin aplazamiento registrado, es un defecto.
- Cada etapa declara su propio terminado-cuando, algo que una persona pueda verificar al finalizar. Los terminado-cuando por defecto son un punto de partida; escribe los propios del producto.
- Declara en el mensaje del plan la división en fases, la cadencia y la estimación en horas de constructor. El coordinador elige los límites según lo que los agentes manejan bien, lo que los frena y lo que mejora la calidad (`/pm:delegation`). De dos a cuatro fases suelen bastar para una primera versión; la agrupación sugerida es etapas 0 a 3, 4 a 7 y 8 a 9, no un mandato. Pon los límites de fase en pushes que despliegan: una fase que abarca uno recibe una ronda de revisión a la mitad. El dueño puede dejar la división exacta al agente.
- Estima el plan completo y cada parte en horas de constructor aproximadas, etiquetadas como estimaciones. Toma cada número de una fase registrada de la misma forma y nómbrala, o llámalo suposición; un build de otra forma no es base. Cuando el registro contiene las estimaciones anteriores de este build junto a las horas reales, escala una estimación leída del código por su razón y dilo. Cuenta en las estimaciones de fase las corridas completas de la puerta medidas y la serie de revisiones, incluida una repetición tras las correcciones; las estimaciones de etapa cuentan las pruebas tocadas y las verificaciones del coordinador. Las opciones presentadas al dueño muestran horas de constructor aproximadas y las obligaciones duraderas de servicio, almacenamiento, job o proveedor junto a cada una. Declara por separado los costos de tiempo transcurrido cuando difieran. Experiencia: las estimaciones leídas del código resultaron dos a tres veces demasiado altas cuando el registro ya contenía la razón; las puertas completas tardaron mucho más de lo supuesto y corrieron varias veces por pieza delegada.
- Mantén ligeras las verificaciones de etapa y completa las verificaciones de fase en orden: pruebas tocadas y verificaciones del coordinador por etapa, luego la puerta completa, las verificaciones visuales, la verificación de documentos y una serie nueva de revisiones antes del push de cierre y la vista previa (`/pm:quality-launch`).
- Mantén el estado de probado por el dueño en cada fase visible, separado de la finalización técnica. Esperar una vista previa no detiene la siguiente fase ejecutable. Mantén abierta la evidencia explícita de terminado que solo puede dar el dueño, con la preparación técnica registrada por separado. La retroalimentación se convierte en etapas de la fase en curso; solo esperan las decisiones exclusivas del dueño. El mensaje de visto bueno del release nombra cada fase visible aún no probada.
- Cada línea de etapa nombra sus recorridos, specs y evidencia de finalización: alcance, terminado-cuando, estado y el brief (activo mientras está en curso, archivado cuando termina: `references/stage-brief.md`). Al terminar la etapa márcala como hecha frente a su terminado-cuando o declara qué la mantiene abierta. Lista los recorridos que cambia y sus specs end-to-end confirmados; las etapas que no añaden ninguno lo dicen. Un "click-through pendiente" que sobrevive semanas mientras avanzan las etapas posteriores es la falla que esto previene.
- El estado vive aquí. La sección del producto lleva como máximo tres líneas de él con un enlace de vuelta.
- La narrativa de lo que envió cada release (contenidos, lo que encontraron sus revisiones y puertas) pasa al historial de releases en el siguiente release. Las reglas que un release enseñó van a las instrucciones del agente; la historia no.
- Las capacidades planeadas permanecen explícitamente como planeadas. Una fila que está propuesta o en curso nunca se escribe como si existiera.

## Esqueleto

```markdown
# Product plan

Phases and stages from first screen to release and beyond, with scope and status. Status lives here; the product section carries at most three lines with a link back; release narratives move to <release history path> at the next release.

## Status
<One short paragraph: current phase and stage, what is in production and what is not, what waits on whom.>
Estimated total: <rough builder hours, labelled estimate>. Parts: <estimates>.
Cadence: <phase split; coordinator stage checks and full phase close>. Contract: <suites; owner-chosen omissions with reason and revisit trigger>. One full gate run: <measured duration>.

## Phases

### Phase 1: <scope>
Estimate: <hours, labelled>. Done when: <clickable, deployable state and phase-check evidence>. Status: <not started | in flight | technically ready, evidence | complete, evidence>. Owner preview: <not tried | tried, date and feedback>.

- <stage>: <scope>. Estimate: <hours>. Journeys and specs: <journeys and committed spec paths, or none changed>. Done when: <what a person can check>. Status: <not started | in flight (what keeps it open) | done (date, evidence) | deferred (owner decision, return trigger)>. Brief: <active or archived path>.

### Phase 2: <scope>
...
```

Una línea de etapa llenada por tipo: el primer slice real (inicio de sesión que aterriza en el inicio del miembro, workspaces, las salas de un anfitrión, la página pública de la sala, preguntas y votos a favor). Recorridos y specs: inicio de sesión y propiedad de la sala se mapean a un spec con sesión iniciada; la participación anónima a un spec público. Terminado cuando: los anfitriones no pueden ver las salas de los demás; los usuarios anónimos en teléfono pueden preguntar y votar una vez; una etiqueta script enviada se renderiza como texto; la suite con sesión iniciada pasa dos veces consecutivas; las pruebas tocadas pasan; los documentos principales describen el slice. Estado: hecho, con fecha, registro de pruebas, diff y evidencia de documentos, y la revisión de pantalla del coordinador.

## Cómo saber que funcionó

- Cada línea de etapa tiene un terminado-cuando, un estado con evidencia o un aplazamiento del dueño con nombre, y una ruta de brief.
- Un lector encuentra el estado actual en un solo lugar y la sección del producto solo apunta a él.
- Las estimaciones llevan una fuente (una fase registrada o "suposición") y están etiquetadas como estimaciones.
