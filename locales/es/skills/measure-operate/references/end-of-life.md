# Fin de vida: retirar un producto o funcionalidad

Propósito: retirar un producto, funcionalidad o integración sin sorprender a los usuarios, perder datos ni romper promesas, desde la decisión hasta las verificaciones finales.

Úsalo cuando: se retira, reemplaza o fusiona un producto o funcionalidad, o cuando cierra un proyecto y lo que construyó dejará de operarse. El cierre de un proyecto que sigue operando está cubierto en la skill measure-operate.

## 1. Confirma la decisión y sus razones

- Quién decidió, cuándo y con qué evidencia (uso, costo, estrategia, riesgo). Regístralo en el registro de decisiones (`/pm:records`).
- Qué se retira exactamente: alcance, usuarios, datos, integraciones, contratos.
- La alternativa a la que se pasarán los usuarios, si la hay, y qué pierden en el cambio.
- La fecha objetivo y por qué esa fecha. Revisa los compromisos que la limitan: contratos, niveles de servicio, retención regulatoria, periodos de facturación, picos de temporada.

## 2. Evaluación de preparación

| Área | Pregunta |
|---|---|
| Usuarios | ¿Quién lo usa, cuánto y para qué? ¿Qué solución alterna existe? |
| Dependencias | ¿Qué depende de él (otros productos, reportes, automatizaciones, socios)? (`/pm:dependencies`) |
| Datos | ¿Qué datos contiene, quién es su dueño, qué debe conservarse, exportarse, archivarse o borrarse? |
| Accesos | ¿Qué cuentas, llaves, permisos e integraciones existen y deben cerrarse? |
| Dinero | Suscripciones, licencias, hospedaje y costos de soporte que se detienen; reembolsos o créditos adeudados |
| Obligaciones | Contratos, deberes legales y regulatorios, periodos de retención, periodos de aviso |
| Riesgos | ¿Qué podría salir mal durante el retiro? (`/pm:risks`) |

Si la evaluación muestra un bloqueo duro (una obligación incumplida, una dependencia crítica sin migrar), la fecha se mueve o el alcance se reduce.

## 3. Secuencia de interesados

Informa a las personas en un orden que evite que alguien se entere por rumor (`/pm:stakeholders`):

1. Quienes toman la decisión y los dueños que deben aprobar y ser dueños del plan.
2. Los equipos internos que cargarán el trabajo: soporte, ventas, éxito, operaciones, finanzas, legal, seguridad.
3. Clientes o socios clave que necesitan contacto personal y una ruta de migración.
4. Todos los usuarios, mediante un aviso formal.
5. Las audiencias restantes: páginas públicas, documentación, listados, canales de los socios.

Para cada audiencia registra qué necesita saber, qué debe hacer, el canal, quién envía y la fecha. Los borradores esperan aprobación.

## 4. Habilitación interna

Antes de que salga el mensaje al cliente: informa a soporte con la línea de tiempo, respuestas a las preguntas probables y rutas de escalamiento; entrega a ventas y éxito el mensaje y la oferta de migración; prepara la documentación para la transición; acuerda quién maneja excepciones, prórrogas y quejas.

## 5. Mensaje al cliente

Claro, temprano y específico. Incluye: qué cambia, la fecha de retiro y las fechas intermedias clave, por qué (con honestidad y brevedad), qué deben hacer los usuarios y para cuándo, qué alternativa o ayuda de migración existe, cómo exportar sus datos, qué pasa con los datos después de la fecha, dónde hacer preguntas y cómo obtener ayuda. No prometas lo que no está decidido. Envía un primer aviso con anticipación suficiente para la audiencia, recordatorios en los momentos acordados y un aviso final poco antes de la fecha. Respeta los periodos de aviso contractuales.

## 6. Manejo de datos y accesos

- Ofrece la exportación en un formato utilizable antes de cerrar el acceso; confirma qué incluye.
- Aplica las reglas de retención: conserva lo que debe conservarse, borra lo que debe borrarse, archiva el resto con fecha y dueño.
- Planea el borrado con un paso de verificación y un registro de qué se borró y cuándo; mantenlo consistente con los compromisos de privacidad y los contratos con clientes.
- Elimina o rota credenciales, llaves y cuentas de servicio; deshabilita integraciones; retira el acceso de personas y sistemas por etapas (primero solo lectura, luego cerrado).
- Actualiza el monitoreo y las alertas para que el retiro no genere incidentes falsos, y quita lo que ya no se necesita.

## 7. Secuencia de retiro

Un orden típico: anunciar; detener nuevos registros; detener nuevas ventas; congelar nuevas funcionalidades; ofrecer migración; pasar a solo lectura; ventana final de exportación; apagar; mantener una redirección o una página de cierre clara por un periodo definido; borrar datos según el plan. Cada paso tiene una fecha, un dueño y una verificación.

## 8. Verificaciones de retiro

- No queda ningún usuario activo en la ruta retirada, o las excepciones están registradas con fecha y dueño.
- Los sistemas, reportes y automatizaciones dependientes se migraron o se retiraron conscientemente.
- La facturación y las suscripciones están detenidas o liquidadas.
- Los datos se exportaron, archivaron o borraron según lo planeado, con un registro.
- Las credenciales e integraciones están cerradas; el hospedaje y las licencias están cancelados.
- La documentación, los listados y las páginas públicas están actualizados o redirigidos; soporte tiene un guion de cierre.
- Los registros se entregaron o archivaron con fecha (`/pm:records`); las lecciones están registradas (`references/post-launch-review.md`).

## Cómo saber que funcionó

- Cada audiencia fue informada en el orden planeado, con una fecha registrada.
- Los usuarios tuvieron una exportación o ruta de migración funcional antes de que se cerrara el acceso.
- Cada elemento de las verificaciones de retiro está confirmado con evidencia o registrado como excepción con un dueño.
- El manejo de datos y accesos está documentado: qué se conservó, borró o archivó, y cuándo.
