# El brief de etapa

Propósito: lo que el agente de sesión entrega a un constructor para una etapa: la meta, las decisiones que la obligan, los archivos que tocará, los límites del constructor, lo que el constructor termina por sí mismo y contra qué se juzga la etapa cuando regresa. Un archivo por etapa activa.

Úsalo cuando delegues una etapa a un constructor (`/pm:delegation`) o revises lo que uno devolvió.

## Reglas

- Un brief, no un guion de pulsaciones de teclado. Declara la meta una vez, entrega las decisiones vinculantes y el contexto, y deja que el constructor elija los medios. Las microinstrucciones numeradas son escribir recetas disfrazadas de brief.
- Si el brief fuera casi tan largo como el diff, escribe tú el diff. La prueba es el tamaño, no el tiempo; un constructor que pasó doce minutos en un cambio de quince líneas no escribió nada.
- Mantén separados dos terminado-cuando.
  - El terminado-cuando de la etapa es el del plan, copiado, para que la etapa se juzgue contra lo que el dueño aceptó, no contra lo que regresó. El coordinador es dueño del deploy, la vista previa de la fase y la puerta completa de la fase; el constructor puede correr pruebas contra desarrollo.
  - "Terminado, para este traspaso" es lo que el constructor termina y corre por sí mismo: código, pruebas escritas, corridas y fallas corregidas, líneas de documentación, una nota breve y los comandos que correrá el agente de sesión. Donde la herramienta del constructor no pueda correr una suite, nombra el bloqueo y quién la corre ("el lanzamiento del navegador está bloqueado aquí; escrita, tú la corres").
  - Una prueba cambiada para que pase se nombra en el traspaso con el porqué. Una aserción relajada o un fallback añadido pueden volver verde una falla real; el agente de sesión lee cada una en el diff.
  - Todo traspaso dice con claridad que es un traspaso de código, no la etapa terminada, y lista lo que se escribió pero no se corrió. El agente de sesión marca la etapa como terminada solo a partir de su propia corrida contra el terminado-cuando de la etapa. Constructores cuyo sandbox no alcanzó ninguna base de datos han reportado conteos de la puerta que nadie corrió.
- El acceso de prueba a desarrollo excluye cambios operativos y credenciales de producción. El constructor nunca despliega, aplica migraciones, hace push, cambia un ajuste o secreto de un proveedor, ni lee credenciales de producción. Solo un agente corre suites sobre datos de desarrollo compartidos a la vez. Una migración nueva va al agente de sesión para que la aplique a desarrollo antes de correr las pruebas que dependen de ella. Deploys, migraciones, secretos de workers, ajustes y simulacros se quedan con el agente de sesión; el constructor nombra cada uno como un comando.
- Presupuesta en el brief y en el plan de la etapa las pruebas que el sandbox no puede correr, incluida una pasada de corrección de integración por el agente de sesión, usando la latencia de ida y vuelta medida de la base de datos real.
- Una etapa que añade o cambia pantallas nombra el método `/pm:ui-design` y lleva sus filas del mapa de jobs. Un constructor que no lee ningún disparador nunca abre un método al que no se le apunta, y carga uno solo a partir de algo instalado en él.
- Sin constructor, el agente de sesión construye la etapa por sí mismo y la línea del plan para la etapa es su brief; no hace falta un archivo aparte.
- Lo que reporta un constructor es una afirmación. Un diff delegado es código sin revisar: léelo, vuelve a correr las pruebas que toca el traspaso y reescribe la evidencia de cobertura a partir de tu propia corrida. La puerta completa de la fase y la serie de revisiones cubren la etapa; no se requiere una ronda por traspaso.
- Cuando la etapa termina, el brief pasa sin cambios a una carpeta de archivo (por ejemplo `docs/history/briefs/<stage>.md`) y la línea del plan apunta allí. Una carpeta sin ningún brief significa que ninguna etapa está en curso.

## Esqueleto

```markdown
# <stage>: <one-line goal>

## Goal
<What the stage delivers, in a paragraph, in the product's terms. Use cases it serves, by number from the brief.>

## Done when
<The plan's done-when for this stage, copied. The session agent judges it from its own run.>

## Done, for this hand-off
<Code, durable tests committed with the change where permitted, current doc lines. Run what you write and fix failures. Name each blocker, each suite not run and who runs it, and every test changed to make it pass, with why. Leave changes uncommitted when the session agent owns the commit. Report what was built, choices where this brief was silent, spec corrections, and commands for the session agent. Open with: this is a code handoff, not the stage done.>

## Builder boundaries
Never deploy, apply migrations, push, change a provider setting or secret, or read production credentials.
One agent runs suites on shared development data at a time; coordinate the window.
Hand new migrations to the session agent before tests that need them.
Use dedicated test accounts. The coordinator reruns stage tests and runs the full gate at phase end.

## What stays with the session agent
<Deploys, promotions, pushes, applied migrations, provider settings, secrets, drills, production credentials. Name each operational step as one command in the note.>

## Decisions that bind it
- <Product-section rules, decision-log entries and default choices this stage holds, with where each lives.>
- <What is deliberately not in this stage.>
- <Rules earlier reviews taught, folded in before the builder starts.>

## Screens (when the stage adds or changes any)
- The design method and its reference read before any screen.
- Jobs-map rows served: job in the user's words, screen, its one question, its primary action.
- Data rules that stay out of the copy, each with the plain-words outcome a screen shows instead.
- Example data filling every screen touched.
- The coordinator checks affected screens at stage end and before phase review (routine rendered check; full walkthrough, critique and audit for new or materially changed journeys).

## Files it will touch
- <Files and areas, and docs whose lines it will make false.>

## Tests and docs that land with it
- <Each journey added or changed and its committed end-to-end spec; harness and gate command; live or operator steps kept outside the gate; core docs.>
- <Every existing page and function the stage touches exercised, not only new ones.>
- <Round-trip latency and integration-test budgets; one session-agent fix pass if the sandbox cannot run them.>

## Needs a person
- <Dashboard settings, accounts, judgement numbers: anything the builder cannot do or decide.>
```

## Cómo saber que funcionó

- El brief copia textualmente el terminado-cuando del plan y lo separa de los criterios del traspaso.
- El traspaso devuelto nombra las suites no corridas, las pruebas cambiadas y los pasos operativos como comandos.
- La carpeta de archivo está vacía cuando ninguna etapa está en curso.
