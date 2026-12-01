# Publicar un cliente mediante un canal de distribución

Propósito: los pasos que aplican cuando la versión va a un registro, tienda, directorio o canal de instaladores en lugar de un servidor que controlas: revisiones de fugas, scripts de versión, artefactos, disponibilidad, instalaciones en campo, incidencias, colaboradores y la rama que sirve un canal.

Úsalo cuando: publicas un paquete, una extensión, instaladores o una ficha, o una fuente de plugins desde la que leen las instalaciones. El registro ordenado está en `references/release-runbook.md`; la regla del back end primero está en `references/release-docs-and-backend.md`.

## D. La versión del cliente

- **Una revisión de fugas sobre el rango saliente**, cuando un repositorio público no debe llevar algo (el nombre de un repositorio hermano privado, planes comerciales, una superficie aún no anunciada). Ejecútala sobre una referencia o sobre el conjunto preparado, nunca sobre un diff suelto, que no puede ver un archivo sin seguimiento. El patrón es un respaldo; lee lo que vas a publicar con push, porque la regla no es una lista de palabras. Un fixture nuevo sin seguimiento que nombraba algo privado pasó una verificación previa a la preparación y estuvo en el historial público hasta que la siguiente verificación lo detectó.
- **Ejecuta antes del script de versión, no dentro de él, las suites que el CI alojado no ejecuta.** Un arnés roto detectado antes cuesta una corrección del arnés; detectado a mitad de la versión cuesta una versión a medio ejecutar (`references/test-harness-layout.md`).
- **El script de versión** ejecuta la compuerta (incluidas las suites de integración y en vivo), empaqueta, registra el cambio, hace push, **espera las verificaciones alojadas sobre la versión publicada antes de etiquetar**, etiqueta y adjunta el artefacto que esta corrida acaba de producir, nunca uno sobrante.
- **Una versión con varios artefactos termina solo cuando todos están adjuntos.** Lee la lista de recursos de la versión; una compilación despachada que "parecía que el trabajo estaba hecho" no es evidencia.
- **Compila los artefactos de la versión desde la etiqueta**, de modo que sean exactamente el código publicado, y prueba los artefactos compilados desde la rama antes de etiquetar; la compilación de la etiqueta no sustituye a la prueba. Una matriz de compilación cuyo paso de publicación necesita todas las ramas adjunta todo o nada, de modo que una página de descargas nunca ofrezca dos versiones a la vez.
- **Publicar no es disponibilidad.** Un canal puede escanear una versión nueva antes de listarla, y una ficha puede tardar minutos en mostrarla; su campo de "última actualización" puede no moverse mientras tanto. Consulta repetidamente por la versión, nunca la infieras de una marca de tiempo, y verifica que la consulta no excluya una versión que aún se valida. Nunca anuncies una ficha como activa; di cuándo debería aparecer y descríbela como activa solo cuando sirva la versión.
- **Una revisión de fugas, una ficha generada y la autoría** son una sola pasada: las fichas generadas pasan por el generador; los commits de un colaborador conservan su autoría a lo largo de la versión.

## E. Después de que el canal la sirve

- **Eliminaciones diferidas solo cuando el canal sirve la versión nueva.** Una ficha publicada puede cargar imágenes por dirección absoluta desde la línea principal del repositorio, de modo que borrar o renombrar una rompe la página en vivo después de la versión sin que nada local lo note. Una prueba falla ante una referencia de imagen colgante en cada fuente de fichas.
- **Cuando el producto actualiza instalaciones que ya están en campo, hacer llegar la versión a ellas es parte de la versión, verificado leyendo la instalación, nunca el resumen de la herramienta de despliegue.** "Programado" no es "hecho". Busca en el paquete instalado una cadena que la versión eliminó: su ausencia demuestra que el código nuevo está instalado, lo que un archivo de versión no demuestra.
- **Una máquina configurada a mano no es evidencia sobre la imagen que entregas.** Cuando una versión agrega algo que la imagen o el instalador entregado debe contener, la versión cambia la imagen; las máquinas de desarrollo donde se instaló a mano pasan todas las pruebas.
- **Incidencias: barre todas las abiertas**, no solo las que nombra el changelog, y lee cada hilo antes de atribuirle una corrección.
  - Por cada incidencia que la versión corrigió: un comentario firmado que diga qué se entregó y en qué versión, una etiqueta que pida al reportante confirmar, y la incidencia dejada abierta para que el reportante la cierre.
  - Una incidencia está lista solo cuando la corrección es instalable desde el canal que usa el reportante; una etiqueta de confirmación que inicia un reloj de cierre automático mientras el canal aún sirve la versión anterior puede cerrar una incidencia que nadie pudo verificar.
  - Nunca uses una palabra clave de cierre en el propio cambio, que cierra la incidencia al hacer merge.
- **Un comentario público no describe en presente nada que no se haya publicado.** Confirmado en el repositorio no es hecho: di "estará en <version>".
- **Una incidencia reabierta significa que la corrección atendió otra causa.** Confirma un diagnóstico contra la configuración del reportante, no contra una reproducción que tú construiste.
- **Un colaborador sigue visible como colaborador.** Haz merge para que su cambio sobreviva con su identidad; ajusta con cambios encima; si el historial debe colapsarse, incluye una línea de coautor con su dirección; nunca reimplementes una contribución como propia, por mucho que la reescribas. Al hacer merge de la rama de un colaborador, lee el diff y nunca tomes un lado completo en documentos compartidos.
- **Cierra el registro.**

## La rama que sirve un canal es producción

Cuando una fuente de plugins o skills nombra una carpeta sin una referencia, las instalaciones leen la cabeza de la rama servida por defecto. Hacer push ahí es una versión, con o sin etiquetas. Mantén el trabajo de la siguiente versión en otra rama, y mueve la rama servida a la versión revisada solo al dar el adelante, con la etiqueta nombrando su cabeza.

## Cómo saber que funcionó

- La lista de recursos de la versión muestra cada artefacto, cada uno compilado desde la etiqueta.
- Una búsqueda en una copia instalada muestra que una cadena que la versión eliminó ya no está.
- Ninguna ficha, comentario o anuncio describe un cambio no publicado como entregado.
- La rama servida de cualquier canal se movió solo con un adelante explícito, y la revisión de fugas se ejecutó sobre la referencia saliente.
