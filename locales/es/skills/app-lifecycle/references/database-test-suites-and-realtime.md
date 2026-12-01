# Prueba de la base de datos: la excepción de tiempo real, suites de integración y de catálogo

Propósito: La excepción de tiempo real a la regla de ninguna llave en el navegador y las dos suites de prueba que prueban el modelo de acceso.

Úsalo cuando escribas las pruebas de integración o de catálogo, o consideres el tiempo real del lado del navegador. El modelo de acceso en sí está en `references/database-access-model-and-proof.md`.

## La excepción de tiempo real

La base de datos nunca ve el token del proveedor de identidad y las escrituras se quedan del lado del servidor. La única excepción que vale la pena reabrir es el tiempo real del lado del navegador, que cuesta una configuración de autenticación de terceros, una política de solo lectura acotada al recurso público y una llave de nuevo en el navegador. Decídelo cuando la queja sea un retraso de polling de cinco segundos, no antes; el dueño confirma primero que el retraso es el problema. Hasta entonces las superficies en vivo hacen polling de una función de snapshot pública a través de un objeto tipado de lista permitida, cada cinco segundos mientras la pestaña está visible, en pausa durante la mutación del propio visitante.

## La suite de integración

Hace real la base de datos de desarrollo con el esquema aplicado, deny-all, rechazos entre tenants, invariantes y condiciones de carrera, todo a través de las funciones SQL reales. Simula la identidad con un verificador mock detrás de la misma costura que usa el proveedor. No es una prueba de migración desde cero salvo que se agregue una y se nombre. Corre en la compuerta; si necesita una credencial que la ejecución unitaria no debe tener (la cadena de conexión de desarrollo), sepárala en su propio script, todavía dentro de la compuerta. Después de aplicar una migración, regenera los tipos desde ese destino y ejecútala. Una prueba que necesita un login restringido puede correr contra una base de datos local con todas las migraciones aplicadas; sin su URL se omite con aviso fuerte y quien ejecute la compuerta completa la ejecuta.

Las pruebas en vivo de denegación de permisos pasan por el gateway con la llave publicable, la única razón por la que esa llave está en el entorno. Ningún código de la aplicación la lee, así que no está en el esquema de la app; debe pertenecer al destino de desarrollo exacto. Si está ausente, la suite se omite con aviso fuerte; si está configurada y se rechaza con un 401, falla.

## La suite de catálogo

Enumera cada relación y función de los esquemas protegidos desde el catálogo y verifica seguridad a nivel de fila activada, cero políticas, los permisos, las vistas invoker, y que las únicas funciones definer son las firmas fijadas. No ejecuta identidad ni fixtures: una consulta de catálogo de solo lectura contra el proyecto que nombra la variable de URL de la app. Llega a él mediante una función de metadatos fija con la llave privilegiada (que a su vez es una función que el catálogo debe aprobar), o mediante la herramienta de línea de comandos con la cadena de conexión propia de desarrollo expandida desde el archivo del operador (no agrega nada al esquema public; CI llega a desarrollo de la misma manera, y donde necesita la API de administración recibe un token con scope a un proyecto de desarrollo propio).

## Reglas derivadas de los errores de estas suites

- Un rechazo del gateway no es prueba de una denegación de la base de datos. Una llave publicable ausente omite con aviso fuerte; una llave configurada rechazada con 401 falla; admite la llave antes de afirmar permission denied; ejecuta las aserciones de catálogo con la llave privilegiada de forma independiente. Una llave vencida dejó una vez que una suite de seguridad a nivel de fila pasara sin llegar a la base de datos.
- Afirma un rechazo a través de una llamada a función por estado HTTP, SQL state y mensaje juntos. El gateway responde con un not-found a una llamada que no coincide con ninguna firma de función antes de que la base de datos verifique privilegio alguno, así que una prueba que espera solo un 404 pasa contra un esquema que carece de la función, y una sonda enviada con nombres de argumento equivocados no prueba nada sobre los permisos. Llama con nombres de argumento reales.
- La suite de catálogo nombra su destino y prueba que llegó: toma el ref del proyecto de la variable de URL de la app, nunca de un enlace o archivo de configuración, omite con aviso fuerte cuando no se nombra ninguno, y hace que la primera aserción sea que las tablas propias del producto están presentes. Todas las demás aserciones esperan una lista vacía, así que contra un proyecto equivocado o vacío pasarían todas; una ausencia solo es afirmable una vez que la superficie se prueba presente de forma independiente.
- En Windows, entrega a la herramienta de línea de comandos el SQL de varias líneas mediante un archivo temporal, nunca como argumento, porque el shell lo deforma.
- El proyecto de desarrollo alojado falla de forma intermitente; lee todo el log rojo antes de culpar a una prueba (`references/database-gotchas-in-depth.md`).
- Nunca pruebes contra datos o credenciales de producción; solo una prueba de humo sin escrituras toca producción.

## Cómo saber que funcionó

- La primera aserción de la suite de catálogo es que las tablas del producto existen, y falla cuando apunta a un proyecto vacío.
- Un rechazo del gateway nunca se acepta como prueba de una denegación de la base de datos.
- Las actualizaciones en vivo hacen polling de un snapshot público hasta que el retraso del polling sea la queja declarada.
