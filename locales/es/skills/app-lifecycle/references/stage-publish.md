# Etapa 7 en detalle: publicar

Propósito: el primer deploy: el repositorio en un host de código, el primer deploy con su entorno y una ruta de salud, todavía con identidad y base de datos de desarrollo.

Úsalo cuando hagas el primer deploy de un producto. Las etapas anteriores están en `references/stages-slice-and-proof.md`.

## 7. Publicar

**Produce.** El repositorio en el host de código, el primer deploy con su entorno y una ruta de salud. Todavía con identidad y base de datos de desarrollo, sin dominio propio. La URL no se comparte con nadie: el registro está abierto y las páginas legales son marcadores de posición hasta la puerta de entrada.

**Terminado cuando.** La puerta completa (ambas suites de navegador) y la serie de revisiones de la fase pasaron antes del push que despliega; el deploy está en verde; la ruta de salud desplegada reporta la base de datos; el dueño puede iniciar sesión y usar la app desde un teléfono que nunca vio su laptop.

**Hacerlo bien**
- Empieza la historia del producto con un commit que contenga su punto de partida (desde un repositorio de plantilla, no un clon). Ese commit pertenece al producto, así que toda revisión del producto completo lo incluye. Una carpeta cuya historia empezó en otra parte (clon o fork) recibe el mismo tratamiento; sus tags y ramas no son los releases del producto. El primer push va solo al repositorio que el dueño creó para el producto.
- Nombra la rama del producto en el primer push y, en el procedimiento de release, el nombre de la rama de producción para más adelante.
- Mantén la configuración de build del host en el repositorio y no añadas nada de lo que el dashboard pueda divergir. Sin un comando de build, el host puede publicar la raíz del repositorio como archivos estáticos y toda página da 404.
- La ruta de salud solo responde cuando la configuración se analizó y la base de datos respondió, así que una sola solicitud dice cuál mitad está mal. Ábrela primero.
- El entorno del host contiene el conjunto sin el cual la app se niega a arrancar, con los secretos marcados como secretos. Una key pública compilada en el bundle del navegador se necesita en tiempo de build. La variable de URL de la aplicación es la fácil de omitir: nada local la necesitó, el build queda en verde, toda solicitud falla, y las tarjetas de compartir, el archivo robots y el sitemap emiten URLs que solo resuelven en la máquina de build. Las variables de prueba nunca van en el host.
- Revisa la fase completada antes del primer push que despliega, porque el host construye lo que empujas; empuja el commit que la revisión aprobó (`/pm:quality-launch`).
- Aún no hay monitor de uptime; un deploy de desarrollo que nadie usa no tiene nada que vigilar. Se propone una vez que el go-live se sostiene.
- Un worker desplegado contra la base de datos de desarrollo se aísla de los workspaces de las cuentas de prueba, o las suites pasan a su propia base de datos, antes de que arranque.
- Cuando el build falla, lee el log desde arriba. Una configuración faltante, un comando de build que no escribiste o un error de tipos en un archivo que corregiste hace días significan todos que el host construye un commit sin tu trabajo: la rama no está empujada. Hacer commit no es publicar; cada push a esta rama es un deploy y recibe antes una ronda de revisión.

**Parte del dueño.** El repositorio del producto en el host de código (privado a menos que se quiera público; nuevo y vacío, sin nada agregado en la creación, cuando no se hizo desde plantilla); el sitio y el entorno del host, o un token con el que el agente los configura (con tiempo limitado, y teniendo presente que algunos tokens de host alcanzan toda la cuenta; `references/environments-and-secrets.md`); nada para monitoreo todavía.

## Cómo saber que funcionó

- La ruta de salud desplegada reporta la base de datos y ninguna variable está sin definir en el host.
- No se empujó nada a la rama de deploy sin una ronda de revisión previa.
- La URL no se comparte con nadie y se entiende que el registro está abierto y con legal en marcadores de posición.
