# Mantenimiento

[↑ Glosario](../../README.md) · [← Maniobra inversa de Conway](./maniobra-inversa-de-conway.md) · [Mantenimiento adaptativo →](./mantenimiento-adaptativo.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

El **mantenimiento** es la corrección, adaptación o mejora posterior a la puesta en operación ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)). No es la fase final de un proceso en cascada: [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) insiste en que el mantenimiento reabre decisiones de diseño y pruebas, y que lo que se aprende al operar corrige requisitos. La palabra se aplica también a artefactos que envejecen, como los runbooks ([SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md)).

## Por qué importa

Gran parte de la vida y del costo de un sistema ocurre después del primer despliegue. Tratarlo como un apéndice lleva a diseños difíciles de cambiar y a documentación que miente. [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) presenta el ciclo de vida con bucles que impiden leerlo como cascada: operar enseña, el mantenimiento reabre diseño y pruebas, y el retiro devuelve a la concepción el criterio de no construir y la exportabilidad.

## Cómo funciona

La causa de la necesidad de mantenimiento es que el entorno y los requisitos cambian aunque el código no. Se distinguen tres tipos en la definición del programa: **corrección** (arreglar defectos), **adaptación** (seguir siendo válido ante cambios del entorno) y **mejora** (nueva capacidad o calidad).

[SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) aplica la idea a los runbooks: envejecen cuando cambia el sistema (se renombra un servicio, cambia el comando de despliegue, se mueve la consola). Tres hábitos los mantienen:

- **dueño:** cada runbook tiene un equipo responsable;
- **fecha de verificación:** la última vez que alguien lo *ejecutó*, no la última vez que se editó;
- **ejercicio:** una prueba programada en un entorno seguro, en la que alguien ajeno al autor sigue el runbook.

Cada incidente real se convierte en una revisión: si el runbook faltó, se corrige. Automatizar pasos seguros (comprobar el estado, recopilar datos) reduce errores humanos; automatizar pasos destructivos exige más cuidado porque amplifica un error de significado.

## Ejemplo

Un runbook dice «reinicia el servicio `entregas-api`»; seis meses después el servicio se renombró. La verificación periódica por alguien ajeno al autor detecta que el comando ya no existe antes de que haga falta en un incidente.

## Errores y confusiones comunes

- **Runbook con «revisa los servicios».** Causa: pasos sin comando ni salida esperada; corrección: un paso por acción, con comando y resultado esperado ([SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md)).
- **La guardia es siempre la misma persona.** Causa: equipo pequeño o ausencias sin plan; corrección: calcular la carga y ampliar la rotación o reducir el alcance ([SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md)).
- **Dar por terminado el proyecto al entregar.** Ignora los bucles del ciclo de vida ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)).

## Límites y cuándo no aplica

No todo cambio es mantenimiento: construir una capacidad nueva de gran tamaño es desarrollo. Un sistema sin dueño no puede mantenerse; [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) lo vincula a decidir también el retiro. Y los hábitos de [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) son prácticas del curso para runbooks, no una norma sobre cualquier artefacto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C001](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md), [SE-P00-C002](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](../e/efecto.md), [Enlace](../e/enlace.md), [Expresión](../e/expresion.md), [Mutabilidad](./mutabilidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C003 — Ciclo de vida completo y responsabilidades profesionales](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C002 — Control de flujo y decisiones](../../../classes/part-05-fundamentos-de-programacion/se-p05-c002-control-de-flujo-y-decisiones/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C003 — Iteración, recursión y recorridos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c003-iteracion-recursion-y-recorridos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C004 — Funciones, parámetros, retorno y alcance](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C005 — Errores, excepciones y resultados explícitos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C007 — Entrada, salida y serialización](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C008 — Módulos, interfaces y separación de responsabilidades](../../../classes/part-05-fundamentos-de-programacion/se-p05-c008-modulos-interfaces-y-separacion-de-responsabilidades/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C009 — Pruebas tempranas y diseño por ejemplos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](../../../classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C017 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c017-proyecto-herramienta-de-linea-de-comandos-probada/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md) — [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md), Sistemas críticos, tiempo real y normas de seguridad.
- [SE-P41-C007 — Runbooks, on-call y escalamiento](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (82 clases más lo mencionan; las que más):

[SE-P43-C001](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c001-mantenimiento-correctivo-adaptativo-y-perfectivo/README.md), [SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md), [SE-P11-C002](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md), [SE-P34-C011](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c011-sla-por-nivel-soporte-y-operacion-del-producto/README.md), [SE-P17-C001](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c001-documentacion-orientada-a-tareas-y-audiencias/README.md), [SE-P35-C010](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md), [SE-P41-C016](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c016-proyecto-operacion-observable-y-recuperable/README.md), [SE-P44-C009](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md).

**Aparece en los casos de estudio:** [Stripe](../../../casos/exito/stripe.md), [Discord](../../../casos/exito/discord.md), [Cloudflare](../../../casos/exito/cloudflare.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md), [Therac-25](../../../casos/fallo/therac-25.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga y tamaño de la guardia; autoridad: libro de ingeniería de confiabilidad de Google.
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) — medir y mejorar la guardia; autoridad: Google, SRE Workbook.
- [PagerDuty Incident Response](https://response.pagerduty.com/) — procesos públicos de guardia y respuesta; autoridad: documentación pública de PagerDuty.
- [Google SRE: Practical Alerting](https://sre.google/sre-book/practical-alerting/) — alertas con acción clara; autoridad: libro de ingeniería de confiabilidad de Google.
- [Python: datetime](https://docs.python.org/3/library/datetime.html) — fechas usadas por el verificador; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Maniobra inversa de Conway](./maniobra-inversa-de-conway.md) · [Mantenimiento adaptativo →](./mantenimiento-adaptativo.md)
