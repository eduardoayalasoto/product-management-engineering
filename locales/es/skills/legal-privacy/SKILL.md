---
name: legal-privacy
description: "Úsala cuando un producto necesita un aviso de privacidad, términos de servicio, declaraciones de cookies o de datos, consentimiento al registrarse o una puerta de entrada pública, o cuando cualquiera de estos debe contrastarse con lo que el producto realmente hace. Redacta las páginas a partir de un inventario de lo que el producto recopila, almacena y envía, las amarra a una prueba que falla cuando divergen y enumera los datos y aprobaciones que solo el dueño o un abogado pueden dar. Es una ayuda de redacción y consistencia, no asesoría legal."
---

# Páginas legales y de privacidad

**Esta skill es una ayuda de redacción y consistencia. No es asesoría legal.** Mantiene el texto legal fiel a lo que hace el producto; el dueño, con un abogado calificado, decide qué dicen las páginas, qué ley aplica y si son adecuadas. Nunca presentes la salida como legalmente suficiente.

**Redacta las páginas legales a partir de lo que el producto recopila, almacena y envía.** Una suposición con aplomo puede prometer un borrado que nada ejecuta. Construye las páginas junto con el producto, con una prueba que falle cuando diverjan. El dueño aporta los datos que solo él tiene y aprueba el texto.

## Cuándo aplica

- **Escribe las páginas antes de pedirle algo al primer desconocido:** un registro, una dirección de correo, un pago. Llegan junto con la puerta de entrada pública; hasta entonces la dirección del despliegue no se comparte con nadie. Antes de eso, un marcador de posición detrás de cada enlace legal dice que el texto llega antes del lanzamiento y no contiene ninguna frase de política, de modo que no promete nada que el producto deba cumplir.
- **Cambia la página en el mismo cambio que altera lo que describe:** proveedores, etiquetas de analítica, cookies, tareas de retención, modelos que leen lo que la gente escribe. Nunca antes, nunca después.
- **Contrasta las páginas con el producto al salir a producción** (`/pm:quality-launch`) y en la revisión de diseño, donde las páginas se leen como intención documentada.

## Qué manda

1. **Cada frase coincide con lo que el producto hace hoy.** Cada afirmación se rastrea a una tabla, una cookie, un script o una llamada a un proveedor. Nada describe una etiqueta, tarea o funcionalidad por venir; una herramienta se nombra en la política solo en el cambio que la agrega.
2. **Redacta a partir de un inventario, no de una plantilla.** `references/inventory.md` enumera dónde buscar: configuración y llamadas salientes, los orígenes permitidos de la política de seguridad de la página, las tablas con datos personales y el propósito de cada columna, el almacenamiento del navegador tras cada página pública, las tareas programadas de borrado y lo que la gente escribe a cualquier asistente integrado.
3. **Cuando otro producto de la misma empresa tiene páginas legales, parte de ellas.** Conserva el texto base de la empresa (responsable, derechos, autoridad de supervisión, ley aplicable, cuentas, uso aceptable, pago, responsabilidad) y reescribe todo lo relativo al tratamiento a partir del inventario de este producto.
4. **Una prueba amarra las páginas al producto.** La lista de proveedores de la política vive en el código junto a las páginas, y la prueba falla cuando el producto alcanza a un proveedor que la lista omite, o cuando sale a producción un área que las páginas llaman no construida.
5. **Vende solo lo que corre.** Una sola lista de lanzamiento alimenta la tabla de planes, los términos, la política y el pie de página. Marca las capacidades no construidas como «Próximamente», prueba ambos estados de la bandera y mantén apagada la facturación de producción mientras cualquier capacidad vendida no esté construida.
6. **Ninguna página promete un borrado que ninguna tarea ejecuta.** Un periodo de retención en la página necesita la tarea que lo hace cumplir (idempotente, sin disparador público). Mientras tanto, la brecha va al backlog y la página no promete nada.
7. **Solo cookies esenciales, salvo que el visitante acepte las demás** (`references/consent-and-cookies.md`).
8. **Exige consentimiento expreso al registrarse.** Una cuenta nueva acepta términos y política antes de existir, usando el ajuste propio del proveedor de identidad donde lo haya, activado por el dueño. Cada página lleva su fecha de última actualización.
9. **Publica una dirección de contacto solo cuando el buzón exista.** Una dirección que rebota es peor que ninguna. Las reglas sobre una dirección de correo, un número de teléfono y una dirección geográfica accesibles dependen de dónde esté establecido el operador y de quiénes sean los clientes; pregunta a un abogado. Luego el buzón existe, y cualquier número exigido contesta, antes de compartir la puerta de entrada.
10. **Las páginas son públicas y no leen ninguna sesión.** Se renderizan igual para todos, y cada página, incluido el registro, enlaza a ellas en su pie. Donde cada página tenga su propia copia del pie, una prueba sujeta cada copia a un único pie canónico y cada enlace legal abre su página desde cada página (`/pm:ui-design`, chrome compartido).

## Lo que hace el dueño a mano

El agente redacta, inventaría, escribe la prueba y conecta los enlaces. Pide al dueño cada uno de estos por nombre (`references/owner-facts.md`): la identidad legal y las direcciones del responsable; un correo que funcione y cualquier teléfono exigido; la cuenta, la región de almacenamiento y el acuerdo de tratamiento de cada proveedor; dónde se ofrece el producto, la ley aplicable y la autoridad de supervisión; cuánto tiempo se conserva cada tipo de dato; el ajuste de consentimiento del proveedor de identidad; y la lectura y aprobación del texto completo con un abogado. Ninguna dirección que se le dé a un desconocido sirve el texto antes de esa aprobación.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/inventory.md` | construyes o auditas la lista de lo que el producto recopila, almacena y envía |
| `references/consent-and-cookies.md` | agregas una cookie, etiqueta o herramienta de analítica; diseñas el banner y el consentimiento de registro |
| `references/owner-facts.md` | reúnes los datos y aprobaciones que solo el dueño o un abogado pueden dar, y los registras |

Relacionadas: `/pm:analytics` (medición sin cookies y qué cambia cuando llega una cookie), `/pm:app-lifecycle` (dónde se ubica la puerta de entrada), `/pm:access-control` (qué se guarda sobre las personas), `/pm:quality-launch` (verificación de salida a producción), `/pm:ui-design` (qué puede afirmar una pantalla).

## Cómo saber que funcionó

- La prueba amarrada falla cuando el producto alcanza a un proveedor que la política no nombra, y pasa después de actualizar la política en el mismo cambio.
- Cada visita a una página pública deja solo cookies esenciales y ningún identificador almacenado en el navegador antes del consentimiento.
- El registro exige aceptar primero términos y política, y el dueño (con un abogado) aprobó el texto usando sus propios datos.
