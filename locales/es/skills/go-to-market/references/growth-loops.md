# Loops de crecimiento y estrategia de crecimiento

Diseña loops de crecimiento (flywheels) que acumulen adquisición a través del propio producto y luego combínalos con motions de go-to-market en un plan de crecimiento a 90 días.

Úsalo cuando: diseñes mecanismos de crecimiento, construyas tracción por referidos o viral, reduzcas la dependencia de la adquisición pagada, analices el crecimiento de un competidor o reinicies un crecimiento estancado.

## Cinco tipos de loop

| Loop | Mecanismo | Ilustración | Fortaleza | Desafío |
|---|---|---|---|---|
| Viral | Los usuarios crean contenido en el producto, lo comparten fuera, nuevos usuarios lo descubren y se registran | Un archivo de diseño o un video grabado compartido por enlace | Exponencial si el resultado es inherentemente compartible | Requiere un resultado compartible y una razón para compartir |
| De uso | El usuario crea, comparte su creación, otros la consumen y se vuelven usuarios activos | Notas, artículos o plantillas públicos | Crecimiento ligado al uso y a los efectos de red | La fricción de creación debe ser muy baja |
| De colaboración | El usuario crea, invita a colegas a co-crear, los colegas ven el valor | Documentos compartidos, proyectos de equipo, canales | Penetración profunda dentro de las organizaciones; alta retención | Encaja mejor con productos de equipo |
| Generado por usuarios | El usuario descubre contenido de otros, crea contenido similar, lo comparte, otros lo descubren | Feeds de video corto o tableros de pines | Flywheel de contenido y efectos de red | Requiere una masa crítica de contenido de calidad |
| De referidos | El usuario refiere, el referido se une, el referidor recibe una recompensa, comparte más | Créditos por registro, créditos de viaje | Paga directamente por la adquisición; el retorno es fácil de medir | La recompensa no debe erosionar la economía unitaria |

## Procedimiento

1. **Define el valor del producto.** La acción principal del usuario, el valor creado por acción, los efectos de red presentes, los puntos de fricción.
2. **Evalúa el ajuste del loop.** Tipo de producto (colaborativo, de contenido, utilitario), hábitos de compartir de los usuarios, efectos de red existentes, base de usuarios actual y engagement. Ordena los cinco.
3. **Diseña la mecánica.** El disparador que inicia el compartir o invitar; el incentivo (intrínseco o extrínseco); la facilidad para compartir; la conversión de invitación a activación; las repeticiones por usuario.
4. **Estima el coeficiente del loop.** Mide o estima: invitaciones o envíos por usuario por ciclo, conversión de invitaciones a usuarios nuevos, usuarios nuevos netos por ciclo, tiempo por ciclo. Coeficiente = invitaciones por usuario x conversión; por encima de 1 se acumula por sí solo. Usa valores observados cuando sea posible y etiqueta las estimaciones como supuestos.
5. **Construye la primera prueba.** Empieza con el loop más natural para el producto. Indica qué paso podría romperse, qué medir y cómo el resultado cambia la siguiente iteración.

## Flujo de trabajo de la estrategia de crecimiento

1. Entiende el contexto: producto y usuarios; cantidad de usuarios, tasa de crecimiento, canales; qué funciona y qué no; cómo se relacionan los ingresos con el crecimiento de usuarios; equipo y presupuesto.
2. Evalúa los loops (arriba) y los motions (`references/gtm-motions.md`): para cada uno, ajuste, costo de adquisición esperado, tiempo a resultados, herramientas.
3. Produce la estrategia:

```
## Estrategia de crecimiento: [producto]
Estado actual: [usuarios, tasa de crecimiento, canales]   Meta: [objetivo]
### Loops recomendados   Loop | Mecanismo | Ajuste | Impacto | Esfuerzo | Prioridad
### Loop principal       Cómo funciona | Requisitos | Métricas clave | Plan de implementación
### Loop secundario      mismo formato
### Mezcla de motions    Motion | Inversión | Retorno esperado | Plazo | Herramientas
### Experimentos         # | Experimento | Qué prueba | Esfuerzo | Aprendizaje esperado
### Métricas             North star; salud del loop; costo de adquisición por canal; meta de recuperación
### Plan a 90 días       Mes 1 experimentos; mes 2 escalar lo que funciona y cortar el resto; mes 3 optimizar y sistematizar
```

## Reglas generales

- Los loops se acumulan; las tácticas no. Prioriza los loops sobre las campañas aisladas.
- Domina un loop antes de agregar otro; superpónlos solo cuando estén a escala.
- Los loops virales se acumulan más rápido pero tardan en construirse; los loops de colaboración dan la mayor retención y el mayor valor de vida del cliente.
- No todo loop encaja con todo producto; una herramienta de analítica de negocio de nicho no se volverá viral en un feed de video para consumidores.
- El costo de adquisición debe mantenerse por debajo de un tercio del valor de vida del cliente; señala las proyecciones que lo excedan.
- El presupuesto sigue al aprendizaje: primero experimentos pequeños, luego escalar. Revisa la salud del loop cada semana mientras optimizas.
- Ofrece seguimientos: una campaña de lanzamiento, contenido para inbound, métricas de salud del loop (`/pm:analytics`), el diseño de un programa de referidos.

## Cómo saber que funcionó

- El loop elegido indica quién actúa, qué produce la acción y cómo eso trae al siguiente usuario.
- El coeficiente se calcula a partir de insumos declarados, con los valores medidos y los supuestos etiquetados.
- La primera prueba mide el paso con más probabilidad de romperse y tiene una decisión asociada.
