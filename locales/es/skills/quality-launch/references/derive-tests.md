# Derivar pruebas y el mapa de cobertura

Propósito: convertir la intención documentada en casos de prueba concretos y en un mapa de cobertura que diga qué está verificado, qué solo está propuesto y qué no está cubierto, para que las brechas auditadas no se reabran. En modo de solo verificación, reporta dónde el mapa está desactualizado sin reescribirlo.

Úsalo cuando: alguien pregunte "¿qué deberíamos probar?", necesites un mapa de cobertura, o debas saber si el mapa existente está vigente. Requiere primero intención documentada (`references/document-app.md`, `references/shipping-artifacts.md`).

## Modo 1: Derivar

1. **Lee la intención y las pruebas que existen.** Lee los documentos del sistema como afirmaciones sin verificar; luego haz el inventario de lo que las pruebas existentes afirman y de lo que corre hoy en la compuerta del proyecto. Distingue la cobertura existente de la propuesta; si no hay pruebas, dilo con claridad. Donde falte intención, dilo; nunca inventes reglas para probar.
2. **Extrae las reglas que valen la pena probar:** casos de acceso permitido y denegado, sobre todo al cruzar fronteras; validación de entradas y codificación de salidas; idempotencia de los jobs y llaves de deduplicación; valores por defecto que fallan cerrado (errores, timeouts, cachés vacías y rutas de flags deben denegar); exactamente cuándo se envía un mensaje, se confirma una escritura o se dispara una acción de pago; restricciones de solo datos públicos; contratos de salida y límites de herramientas de las automatizaciones, con una prueba por cada límite que la ficha de la automatización marque como aplicado. Omite el comportamiento cosmético; prueba las reglas cuya falla daña a alguien distinto de quien actúa.
3. **Construye el mapa de cobertura.** Una fila es "existente" solo si una prueba afirma hoy la regla. Una fila por caso de uso: regla, comportamiento esperado incluido el caso negativo, evidencia (documento y ubicación), tipo de prueba, estado (existente, propuesta, ninguna). Tipos de prueba: unitaria; integración determinista contra una dependencia que el producto controla para pruebas; extremo a extremo (el producto en ejecución usado como lo encuentra su usuario, con una sesión real para los pasos con inicio de sesión); en vivo con guarda (un servicio externo real, detrás de un interruptor explícito); manual (visual o de criterio). Asocia cada recorrido documentado con la prueba extremo a extremo que lo ejercita, leyendo qué afirma y cómo inicia sesión; señala los recorridos cubiertos solo con identidad simulada o navegador simulado, y registra los pasos de pago o de bandeja real que quedan en las suites en vivo o de operador.
4. **Propón pruebas.** Para cada regla que una prueba determinista pueda fijar, da el nombre, la intención arrange-act-assert y el caso negativo que debe rechazar, agrupadas por documento o flujo. Prefiere la prueba más pequeña con una afirmación clara por frontera. Un helper puro complementa la prueba del punto de aplicación real; nunca lo reemplaza.
5. **Recomienda la compuerta.** Sigue la política de compuerta declarada del proyecto y registra su fuente; si el conjunto determinista no está dentro de ella, repórtalo como hallazgo. Donde no haya política, recomienda que las suites deterministas controlen cada cambio, que las pruebas en vivo con guarda sean opcionales y nunca bloqueen, y que los merges exijan verde. Redacta cambios de pipeline o de protección de ramas solo si te lo piden, y obtén aprobación antes de aplicarlos.
6. **Reporta en cuatro secciones separadas:** cobertura existente, pruebas propuestas, brechas ordenadas por lo que expone cruzarlas, y recorridos.

## Modo 2: Solo verificar

Compara el mapa con los documentos y las pruebas; no escribe nada y no ejecuta pruebas. Una fila está desactualizada cuando: una regla documentada no tiene fila o la fila cita una regla que ya no se enuncia; una fila marcada como existente nombra una prueba que ya no está o que no afirma la regla; una prueba fija una regla que el mapa marca como propuesta o ninguna; una ruta citada, un nombre de prueba o un comando de compuerta ya no coincide; un recorrido documentado no tiene prueba extremo a extremo o solo tiene cobertura simulada. Si no existe mapa, indícalo y aun así lista los recorridos sin cobertura extremo a extremo. Deja al dueño la decisión de qué lado está mal.

```
Coverage check: [scope] - check-only, nothing written
### Stale entries
1. [rule or row] - Map says: [entry] - Documents or tests say: [what] - Owner decides: fix map, document or test
### Not checked
### Journeys without end-to-end coverage
### Summary
[date], version [id], scope; [N] rows read, [N] stale, [N] not checked. Tests read, not run.
```

## El mapa: quién lo escribe y sus secciones

- **Lo escribe quien ejecutó la compuerta, y nadie más.** Un constructor registra solo las corridas que él hizo, con sus límites. Quien da el visto bueno al trabajo reescribe la evidencia de finalización a partir de su propia corrida completa.
- Empieza con la línea de evidencia (fecha y última versión liberada); después: **corridas de la compuerta** (cada código de salida leído del log; una corrida en rojo queda junto a la repetición en verde; una corrida parcial dice que es parcial; "escrita, aún no ejecutada" es un estado propio), **verificaciones posteriores a la liberación**, **cobertura existente** (cada archivo de prueba citado existe), **propuesta**, **recorridos** (recorrido, actores y entrada, prueba y caso, última corrida, qué queda fuera de la compuerta) y **brechas** (incluidas las precondiciones que el dueño dispensó y los casos de captura no adquiridos).
- La primera etapa que introduce datos aterriza como mínimo: cada recorrido del segmento como prueba extremo a extremo confirmada en el repositorio, con inicio de sesión real por rol; aislamiento entre clientes; acciones de una sola vez rechazadas la segunda vez; marcado hostil mostrado como texto; el health check que reporta el estado del almacén de datos; el arranque que se niega a iniciar si falta un ajuste obligatorio.

## Notas

- Una prueba inestable de cualquier tipo sale de la compuerta hasta que se arregle; si no, la gente ignora la compuerta.
- Las pruebas derivadas mantienen cerrada una brecha auditada: las auditorías encuentran la brecha de hoy, las pruebas impiden que la edición de mañana la reabra.

## Cómo saber que funcionó

- Cada regla documentada tiene una fila; cada fila marcada como existente nombra una prueba que hoy la afirma.
- Las brechas están ordenadas y los recorridos nombran su prueba extremo a extremo o su brecha.
- En modo de verificación no cambió nada en disco y se citan ambos lados de cada entrada desactualizada.
- No se inventó ninguna regla donde los documentos callan.
