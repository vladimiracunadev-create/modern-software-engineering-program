# Contención

[↑ Glosario](../../README.md) · [← Contador de referencias](./contador-de-referencias.md) · [Contenedor →](./contenedor.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md)

## Definición

En el sentido principal del programa, **contención** es la fracción del tiempo que las tareas pasan esperando un cerrojo ([SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md), memoria compartida, locks y condiciones de carrera). El término es ambiguo y otras clases lo usan de otra manera: en [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md) y [SE-P48-C012](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md), *contener* es lograr que un comportamiento no alcance lo que no debería (tiempo, memoria, archivos, entorno, red) o no produzca su efecto dañino. Esta entrada desarrolla sobre todo el primer sentido y señala el segundo para no confundirlos.

## Por qué importa

Un cerrojo demasiado grueso serializa el servicio: aunque haya muchos hilos, trabajan de uno en uno. Medir la contención dice si dividir un cerrojo vale la pena antes de hacerlo, porque dividir multiplica cerrojos y riesgo de interbloqueo.

## Cómo funciona

[SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md) separa dos ideas:

- **Granularidad:** cuánto dato protege un cerrojo. Uno global es fácil de razonar y serializa todo; uno por curso deja avanzar cursos distintos a la vez, pero multiplica los cerrojos y el riesgo de interbloqueo si una operación toca varios.
- **Contención:** la fracción del tiempo que las tareas pasan esperando. Depende de cuántas tareas compiten y de cómo se reparten las claves.

El matiz importante es el reparto: si unos pocos cursos concentran las entregas del cierre de plazo, dividir por curso ayuda menos de lo que sugiere el número de cerrojos, porque casi toda la espera se concentra en tres.

## Ejemplo

El panel de la docente en [SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md) no añade un cerrojo global. Primero separa dos casos: el contador de entregas pasa a una operación atómica de la base (`UPDATE curso SET entregas = entregas + 1`), que no necesita cerrojo en el programa; el cupo de la tarea (leer, comprobar, descontar) se protege con una transacción que bloquea esa fila. Para las rutas que tocan curso y estudiante fija un orden, curso antes que estudiante, verificado por una prueba. Mide cuántas peticiones del cierre caen en los tres cursos más populares y decide no partir más por curso.

## Errores y confusiones comunes

- **Pensar que más cerrojos siempre baja la espera:** con claves concentradas no lo hace.
- **Añadir un cerrojo donde basta una operación atómica de la base.**
- **Dividir sin ordenar los cerrojos**, lo que invita al interbloqueo.
- **Confundirlo con el sentido de seguridad** de [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md)/SE-P48-C012 (contención de un efecto dañino), que no tiene que ver con cerrojos.

## Límites y cuándo no aplica

La contención se mide, no se supone: sin medición del reparto de claves la decisión es una conjetura. Con poca concurrencia o secciones críticas muy cortas, el costo de la espera no justifica un diseño más fino. Y este sentido no cubre la contención en red o en disco, que son otros recursos compartidos con otras causas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P23-C002](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md), [SE-P23-C006](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md), [SE-P23-C007](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alcance](../a/alcance.md), [Cerrojo](./cerrojo.md), [Efecto](../e/efecto.md), [Entorno](../e/entorno.md), [Batería hostil](../b/bateria-hostil.md), [Capacidad](./capacidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P23-C011 — Taller: elegir y aislar un runtime para una carga no confiable](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P32-C002 — Memoria compartida, locks y condiciones de carrera](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.
- [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P48-C012 — Proyecto: harness mínimo gobernado y evaluado](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (22 clases más lo mencionan; las que más):

[SE-P08-C011](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c011-taller-diagnosticar-un-fallo-desconocido/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P03-C002](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md), [SE-P06-C009](../../../classes/part-06-paradigmas-de-programacion/se-p06-c009-programacion-concurrente-y-actores/README.md), [SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md), [SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Slack](../../../casos/exito/slack.md), [Knight Capital](../../../casos/fallo/knight-capital.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — ciclo de respuesta integrado en la gestión de riesgos; autoridad: NIST.
- [NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final) — fases clásicas de la respuesta; autoridad: NIST (edición anterior, útil como referencia histórica).
- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final) — recolección, examen, análisis e informe; autoridad: NIST.
- [RFC 3227: Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227) — orden de volatilidad y custodia; autoridad: IETF (directrices informativas).
- [NIST SP 800-92: Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final) — gestión de registros y sincronización de relojes; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Contador de referencias](./contador-de-referencias.md) · [Contenedor →](./contenedor.md)
