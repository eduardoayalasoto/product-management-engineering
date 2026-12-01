# Ideas y experimentos

Propósito: generar ideas de solución desde varios puntos de vista y luego diseñar experimentos baratos para probarlas. Cubre productos existentes (discovery continuo) y productos nuevos (discovery inicial).
Úsalo cuando: se eligió una oportunidad y necesitas opciones, o existe una idea y necesitas la forma más barata de aprender si funciona.

## 1. Lluvia de ideas

El discovery lo hace un trío: producto, diseño e ingeniería. Las ideas de los tres superan a las ideas de uno solo.

| Paso | Producto existente | Producto nuevo |
|---|---|---|
| Plantear | Confirma producto, objetivo, segmento y resultado deseado. Lee la investigación y el árbol de oportunidades si existen | Confirma concepto, segmento objetivo y lo que los usuarios quieren lograr. El discovery inicial pregunta si el producto debería existir siquiera |
| Idear | Cinco ideas por punto de vista (15 en total) | Cinco ideas específicas de funcionalidad por punto de vista |
| Punto de vista de producto | Valor de negocio, ajuste estratégico, impacto en el cliente | Ajuste al mercado, creación de valor, ventaja competitiva |
| Punto de vista de diseño | Usabilidad, deleite, accesibilidad | Experiencia de primer uso, onboarding, engagement |
| Punto de vista de ingeniería | Posibilidades técnicas, aprovechamiento de datos, soluciones escalables | Novedad técnica, integraciones, capacidades de plataforma |
| Elegir las cinco mejores según | Ajuste al objetivo, impacto en los resultados, factibilidad y esfuerzo, diferenciación | Entrega del valor central (¿resuelve el problema principal?), rapidez para validar, diferenciación |
| Por idea seleccionada | Nombre, una frase, por qué se eligió, supuestos clave por validar | Igual |

Diseño de la salida: secciones por perspectiva (idea, descripción, impacto A/M/B, esfuerzo A/M/B), luego una tabla de las cinco mejores (posición, idea, por qué, victoria rápida o apuesta estratégica) y siguientes pasos. Primero abre el abanico, evalúa después. Si hay investigación adjunta, extrae las conclusiones antes de idear.

## 2. Diseñar experimentos

Principios para ambos modos: mide comportamiento, no opiniones; prueba con responsabilidad (no pongas en riesgo a los usuarios ni al negocio; indica la mitigación de cualquier prueba en producción); busca el máximo aprendizaje validado por unidad de esfuerzo; ordena por aprendizaje por esfuerzo.

### Producto existente

Métodos candidatos: prueba de primer clic o de finalización de tarea sobre un prototipo; funcionalidad simulada (feature stub) o puerta falsa (fake door); spike técnico; prueba A/B en producción con mitigación de riesgos; mago de Oz (una persona detrás de la pantalla); encuesta de comportamiento (lo que la gente hizo, no lo que haría). Para cada experimento completa:

| Campo | Contenido |
|---|---|
| Supuesto | Lo que creemos |
| Experimento | Exactamente lo que haremos |
| Métrica | Lo que se mide |
| Umbral de éxito | El valor esperado si estamos en lo cierto |

### Producto nuevo (pretotipos)

1. Escribe una hipótesis XYZ: "Al menos X% de Y hará Z". X = proporción del mercado que se espera que participe; Y = un grupo objetivo específico; Z = la acción concreta. Agrega una ventana de tiempo S cuando la prueba tenga fecha límite ("en S días"), para que la hipótesis pueda fallar en una fecha.
2. Elige dos o tres pretotipos: página de aterrizaje (registros o clics); video explicativo (engagement); campaña de correo (respuesta y clics); preventa o lista de espera (disposición a pagar); servicio concierge o manual (entregar a mano para probar el valor).
3. Aplica dos reglas. **Algo en juego (skin in the game):** solo el compromiso real de tiempo, dinero o reputación es una señal confiable; el interés es barato. **Primero tus propios datos:** reúne datos de tus propios experimentos; los reportes de mercado y las analogías de otros no describen tu idea.
4. Para cada experimento indica la hipótesis que prueba, el método, la métrica y el umbral de éxito.

Tabla de salida de experimentos: `# | experimento | hipótesis que prueba | método | esfuerzo | calendario`, luego un bloque de detalle por experimento (preparación, criterios de éxito, riesgos, lo que aprenderás).

## Traspasos

Supuestos detrás de las mejores ideas: `references/assumptions.md`. Ordenar frente al backlog: `references/feature-requests.md` y los marcos de puntaje en `/pm:definition`. Dar seguimiento a los experimentos como riesgos: `/pm:risks`.

## Cómo saber que funcionó

- Las ideas vienen de al menos tres puntos de vista y la lista corta explica por qué se eligió cada una.
- Cada experimento nombra un supuesto, una métrica de comportamiento y un umbral definido antes de ejecutarlo.
- Al menos un experimento exige un compromiso del participante, no solo una opinión.
