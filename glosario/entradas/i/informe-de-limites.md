# Informe de límites

[↑ Glosario](../../README.md) · [← Informe de entrega](./informe-de-entrega.md) · [Informe y decisión →](./informe-y-decision.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md)

## Definición

Un **informe de límites** es el apartado de un entregable que declara lo que se hizo, lo que no se hizo y lo que ningún validador detecta. Es la definición de trabajo de [SE-P42-C012](../../../classes/part-42-ingenieria-del-caos/se-p42-c012-proyecto-programa-de-caos-de-un-servicio-con-evidencia-y-remediacion/README.md); [SE-P48-C012](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md) lo precisa como la declaración de lo no probado, lo no cubierto y lo no medido. No es una disculpa ni un descargo: es información técnica que permite a quien recibe el trabajo saber hasta dónde puede apoyarse en él.

## Por qué importa

Un resultado sin límites se lee como más general de lo que es. Quien recibe un paquete de experimentos o un informe de un agente decide según lo que cree que cubre. [SE-P48-C012](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md) lo resume así: «un informe sin límites es un anuncio». El informe de límites cambia la decisión del lector de «¿me convence?» a «¿para qué sirve y para qué no?», y de paso protege a quien lo escribe de que se le atribuya una garantía que nunca dio.

## Cómo funciona

El informe tiene un contenido reconocible, que [SE-P48-C012](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md) ilustra con un informe de un agente que debe responder a un comité tres preguntas: qué puede tocar, cómo se detiene y cómo se verifica. Y declara cuatro tipos de límite:

1. **Lo que no se probó:** un adversario adaptativo, un modelo real.
2. **Lo que el confinamiento no cubre:** procesos hijos, red.
3. **Lo que la verificación no ve:** un error que ninguna prueba ejerce, o una prueba que replica el error.
4. **Lo que no se midió:** productividad, costo.

En [SE-P42-C012](../../../classes/part-42-ingenieria-del-caos/se-p42-c012-proyecto-programa-de-caos-de-un-servicio-con-evidencia-y-remediacion/README.md) el informe forma parte de un **paquete** de experimentos junto con el catálogo, y su función es que otra persona pueda entenderlo sin ayuda. La causa de su utilidad es que ningún validador automático detecta lo que *falta*: las pruebas confirman lo que se probó; el informe nombra lo que quedó fuera.

## Ejemplo

Un paquete de experimentos de caos sobre la API de entregas incluye un informe con tres líneas de límites: «los experimentos usaron tiempo virtual y semillas fijas, no producción»; «la dependencia de 8 hilos y el tráfico son construcciones del autor»; «no se probó una falla de red parcial con pérdida de paquetes». Quien lo revisa sabe de inmediato que no puede concluir nada sobre producción ni sobre ese tipo de falla. (Ilustración basada en los límites que las clases declaran para sus propios experimentos.)

## Errores y confusiones comunes

- **El paquete no lo entiende nadie más.** Falta el informe de límites y el catálogo ([SE-P42-C012](../../../classes/part-42-ingenieria-del-caos/se-p42-c012-proyecto-programa-de-caos-de-un-servicio-con-evidencia-y-remediacion/README.md)); corrección: revisión por otra persona sin ayuda del autor.
- **Escribirlo como lista de excusas.** El límite útil dice qué conclusión *no* se puede sacar y por qué.
- **Declarar solo límites obvios.** Los valiosos son los que el lector no adivinaría: qué no ve la verificación, qué no se midió.
- **Dejarlo para el final sin datos.** Se escribe mientras se hace el trabajo, cuando se sabe qué se omitió.

## Límites y cuándo no aplica

Declarar límites no sustituye a hacer el trabajo: un informe honesto de un trabajo débil sigue siendo débil. Y un informe de límites no es exhaustivo: siempre hay límites que el autor ignora. Es una práctica de comunicación, no una garantía de rigor; tiene efecto cuando alguien lo lee, así que conviene colocarlo donde el lector lo vea antes de las conclusiones.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md), [SE-P42-C011](../../../classes/part-42-ingenieria-del-caos/se-p42-c011-taller-ejecutar-un-experimento-de-caos-acotado-con-criterio-de-aborto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contención](../c/contencion.md), [Escalada](../e/escalada.md), [Escenario adverso](../e/escenario-adverso.md), [Especificación del experimento](../e/especificacion-del-experimento.md), [Harness gobernado](../h/harness-gobernado.md), [Huella](../h/huella.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P42-C012 — Proyecto: programa de caos de un servicio con evidencia y remediación](../../../classes/part-42-ingenieria-del-caos/se-p42-c012-proyecto-programa-de-caos-de-un-servicio-con-evidencia-y-remediacion/README.md) — [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md), Ingeniería del caos.
- [SE-P48-C012 — Proyecto: harness mínimo gobernado y evaluado](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P19-C016](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c016-proyecto-aplicacion-web-accesible-y-offline/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Principles of Chaos Engineering](https://principlesofchaos.org/) — método en cuatro pasos y experimentos continuos; autoridad: documento vivo de la comunidad de ingeniería del caos.
- [Netflix: ChAP: Chaos Automation Platform](https://netflixtechblog.com/chap-chaos-automation-platform-53e6d528371f) — programa automatizado con control, experimento e interruptor; autoridad: blog de ingeniería de Netflix.
- [AWS Fault Injection Service: experiment templates](https://docs.aws.amazon.com/fis/latest/userguide/experiment-templates.html) — acciones, objetivos y condiciones de parada de una plantilla; autoridad: documentación de Amazon Web Services.
- [Basiri et al., Chaos Engineering](https://arxiv.org/abs/1702.05843) — principios y enfoque de experimentación; autoridad: IEEE Software 33(3), 2016.
- [Google SRE: Testing for Reliability](https://sre.google/sre-book/testing-reliability/) — repetibilidad de las pruebas; autoridad: libro de ingeniería de confiabilidad de Google.

---

[↑ Glosario](../../README.md) · [← Informe de entrega](./informe-de-entrega.md) · [Informe y decisión →](./informe-y-decision.md)
