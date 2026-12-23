# Identidad

[↑ Glosario](../../README.md) · [← Idempotente](./idempotente.md) · [Identidad de carga de trabajo →](./identidad-de-carga-de-trabajo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Propiedad de ser un objeto concreto, distinta de tener el mismo valor que otro.

Definición de trabajo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md).

## Por qué importa

En [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md), el tema «Nombres, objetos e identidad» importa porque explica por qué un cambio por un nombre se ve por otro.

## Cómo funciona

Según [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

En Python un nombre no es una caja con un valor dentro: es una etiqueta que apunta a un objeto. La sentencia `x = [1, 2]` crea una lista y ata el nombre `x` a ella; `y = x` ata un segundo nombre al mismo objeto, no crea otra lista. Cada objeto tiene una **identidad** (que `id(x)` expone en CPython como un número único mientras el objeto vive), un **tipo** y un **valor**. La asignación nunca copia el valor; solo mueve etiquetas. De ahí que `y.append(3)` se vea desde `x`: hay un único objeto y dos maneras de nombrarlo.

## Ejemplo

Caso medido en la sección «Nombres, objetos e identidad» de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

En Python un nombre no es una caja con un valor dentro: es una etiqueta que apunta a un objeto. La sentencia `x = [1, 2]` crea una lista y ata el nombre `x` a ella; `y = x` ata un segundo nombre al mismo objeto, no crea otra lista. Cada objeto tiene una **identidad** (que `id(x)` expone en CPython como un número único mientras el objeto vive), un **tipo** y un **valor**. La asignación nunca copia el valor; solo mueve etiquetas. De ahí que `y.append(3)` se vea desde `x`: hay un único objeto y dos maneras de nombrarlo.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **`x is 1000` da resultados distintos** — causa: se comparó identidad de enteros. Corrección: `==`; `is` solo con `None` o centinelas. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md)) son: Las definiciones describen el uso en la CLI diagnóstica y en CPython. El modelo de datos del lenguaje deja a la implementación el momento de liberar y la reutilización de inmutables; consúltalo en la documentación enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el consumo de memoria del proceso, no se probó PyPy ni CPython sin bloqueo global y los comportamientos de recolección son los de CPython 3.12. El bloque continúa con `SE-P05-C012`, que usa esta regla de estado compartido para depurar con método y validar en las fronteras.

## Relación con otros conceptos

- **Prerrequisito:** [Valor](../v/valor.md), [Valor](../v/valor.md).
- **Ver también:** [Objeto](../o/objeto.md), [Propiedad](../p/propiedad.md), [Alias](../a/alias.md), [Caché](../c/cache.md), [Centinela](../c/centinela.md), [Contador de referencias](../c/contador-de-referencias.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (159 clases más lo mencionan; las que más):

[SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md), [SE-P02-C003](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md), [SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P23-C010](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md), [SE-P38-C012](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md), [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P34-C003](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: modelo de datos (objetos, valores y tipos)](https://docs.python.org/3/reference/datamodel.html) — identidad, tipo y valor; reutilización de inmutables; liberación dependiente de la implementación; autoridad: Python Software Foundation.
- [Python: módulo gc](https://docs.python.org/3/library/gc.html) — recolector de ciclos, activación y recolección manual; autoridad: Python Software Foundation.
- [Python: módulo weakref](https://docs.python.org/3/library/weakref.html) — referencias débiles y `WeakValueDictionary`; autoridad: Python Software Foundation.
- [Python: módulo copy](https://docs.python.org/3/library/copy.html) — copia superficial y profunda y su tratamiento de ciclos; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de programación](https://docs.python.org/3/faq/programming.html) — alias, argumentos mutables por defecto y listas multiplicadas; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Idempotente](./idempotente.md) · [Identidad de carga de trabajo →](./identidad-de-carga-de-trabajo.md)
