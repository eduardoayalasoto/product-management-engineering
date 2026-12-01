# Escenarios de prueba

Propósito: convertir historias o criterios de aceptación en escenarios que un probador pueda ejecutar sin más interpretación: objetivo, condiciones iniciales, rol, pasos con resultados esperados.
Úsalo cuando: escribas casos de prueba o un plan de pruebas, definas pruebas de aceptación para una historia o valides una implementación frente a sus criterios.

## Procedimiento

1. Revisa la historia y sus criterios de aceptación (o el requisito, la sección de la especificación, la descripción de la funcionalidad).
2. Define el objetivo de la prueba: el comportamiento específico por validar.
3. Establece las condiciones iniciales: estado del sistema, preparación de datos, configuración, permisos.
4. Identifica el rol de usuario que realiza la prueba.
5. Divide la interacción en pasos, cada uno con un resultado esperado observable.
6. Agrega casos límite (entrada inválida, fronteras, concurrencia) y fallas.
7. Entrega escenarios listos para ejecutarse.

## Categorías de escenarios

| Categoría | Cubre |
|---|---|
| Camino feliz | El flujo esperado funciona. Escríbelos primero |
| Casos límite | Fronteras, entradas inusuales, operaciones concurrentes |
| Manejo de errores | Qué pasa cuando algo sale mal; pruebas negativas donde debe fallar con elegancia |
| Seguridad (si aplica) | Autenticación, permisos, acceso a datos |
| Rendimiento (si aplica) | Carga, tiempos de espera, datos grandes; límites indicados como "carga en menos de dos segundos" |
| APIs | Límite de tasa, tiempo de espera, solicitudes mal formadas, fallas de autenticación |

Cada criterio de aceptación corresponde al menos a un escenario. Señala los escenarios que necesitan un ambiente especial o simulación de terceros (mocking).

## Plantilla

```
Escenario: <nombre claro>
Prueba: <id de la historia o del requisito>
Objetivo: <qué valida esto>
Condiciones iniciales: <estado>, <datos o configuración>, <preparación del usuario o permisos>
Rol de usuario: <quién>
Pasos:
| Paso | Acción | Resultado esperado |
Resultados esperados: <resultados observables>
Poscondiciones: <estado al terminar>
Prioridad: crítica | alta | media | baja
```

Después de los escenarios:

```
Matriz de cobertura: requisito | camino feliz | casos límite | manejo de errores | notas
Requisitos de datos de prueba: qué datos deben existir para ejecutarlos
```

## Ejemplo (solo la forma)

Escenario: ver la sección "vistos recientemente". Condiciones: el usuario ha visto al menos dos productos y está en la página de un producto distinto. Pasos: abrir la página de un producto y ver la sección al final con los elementos vistos antes; desplazarse hasta ella y revisar miniaturas, títulos y precios; comprobar que el producto actual no aparece; hacer clic en una tarjeta y llegar a la página del producto correspondiente. Resultados: la sección aparece solo después de al menos una visita previa; cada tarjeta muestra una hora de "visto"; la sección carga en menos de dos segundos.

## Siguiente

Datos para ejecutarlos: `references/sample-data.md`. Historias detrás de ellos: `references/user-stories.md`. Control de la liberación y manejo de defectos: `/pm:quality-launch`.

## Cómo saber que funcionó

- Cada criterio de aceptación aparece en la matriz de cobertura con al menos un escenario.
- Existen casos negativos y de error, no solo caminos felices.
- Un probador que no escribió la historia puede ejecutar un escenario y decidir si pasa o falla solo con los resultados esperados.
