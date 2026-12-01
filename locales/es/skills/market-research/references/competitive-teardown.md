# Desarmado competitivo: señales, calificación y calibración

Propósito: hacer un análisis profundo y basado en evidencia de dos a cuatro competidores en doce dimensiones y producir una comparación calificada que puedas defender.
Úsalo cuando: antes de una sesión de estrategia o de roadmap, cuando un rival cambia de precio o lanza algo importante, en una revisión trimestral, antes de una presentación de ventas o al entrar a un segmento. Para un panorama más ligero usa `references/competitor-analysis.md`; para monitoreo continuo, `references/competitive-intelligence-watch.md`. Las plantillas de entregables están en `references/teardown-deliverables.md`.

## 1. Flujo de trabajo

1. **Define los competidores:** de dos a cuatro; confirma cuál es el foco principal.
2. **Recopila señales** de al menos tres tipos de fuente por competidor (sección 2). Punto de control antes de calificar: datos de precios, al menos veinte reseñas y un conteo de vacantes abiertas de cada uno.
3. **Califica** cada dimensión para cada competidor y para tu propio producto (sección 3). Punto de control: cada calificación tiene un número y al menos una nota de evidencia que la respalda.
4. **Produce los entregables** (`references/teardown-deliverables.md`).
5. **Arma el plan de acción:** victorias rápidas, mediano plazo, estratégico.
6. **Empaqueta** para quienes deciden.

Usa solo información pública y obtenida legalmente; no uses engaños para sacarles detalles a los rivales ni a su personal.

## 2. Señales por capturar

| Fuente | Qué registrar | Qué te dice |
|---|---|---|
| Sitio web y precios | Niveles y puntos de precio; funcionalidades por nivel; llamado a la acción y mensaje principales; logotipos de clientes y casos de éxito; integraciones; sellos de confianza (certificaciones, declaraciones de cumplimiento) | Posicionamiento, cliente objetivo, empaquetado |
| Reseñas y calificaciones | Elogios (fortalezas que hay que respetar); solicitudes de funcionalidades (brechas que puedes aprovechar); menciones de errores (calidad); quejas de experiencia (fricción que puedes superar) | Satisfacción real, con conteos |
| Vacantes abiertas | Volumen de ingeniería (escalando o consolidando); tecnologías nombradas (stack); proporción de ventas a soporte (guiado por producto o por ventas); roles de datos y aprendizaje (capacidades por venir); roles de cumplimiento (expansión regulatoria) | Dirección en los próximos dos trimestres |
| Presencia en búsquedas | Las 20 consultas orgánicas principales y su intención (informativa, de navegación, comercial); fuerza de los vínculos entrantes; cadencia y temas de publicación; qué páginas posicionan | Estrategia de adquisición |
| Conversación pública | Elogios, quejas y solicitudes recurrentes en foros y canales sociales | Voz del cliente (`references/voice-of-customer.md`) |
| Inteligencia de clientes | Entrevistas de ganados y perdidos, motivos de abandono | Los criterios de decisión que realmente importaron |

Registra cada señal con fecha y tipo de fuente. Cuenta las menciones; "38 reseñas citan una navegación confusa" vale más que "los usuarios la encuentran confusa".

## 3. Rúbrica de calificación: doce dimensiones, de 1 a 5

| # | Dimensión | 1 (débil) | 3 (promedio) | 5 (la mejor de su clase) |
|---|---|---|---|---|
| 1 | Funcionalidades | Solo lo básico, muchas brechas | Cobertura sólida | Integral y única |
| 2 | Precios | Confusos o excesivos | A tarifa de mercado, claros | Transparentes, flexibles, justos |
| 3 | Experiencia | Confusa, mucha fricción | Funcional | Deleitante, fricción mínima |
| 4 | Desempeño | Lento, poco confiable | Aceptable | Rápido, alta disponibilidad |
| 5 | Documentación | Escasa, desactualizada | Decente | Integral, con búsqueda |
| 6 | Soporte | Solo correo, lento | Chat y correo | Las 24 horas, rápido |
| 7 | Integraciones | 0-5 | 6-25 | 26 o más, o un ecosistema profundo |
| 8 | Seguridad | Sin mención | Declara un estándar | Auditada con estándares reconocidos |
| 9 | Escalabilidad | Sin nivel para clientes más grandes | Lista para empresas medianas | Nivel empresarial |
| 10 | Marca | Genérica | Posicionamiento decente | Fuerte, diferenciada |
| 11 | Comunidad | Ninguna | Un foro | Activa, vibrante |
| 12 | Innovación | Sin lanzamientos recientes | Trimestral | Frecuente y significativa |

Fila de ejemplo: Competidor X, experiencia, calificación 2. Evidencia: 38 menciones en reseñas de una navegación confusa; siete pasos antes del primer valor; sin guía de onboarding; tarjeta de pago obligatoria al registrarse. La suma de las doce calificaciones es sobre 60.

**Alternativa compacta** (siete dimensiones, de 1 a 10, ponderaciones por defecto): experiencia 20 %, completitud de funcionalidades 25 %, precio y valor 15 %, integraciones 10 %, soporte y documentación 10 %, desempeño y confiabilidad 10 %, seguridad y cumplimiento 10 %. Rangos: 9-10 excepcional, 7-8 por encima del promedio, 5-6 promedio, 3-4 por debajo, 1-2 deficiente. Calificación ponderada = suma de calificación x ponderación. `scripts/weighted_matrix.py` (ver `references/scripts.md`) la calcula.

**Ajusta las ponderaciones al comprador:** las organizaciones grandes elevan seguridad y soporte y bajan precio; las herramientas para desarrolladores elevan integraciones y funcionalidades y bajan el peso de la experiencia; los productos para pequeños negocios elevan precio y experiencia y bajan seguridad; los sectores regulados elevan la seguridad de forma marcada.

## 4. Calibración y control de sesgos

1. **Ancla** calificando primero tu propio producto.
2. **Varios calificadores:** dos o tres personas califican de forma independiente.
3. **Concilia** cualquier dimensión en la que los calificadores difieran en más de dos puntos, con la evidencia sobre la mesa.
4. **Evidencia para cada calificación;** nada de impresiones.
5. **Evita el efecto halo:** califica cada dimensión por separado, no desde la impresión general.
6. **Incluye las fortalezas del rival;** resiste la tentación de subcalificarlo.
7. **A ciegas cuando sea posible:** juzga las funcionalidades sin saber de quién son.
8. **Contrasta con la voz del cliente:** compara las calificaciones internas con el sentimiento de las reseñas.
9. **Recalibra** cada trimestre conforme cambian las expectativas del mercado.

Lectura por color de un resultado: tercio superior ventaja, tercio medio paridad, tercio inferior brecha.

## Cómo saber que funcionó

- Cada competidor tiene al menos tres tipos de fuente detrás de sus calificaciones, y cada calificación cita evidencia.
- Al menos dos personas calificaron de forma independiente y las diferencias de más de dos puntos se conciliaron.
- Las ponderaciones están declaradas y se ajustan al comprador al que sirve el producto.
