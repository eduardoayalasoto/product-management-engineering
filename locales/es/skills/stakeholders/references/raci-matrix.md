# Matriz RACI

Propósito: establecer, para cada entregable o decisión, quién hace el trabajo, quién responde por él, a quién se consulta y a quién se informa. Elimina la brecha del "pensé que tú lo tenías".

Úsala cuando: arranque un proyecto (acta de constitución), un rol se sume o se vaya, un traspaso siga fallando, o dos personas crean que una decisión les corresponde.

## Letras

| Letra | Significado |
|---|---|
| R, Responsable (Responsible) | Hace el trabajo |
| A, Aprobador (Accountable) | Responde por el resultado y tiene la última palabra |
| C, Consultado (Consulted) | Aporta antes de la decisión; en dos sentidos |
| I, Informado (Informed) | Se le avisa después; en un solo sentido |

## Reglas

1. **Exactamente una A por fila.** Cero significa que nadie decide; dos significa un conflicto.
2. Al menos una R por fila. La A también puede ser R.
3. Mantén pequeña la C; cada C adicional hace más lenta la decisión.
4. Las filas son entregables y decisiones, no tareas.
5. Las columnas son roles, no nombres, para que la matriz sobreviva a los cambios de personal.
6. Un rol con solo I en todas las filas probablemente pertenece al plan de comunicación.

## Plantilla

| Entregable o decisión | Patrocinador | Líder de producto | Líder de entrega | Ingeniería | Calidad | Operaciones | Representante de usuarios |
|---|---|---|---|---|---|---|---|
| Acta de constitución y alcance | A | R | C | C | I | I | C |
| Presupuesto y cambios al mismo | A | R | C | I | I | I | I |
| Plan y meta del sprint | I | A | R | C | C | I | I |
| Desbloqueo de un impedimento | I | C | A | R | I | I | I |
| Decisión de liberación | I | A | C | R | C | C | I |
| Reporte ejecutivo | I | A | R | C | I | I | I |
| Traspaso a operaciones | I | A | C | R | C | R | I |

Adapta los roles y las filas; conserva la regla de una sola A. Un patrocinador que es aprobador en muchas filas es normal; la verificación señala sobrecarga solo cuando un rol es aprobador en la mayoría de las filas.

## Conflictos

| Síntoma | Solución |
|---|---|
| Dos A en una fila | Pide al patrocinador que nombre una; la otra pasa a C |
| Sin A | Asigna el rol más cercano al resultado |
| Un rol es R en la mayoría de las filas | Riesgo de sobrecarga; regístralo en `/pm:risks` y `/pm:capacity-changes` |
| La A no está disponible al momento de decidir | Nombra por escrito a un suplente (`/pm:strategy`, derechos de decisión) |

## Cómo revisarla

1. Revísala en el kickoff, en cada cambio de equipo o de alcance y en cada puerta de fase.
2. Recórrela fila por fila y pregunta a cada A: "¿Aceptas esto?".
3. Verifica el escalamiento: cuando una R se bloquea, a quién se avisa primero.
4. Guarda la matriz con el acta de constitución; registra los cambios como decisiones (`/pm:records`).

## Cómo saber que funcionó

- Cada fila tiene exactamente una A y al menos una R.
- Cada A confirmó su fila.
- La matriz usa roles y tiene versión y fecha.
- El último desacuerdo sobre quién decide se resolvió mirando la matriz.
