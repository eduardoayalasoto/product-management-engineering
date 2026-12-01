# Cambios de datos, vistas previas y rollback

Propósito: cómo llegan los cambios de datos a producción, cómo mostrar un avance temprano al dueño, qué aporta un canario autenticado y cómo se revierte cada tipo de cambio.

Úsalo cuando: una versión cambia un esquema de datos, el dueño quiere un vistazo temprano o planeas un rollback. Demostrar qué se está sirviendo está en `references/release-deployments.md`.

## Cambios de datos y de esquema

- **Nunca dependas de una publicación para aplicarlos, ni para no aplicarlos.** Lee la configuración de la integración y registra si la plataforma aplica los cambios al publicar, con la fecha de lectura. Sin leer significa que sí los aplica.
- Si el push también aplica cambios, la compilación y el cambio de datos empiezan juntos sin nada que los ordene. Aplica los cambios pendientes por la vía controlada tras el adelante del dueño y antes de la publicación, relee el registro para que nada quede pendiente compitiendo con la compilación, y mantén fuera de la carpeta de recolección los archivos que no pretendes ejecutar.
- **Llega a producción solo con sus datos de conexión explícitos.** Mantén la herramienta de línea de comandos sin vincular para ambos entornos; un par de opciones "link" y "target" no tiene una precedencia confiable entre versiones. Nombra el destino en cada comando.
- Un cambio que elimina y recrea algo que el código anterior invoca rompe ese código entre la aplicación y el fin de la compilación: nombra esa ventana en el mensaje de adelante una vez que el producto tenga usuarios.

## Vistas previas, canarios autenticados y superficies instaladas

- **Vista previa temprana para el dueño solo cuando el dueño la pide.** Usa un túnel de desarrollo o el push nombrado; todo push que despliega aún necesita revisión primero. Di en qué fase no se ha ejecutado la revisión. La dirección de un túnel es pública: solo desarrollo, enlace compartido únicamente con el dueño, túnel y servidor detenidos al terminar.
- **Un smoke test sin autenticación no puede ver la ruta autenticada.** Ejecuta un canario con credenciales dedicadas después de deploys que tocan el inicio de sesión, las sesiones, la propiedad o los derechos de uso, y declara que una instancia de identidad de desarrollo distinta no demuestra nada sobre el inicio de sesión de producción.
- **"Listo para probar" significa instalado en cada superficie que el dueño usa, sin nada que el dueño deba hacer primero.** Los sitios sirven el último push, las apps instaladas su última compilación instalada, los teléfonos su último paquete enviado; estos divergen en silencio. Di qué superficie lleva qué compilación y cuál necesita recargar o reiniciar.
- **Para un cliente instalado, lee la instalación** con la misma sonda de eliminación, no el resumen del despliegue.

## Rollback, por runtime

Planéalo antes de necesitarlo; un rollback nunca ensayado se nombra en el mensaje de adelante de una versión que podría necesitarlo. Corregir hacia adelante a través del checklist es lo predeterminado.

- **Código:** vuelve a desplegar el deploy anterior una vez que se sabe que funciona con el esquema actual; los cambios a la estructura de datos solo avanzan, así que restaura una columna o firma eliminada primero con un cambio hacia adelante probado.
- **Un runtime que el push no compila:** a menudo solo una reversión, publicada por el checklist y desplegada; una protección que acepta solo la punta rechaza una versión anterior por diseño, así que levántala deliberadamente para un deploy. El propio rollback de una plataforma de workers devuelve la versión anterior sin compilar.
- **Esquema:** nunca edites un cambio aplicado; escribe uno compensatorio.
- **Configuración:** restaura el último valor conocido como bueno y recompila cuando es un valor de tiempo de compilación, ya que se compiló dentro. Una captura de pantalla registra el valor previsto, no el vivo.
- **Una llave sospechosa de filtrarse:** rótala de inmediato; si se está usando en tu contra, revócala primero y acepta que todo poseedor falla hasta actualizarse. Actualiza cada copia que lee un deploy, vuelve a desplegar cada runtime que la contiene y regístralo.

## Cómo saber que funcionó

- El registro de la versión declara si un push aplica cambios de datos, con la fecha de lectura, y nada pendiente compitió con la compilación.
- El mensaje de adelante nombra cualquier rollback aún no ensayado.
- Cada superficie que el dueño usa está declarada con la compilación que lleva.
