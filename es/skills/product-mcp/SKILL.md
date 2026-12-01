---
name: product-mcp
description: "Úsala cuando un producto vaya a abrirse a agentes de IA externos mediante un servidor remoto que habla el Model Context Protocol (MCP): agregar el servidor o una herramienta, agregarle inicio de sesión, listarlo en un directorio o registro, o publicar un paquete complementario. Ayuda a un product manager a decidir quién puede conectarse, qué puede y qué nunca puede hacer un agente, cómo se revisa el texto de las herramientas, qué límites y logs se requieren, qué clientes están verificados y cómo se mantienen al día los listados."
---

# MCP del producto: deja que agentes externos usen el producto, de forma segura

**Construye el servidor remoto y pruébalo con un cliente real antes de listarlo en cualquier parte.** Empieza con un endpoint alojado. Construye un paquete o envía a directorios solo cuando el dueño elija esos destinos de distribución.

**Mantén los datos específicos del producto en los registros propios del producto.** Esta skill los nombra por lo que contienen:

- **El contrato de la API:** cada ruta y herramienta, lo que acepta, devuelve y rechaza.
- **El registro de distribución:** una fila por listado (directorio, registro, paquete) con estado, fecha y cómo se actualiza; y cada cliente verificado, con fecha y qué se llamó.
- **El registro de decisiones:** decisiones fechadas que tuvieron opciones reales, cada una con su disparador de reapertura (`/pm:records`).
- **El backlog:** trabajo diferido, cada elemento con el disparador que lo reabre.

## Qué manda, en orden

1. **Una herramienta es una ruta.** Aplica primero `/pm:access-control`: quien llama se resuelve con las tres funciones, el código determinista decide qué puede hacer, y todo lo que una persona escribió y una herramienta devuelve es texto no confiable.
2. **Aplica la configuración del proveedor de inicio de sesión por ambiente** y relee cada ajuste cuando copies a otro ambiente.
3. **Aplica esta skill al servidor y su distribución.**
4. **Deja que la página vigente de cada directorio prevalezca sobre esta skill.** Reléela antes de cada envío y registra la fecha; donde ella y esta skill discrepen, sigue la página y corrige la skill.

## Decide esto primero, en el registro de decisiones

| Decisión | Por defecto | La otra opción y su costo |
|---|---|---|
| ¿Algo responde sin inicio de sesión? | Autentica cada llamada, incluido el handshake inicial | Una superficie anónima gana usuarios sin cuenta pero cuesta un nuevo tipo de llamante (una identidad que solo la plataforma puede avalar), sus propios límites y vigencia, una carga de divulgación y un paquete que lo declare antes de la primera subida (`references/anonymous-surface.md`) |
| ¿Quién puede conectarse? | Un llamante admitido recibe la autorización completa que lleva un token de API nuevo, así que se admite por el permiso que emite ese token, verificado en cada llamada | Un rol comparado por nombre, o un permiso vecino, da acceso de escritura a cualquier rol que gane ese permiso después. Un llamante sin él recibe un rechazo claro, nunca una conexión más reducida |
| ¿Qué nunca debe hacer un agente? | Una lista escrita, sostenida en código y repetida en las instrucciones y el README | Ejemplos: los agentes de un producto de audiencias no pueden preguntar, votar ni borrar; los de un producto de monitoreo no pueden borrar, cambiar la facturación, gestionar tokens ni publicar notas de incidente (`references/tools.md`) |
| ¿Y si el workspace aún no existe? | Rechaza con "organization not found" y un mensaje que pide abrir primero el panel | Registro iniciado por el agente: aprovisiona el workspace en la primera llamada autorizada |
| La ruta | Una sola ruta, elegida una vez | La audiencia del inicio de sesión y ambos documentos de descubrimiento nombran esa dirección exacta |

## Las reglas que cumple todo cambio

- **Las descripciones, los títulos y las instrucciones del servidor son texto de producto, y cada oración es una afirmación.** Los directorios las puntúan y las muestran; los agentes eligen herramientas solo a partir de ellas. Revísalas como código: una oración puede prometer un comportamiento que los handlers no cumplen.
- **Cada argumento tiene una descripción y cada herramienta un esquema de salida; una prueba sostiene ambos contra los handlers reales.**
- **Cada herramienta lleva un título y los hints que exige un directorio** (solo lectura o destructiva, y los demás).
- **La lista de herramientas tiene un presupuesto de tamaño.** Todo cliente la carga en el contexto del modelo; fíjala en una prueba.
- **Registra cada llamada, incluidas las rechazadas, antes de listar el servidor en cualquier parte.** Es la única forma de saber qué clientes y directorios te llaman.
- **Un cliente se considera soportado solo una vez que se registra un camino feliz con él:** fecha, cliente, qué se llamó, por este producto y contra este producto.
- **Actualiza cada paquete y listado publicado después de promover un cambio en la superficie de herramientas.** Un cambio de descripción o de esquema es un cambio de superficie.
- **Publica todo desde la cuenta del dueño.** Verifica con qué cuenta tiene sesión la línea de comandos antes de cualquier listado.

## Las etapas, en orden

1. **Primero las funciones ordinarias.** El servidor y la interfaz REST llaman al mismo módulo, de modo que no pueden discrepar sobre lo que hace una llamada.
2. **Construye una ruta HTTP sin estado con los controles requeridos** (`references/server.md`).
3. **Construye las herramientas con las dos pruebas requeridas** (`references/tools.md`).
4. **Configura el inicio de sesión del endpoint de miembros y luego prueba una autorización real con un cliente real.**
5. **Escribe el contrato de la API, una página pública para desarrolladores fijada al código por una prueba, y el registro de distribución.**
6. **Libera con una revisión independiente de toda la liberación,** descripciones e instrucciones incluidas (`/pm:delegation`, `/pm:quality-launch`).
7. **Publica los listados o el paquete desde producción, después de la promoción y con el visto bueno del dueño** (`references/distribution-and-clients.md`).

## Referencias

| Archivo | Contiene | Úsalo cuando |
|---|---|---|
| `references/anonymous-surface.md` | Quién puede llamarlo, quién puede conectarse, lo que cuesta una superficie anónima | Decides sobre el inicio de sesión, una superficie anónima o quién puede conectarse |
| `references/server.md` | La primera llamada, la ruta y sus errores, límites, el log por llamada, cómo probarlo | Construyes o cambias la ruta, sus límites o su log |
| `references/tools.md` | Nombres, elección de herramientas, descripciones, argumentos, resultados, anotaciones, instrucciones, las dos pruebas | Agregas o cambias cualquier herramienta o las instrucciones |
| `references/distribution-and-clients.md` | Listados, el paquete complementario, clientes verificados, cómo mantener al día los listados | Listas el servidor, liberas un paquete, escribes instrucciones de configuración |
| `references/platform-review.md` | Cómo prepararse para un portal de revisión de plataforma y convivir con él | Envías o cambias un listado en un directorio de plataforma |

Relacionadas: `/pm:access-control`, `/pm:ai-in-product` (agentes dentro del producto), `/pm:legal-privacy` (qué deben divulgar los listados), `/pm:quality-launch`, `/pm:go-to-market`.

## Cómo saber que funcionó

- Un cliente real se conecta al servidor desplegado, inicia sesión, lista las herramientas y llama una como miembro, y las pruebas cubren la verificación de permiso de cada herramienta.
- Cada herramienta tiene un título, hints, descripciones de argumentos y un esquema de salida, sostenidos por una prueba.
- El registro de distribución muestra, para cada listado y cliente, una fecha y qué se llamó.
