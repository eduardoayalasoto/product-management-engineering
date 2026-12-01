# Red team: ataca el plan antes de que lo haga la realidad

Propósito: encontrar los supuestos que sostienen el plan y cuya falla lo haría fracasar, atacarlos en su versión más fuerte y entregar, para cada uno, la evidencia por reunir esta semana, un criterio de descarte y la prueba más barata.
Úsalo cuando: antes de comprometer recursos en un documento de requisitos, un roadmap, un memo de estrategia o una apuesta de una línea; cuando un plan solo ha recibido comentarios corteses.

Un red team no es un pre-mortem. Un pre-mortem imagina que el plan ya fracasó y narra por qué. Un red team ataca ahora los supuestos vivos, mientras la prueba más barata aún puede ejecutarse. El objetivo es una decisión más afilada, no una lista de riesgos más larga: cinco supuestos letales reales con sus pruebas valen más que veinte riesgos genéricos.

## Procedimiento

1. **Extrae todas las afirmaciones** que el plan da por verdaderas: sobre el usuario, el mercado, la restricción, el mecanismo, el calendario. Sepáralas en las que sostienen el plan (si son falsas, el plan muere) y las cosméticas. Ataca solo las que sostienen el plan.
2. **Fortalece y luego ataca (steelman).** Enuncia la razón más fuerte por la que la afirmación podría ser verdadera y ataca esa versión. Atacar una versión débil no demuestra nada.
3. **Escribe cada modo de falla como "Falla si ___"**, concreto y falsable. "Falla si la activación no es la restricción real" es mejor que "riesgo de ejecución".
4. **Ordena** por (impacto si está equivocado) x (probabilidad de estar equivocado) x (lo barato de probar). La parte superior de la lista es lo que hay que probar esta semana. Abre con el orden.
5. **Auto-refuta; no fabriques.** Trata un riesgo como real salvo que el plan ya cite evidencia en contra. Si una afirmación está bien razonada, dilo con claridad. Nunca inventes una debilidad; un red team que fabrica dudas es tan inútil como uno que sella todo sin revisar.
6. **Para cada supuesto letal que sobreviva** dale al operador algo que hacer:

| Campo | Contenido |
|---|---|
| Afirmación | La aseveración que sostiene el plan |
| Falla si | La condición precisa que rompe el plan |
| Evidencia por conseguir esta semana | La cifra, consulta o conversación específica que lo confirma o lo descarta a bajo costo |
| Criterio de descarte | El umbral en el que te detienes o cambias de rumbo |
| Prueba más barata | El experimento más pequeño que mueve la creencia |

7. **Segunda opinión opcional.** Solo cuando el usuario lo pida, pasa el mismo plan por otro revisor o modelo y marca dónde discrepan los dos; distintos revisores pasan por alto cosas distintas. Lo predeterminado es una sola revisión sin esa fricción.

## Diseño de la salida

```
Red team: <plan en una línea>
Principales supuestos letales (ordenados, de 3 a 5): afirmación / falla si / evidencia esta semana / criterio de descarte / prueba más barata
Qué está bien razonado: dilo de forma explícita y por qué
Qué no pude evaluar: brechas donde el plan dio muy poco para juzgar
Qué hacer ahora: la prueba que se ejecuta primero
```

## Reglas

- Sin hombres de paja: ataca la versión fortalecida o no ataques.
- Sin listas de riesgos genéricos: cada elemento es específico de este plan.
- Sin fabricación: si el plan es sólido, dilo y nombra lo único que aún vale la pena verificar.
- Termina con qué hacer, no solo con qué temer.

## Ofertas después de la revisión

Convierte el principal supuesto letal en un experimento (`references/ideas-and-experiments.md`); ejecuta un pre-mortem como complemento (`/pm:risks`); reescribe la sección más riesgosa del plan para atender lo que sobrevivió.

## Cómo saber que funcionó

- De tres a cinco supuestos letales, cada uno con un "falla si" que alguien pueda verificar.
- La salida nombra lo que resistió, no solo lo que es débil.
- Una persona nombrada puede ejecutar la primera prueba más barata dentro de la semana.
