# Etapas 9 a 11 en detalle: go live, cada release, qué sigue

Propósito: llevar el producto a usuarios reales, correr los releases posteriores y proponer qué construir después.

Úsalo cuando salgas a producción, corras un release o respondas "qué sigue". La puerta de entrada está en `references/stage-front-door.md`.

## 9. Go live

**Produce.** Recursos de producción separados de los de desarrollo: instancia de identidad con sus propias keys, DNS de correo y consentimiento legal activados; una cuenta de pagos real y el archivo de billing aplicado, si hay billing; una base de datos de producción con cada migración aplicada mediante la herramienta sin vincular contra su propia URL de conexión y el ledger leído de vuelta; el entorno de producción del host con secretos generados de nuevo (nunca copiados de desarrollo), definidos solo en la promoción después de que la rama del producto esté fijada a valores de desarrollo; la rama de producción y el dominio propio en el sitio de producción. Cada cambio en el dashboard recibe una captura de pantalla.

**Entra en ella** cuando el dueño diga que el producto está listo para una audiencia real, después de que la puerta de entrada y las páginas legales estén en vivo.

**Terminado cuando.** Consulta "Go-live evidence" en `SKILL.md`; la misma lista es el paso de go-live de `/pm:quality-launch`.

**Hacerlo bien.** La revisión del primer release cubre el producto completo y corre antes de que exista la rama de producción; se proponen auditorías de todo el repositorio. Con el visto bueno del dueño, crear la rama de producción desde el commit aprobado es la promoción, en este orden: aplicar lo pendiente, fijar la rama del producto a valores de desarrollo, crear la rama de producción, definir los valores de producción y desplegar de nuevo, adjuntar el dominio propio. De ahí en adelante la rama del producto nunca construye con los valores de producción; dale valores de desarrollo o un sitio de desarrollo. El CI alojado se propone como un cambio propio.

Una vez que se sostiene el terminado-cuando, propón un monitor de uptime sobre la ruta de salud: a quién se avisa y una página de estado que el dueño haya elegido antes de que exista (pública y enlazada desde el footer, solo miembros, o ninguna). Regístralo con una captura de pantalla. Un deploy de producción que nadie vigila es un deploy caído (`/pm:measure-operate`).

**Parte del dueño.** La zona de dominio y los nameservers (apaga primero la firma de la zona); el proyecto de base de datos de producción; la instancia de identidad de producción, sus propios clientes de inicio de sesión social, el interruptor de consentimiento legal y la cuenta de pagos; cada token que usa el agente, creado y registrado; la herramienta del proveedor con sesión iniciada y luego cerrada; las secret keys del setup creadas y luego eliminadas; los tokens con tiempo limitado revocados después de verificar el resto; y el visto bueno que espera cada paso de producción.

## 10. Cada release posterior

**Produce.** La lista de verificación del release con evidencia, una revisión independiente de todo el rango sin publicar, auditorías propuestas sobre los cambios del release, el visto bueno del dueño, la promoción y las verificaciones posteriores. En cada release las instrucciones del agente reciben una pasada, el estado del plan está al día, la narrativa del release anterior pasa al historial y los briefs de etapas terminadas se mueven con ella.

**Terminado cuando.** Las verificaciones posteriores a la promoción pasan (`/pm:quality-launch`).

## 11. Qué sigue

**Produce.** Una propuesta, no un build. El agente propone la capacidad cuyo disparador se activó (`references/capability-proposals.md`), el dueño dice go y las siguientes fases entran en el plan, cada una con su propio terminado-cuando. Deliberadamente no hay aquí una etapa por defecto: lo que sigue depende del producto.

## Cómo saber que funcionó

- La dirección de producción sirve el commit revisado y cada token está acotado, registrado y, si tenía tiempo limitado, revocado.
- La rama del producto nunca construye con valores de producción después del go-live.
- Después del go-live el plan lista la siguiente capacidad con su disparador en lugar de un build por defecto.
