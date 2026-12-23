# SE-P19-C014 — Web Components, microfrontends y límites

[← SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C014.html) · [SE-P19-C015 — Taller: construir un flujo web resiliente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c015-taller-construir-un-flujo-web-resiliente/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que decidas con números si una interfaz debe partirse en piezas que construyen y despliegan equipos distintos, y con qué técnica. Debes poder explicar qué aísla y qué no aísla un elemento personalizado con Shadow DOM, estimar el costo en bytes y en combinaciones de versiones de componer varias aplicaciones en una página, y diseñar la composición para que el fallo de una pieza no deje la página en blanco. También debes poder decir cuándo **no** conviene partir la interfaz.

**Por qué aparece aquí.** `SE-P19-C004` modeló el estado y los componentes de una sola aplicación, y `SE-P19-C008` explicó qué aísla el navegador entre orígenes y qué no. Esta clase pregunta qué ocurre cuando varios equipos entregan partes de la misma pantalla, y se coloca antes del taller `SE-P19-C015` porque el taller compone un flujo con piezas que pueden fallar: el aislamiento de fallos que aquí se mide es parte de lo que el taller exige comprobar.

**Error conceptual que debe corregir.** Creer que partir el frontend en microfrontends o en componentes aislados elimina el acoplamiento. Cambia su forma: del código compartido a los contratos, las versiones y las dependencias comunes, que ahora hay que coordinar entre equipos y que fallan en ejecución, no al compilar.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos nombres de clase se repiten entre seis equipos que escriben CSS sin coordinarse y cuántos bytes pesa la primera carga si cada pieza lleva sus dependencias; después mides los dos casos; contrastas con el costo de las combinaciones de versiones; y comparas dos composiciones ante el fallo de una pieza. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `microfrontends-log.md` con la tabla de nombres repetidos por técnica de aislamiento, los kilobytes de cuatro composiciones, el número de combinaciones de versiones y de casos para cubrir pares, la comparación de dos composiciones ante fallos y una decisión escrita: para tu propio producto, ¿partirías la interfaz? ¿con qué técnica y por qué?

**Límite de la conclusión.** Los experimentos son un **modelo con supuestos del autor**: seis equipos, un vocabulario de 20 nombres de clase con popularidad decreciente, cinco dependencias de 45, 12, 80, 25 y 30 KB y 60 KB propios por equipo, tres versiones vivas por equipo, remotos con 0,5 % de fallo y 1 % de respuestas lentas. No se midió Module Federation ni ningún navegador, y ningún porcentaje describe un producto real. Muestran un mecanismo y cómo crece un costo, no su valor en tu organización.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [MDN: Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) | Presenta los elementos personalizados, el Shadow DOM y las plantillas como tres tecnologías que se combinan. | No dice cuándo conviene usarlos frente a un marco. |
| [MDN: Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) | Explica que el árbol de sombra encapsula estilos y marcado, y que ciertos eventos y propiedades heredadas lo atraviesan. | No mide el costo de rendimiento de usarlo a gran escala. |
| [HTML Standard: custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html) | Define el registro de elementos personalizados, su ciclo de vida y los elementos asociados a formularios. | No explica cómo organizar equipos alrededor de ellos. |
| [Micro Frontends (Martin Fowler)](https://martinfowler.com/articles/micro-frontends.html) | Describe la idea, las formas de composición y los costos de coordinación de los microfrontends. | No ofrece cifras de costo que valgan para otro producto. |
| [micro-frontends.org](https://micro-frontends.org/) | Resume el enfoque de equipos verticales y sus principios de aislamiento. | No compara técnicas con mediciones. |
| [Module Federation](https://module-federation.io/) | Documenta cómo un contenedor carga módulos de otras compilaciones en ejecución y comparte dependencias. | No garantiza que las versiones compartidas sean compatibles. |
| [NIST: pruebas combinatorias automatizadas](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software) | Presenta las pruebas combinatorias por pares (y de mayor orden) como forma de reducir el número de casos. | No dice qué fracción de los defectos de tu sistema es de interacción de dos factores. |
| [MDN: iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe) | Describe el marco incrustado como un contexto de navegación separado, con sus atributos de aislamiento. | No cuantifica el costo de varios marcos en una página. |

## Antes de empezar

Recupera `SE-P19-C004` (de dónde viene el estado) y `SE-P19-C008` (qué impide el navegador entre orígenes). La pregunta activa es: **si seis equipos entregan una pieza cada uno de la misma pantalla, ¿qué se rompe primero: los estilos, el tamaño, las versiones o la disponibilidad?**

## Prerrequisitos

- Haber completado `SE-P19-C004` y `SE-P19-C008`, o poder explicar qué es un componente con estado y qué es el aislamiento entre orígenes.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `itertools`, `math`, `statistics`).
- Saber qué es un selector de clase en CSS y la herencia de propiedades.
- Haber visto una dependencia compartida entre dos paquetes (por ejemplo, la misma biblioteca de interfaz en dos módulos).

## Problema auténtico

Seis equipos entregan la página de una tienda: catálogo, carrito, búsqueda, perfil, ayuda y cabecera. Cada uno escribe su CSS y publica cuando quiere. El lunes, el botón del carrito sale del color del catálogo porque ambos llamaron `btn` a su clase. El martes, la página pesa tres veces más que antes porque cada equipo empaquetó su propia copia del marco y de la biblioteca de interfaz. El miércoles, un despliegue de la búsqueda con una versión nueva de la biblioteca compartida rompe el carrito. El jueves, la caída del servicio de ayuda deja la pantalla entera en blanco. Ninguno de los cuatro fallos está en el código de un equipo: están en la manera de componer.

## Objetivos observables

Al terminar podrás:

1. explicar qué aíslan un elemento personalizado y su Shadow DOM, y qué cruza el límite (herencia, variables CSS, eventos);
2. medir con un modelo cuántos nombres de clase se repiten entre equipos y cuál es el efecto de un prefijo, un hash o un árbol de sombra;
3. estimar los kilobytes de la primera carga de cuatro composiciones y decir qué decisión los multiplica por tres;
4. calcular cuántas combinaciones de versiones pueden coincidir en producción y cuántos casos cubren todos los pares;
5. comparar una composición con dependencia dura y otra con límite de error y plazo, y declarar qué se gana y qué se pierde;
6. decidir por escrito cuándo **no** partir la interfaz.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Pantalla»; luego «Elementos personalizados» y «Composición de equipos»; luego «Shadow DOM: estilos y marcado», «Bytes y dependencias compartidas», «Aislamiento de fallos» y «Versiones vivas a la vez»; luego «Decisión: partir o no» y «Pruebas de pares».](../../../site/assets/figures/mermaid-55ca1e6009.svg)

El mapa se lee de la pantalla a la decisión: se puede partir por elementos (tecnología del navegador) y por equipos (organización); lo primero decide el aislamiento de estilos y de marcado, lo segundo decide bytes, versiones y fallos. No es una jerarquía: se puede usar lo primero sin lo segundo y al revés.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Elementos personalizados y Shadow DOM | Aíslan estilos y marcado, pero no todo | Nombres repetidos por técnica |
| Composición de microfrontends | Cada forma reparte distinto el costo entre equipos y usuarios | Kilobytes de cuatro composiciones |
| Dependencias compartidas y versiones | Compartir ahorra bytes y exige acuerdos | Combinaciones y casos por pares |
| Aislamiento de fallos | Una pieza caída no debería vaciar la página | Cargas completas, degradadas y en blanco |
| Cuándo no partir | La coordinación cuesta más que el beneficio en equipos pequeños | Decisión escrita con criterios |

## Conceptos y decisiones

### 1. Elementos personalizados: una etiqueta propia con ciclo de vida

Un **elemento personalizado** es una etiqueta nueva (`<carrito-resumen>`) registrada con un nombre que contiene un guion y asociada a una clase JavaScript. El navegador llama a esa clase cuando el elemento se crea, se inserta, se quita o cambia un atributo, y por eso funciona con cualquier marco o sin ninguno. El HTML Standard define este registro y su ciclo de vida, y también los elementos personalizados asociados a formularios, que participan en el envío y la validación como un campo nativo. La decisión de diseño es qué parte es atributo (datos simples, observables por el navegador), qué parte es propiedad (objetos) y qué parte es evento (lo que el elemento comunica hacia fuera).

### 2. Shadow DOM: qué aísla y qué no

El **Shadow DOM** da a un elemento un árbol de marcado propio con sus estilos. Las reglas de la página no entran en el árbol y las reglas del árbol no salen: dos equipos pueden llamar `btn` a su clase sin mezclarse. Pero el aislamiento no es total y conviene saber dónde se filtra:

- las **propiedades heredadas** (la fuente, el color del texto, la dirección) atraviesan el límite: el componente hereda lo que su contenedor declara;
- las **variables CSS** (`--color-marca`) también lo atraviesan y son el canal previsto para personalizar el aspecto desde fuera;
- los **eventos** compuestos (`composed: true`) salen del árbol, pero su objetivo se **reajusta** al anfitrión: quien los escucha fuera no ve el elemento interno;
- las **ranuras** (`<slot>`) permiten que el contenido de la página aparezca dentro del componente sin copiarlo: el marcado sigue perteneciendo a la página, y los estilos de la página siguen aplicándose a él;
- la **accesibilidad** depende de que el árbol de accesibilidad combine ambos árboles: una etiqueta (`label`) de la página no apunta a un campo dentro de una sombra por identificador, y las referencias ARIA por identificador no cruzan el límite; por eso los componentes de formulario deben exponer su nombre accesible con los mecanismos para elementos personalizados.

### 3. Plantillas y ranuras: contenido reutilizable

Una plantilla (`<template>`) es marcado inerte que se clona cuando se necesita; junto con las ranuras, permite que un componente defina su estructura y la página aporte los fragmentos. El mecanismo evita duplicar marcado, y su límite es la dependencia: si la página cambia el contenido que va en la ranura, el componente debe seguir funcionando con cualquiera.

### 4. Formas de componer microfrontends

Un **microfrontend** es una parte de la interfaz que un equipo construye, prueba y despliega por su cuenta. Fowler y micro-frontends.org describen las formas de componerlos, y cada una reparte distinto el costo:

- **en tiempo de compilación:** cada equipo publica un paquete y una aplicación contenedora los reúne en una sola compilación; es lo más simple y los bytes se comparten, pero el despliegue vuelve a ser uno solo y se pierde la independencia;
- **en tiempo de ejecución con módulos:** un contenedor carga, al abrir la página, módulos de otras compilaciones (la técnica de Module Federation); cada equipo despliega solo y el contenedor decide qué dependencias se comparten y cuáles no;
- **en el servidor:** el servidor ensambla fragmentos de HTML de cada equipo antes de responder; el navegador recibe una página, y el fallo de un fragmento se decide en el servidor;
- **con marcos incrustados (`iframe`):** cada pieza es un contexto de navegación separado, con el mayor aislamiento (estilos, scripts, almacenamiento por origen) y el mayor costo: una copia de todo, la comunicación solo por mensajes y problemas de altura, foco y navegación.

Ninguna es la correcta: la elección depende de cuánta independencia se necesita y cuánto de ella se paga en bytes y coordinación.

### 5. Compartir dependencias y el sesgo de versiones

Si cada pieza empaqueta su marco, la página lo descarga seis veces; si las piezas lo comparten, se descarga una, pero todas deben aceptar **la misma versión** (o una compatible) y quien actualice el marco primero puede romper al resto. Esa elección convierte un problema de bytes en un problema de **versiones vivas a la vez**: como cada equipo despliega por su cuenta, en producción conviven la versión nueva de una pieza con la antigua de otra durante horas o días. El número de combinaciones posibles crece como las versiones elevadas al número de equipos.

### 6. Contratos entre equipos, enrutamiento y estado compartido

Lo que une las piezas es un **contrato**: los atributos y eventos de cada elemento, los mensajes entre marcos, las variables CSS, la forma de la sesión. Un contrato se versiona como una API (clase `SE-P20-C013`). El **enrutamiento** exige decidir quién posee la URL: el contenedor suele resolver la ruta de primer nivel y delega el resto. El **estado compartido** (sesión, carrito) debería viajar por el contrato (eventos, un almacén pequeño y declarado), no por variables globales que cualquier pieza modifica.

### 7. Aislamiento de fallos

Una página compuesta tiene tantas dependencias de disponibilidad como piezas. Con **dependencia dura**, si una pieza falla, la página no se completa. Con un **límite de error y un plazo**, el contenedor sustituye una pieza que falla o tarda más de un plazo por un marcador y sigue: la página sale **degradada**, no en blanco. Esto exige decidir de antemano qué es esencial y qué es prescindible.

### 8. Cuándo no partir

Partir la interfaz cuesta coordinación permanente: contratos, versiones compartidas, pruebas de integración, observabilidad entre piezas. Con un equipo pequeño, un producto que cambia como un todo o un diseño muy acoplado, esos costos superan los beneficios; un monolito modular bien organizado ofrece la mayor parte de la independencia lógica sin los costos de ejecución. La razón legítima para partir es una restricción de organización (equipos que no pueden coordinar sus lanzamientos) y no una moda.

### Nombres de clase repetidos

En el modelo, seis equipos eligen 25 nombres de clase cada uno de un vocabulario de 20 palabras comunes (`btn`, `card`, `title`, `header`…) con popularidad decreciente, como ocurre en la práctica. Se generaron 200 páginas por técnica. Con **CSS global sin prefijo** se repiten en promedio **16,7 nombres** entre equipos por página; con una **convención de prefijo por equipo**, con **módulos CSS con hash** y con **Shadow DOM**, **0**.

![Barras con los nombres de clase repetidos entre seis equipos por página: 16,7 con CSS global y 0 con prefijo, con módulos CSS con hash y con Shadow DOM.](../../../content/part-19/figures/se-p19-c014-nombres-de-clase-repetidos.svg)

**Cómo leer la figura.** Cada barra es una técnica de nombres y su longitud, el promedio de nombres de clase que dos o más equipos eligieron en la misma página. Un nombre repetido mezcla las reglas de dos equipos sobre el mismo elemento. Un prefijo y un hash vuelven los nombres distintos; Shadow DOM separa los estilos aunque los nombres coincidan. **Dónde deja de valer:** el vocabulario de 20 palabras, 25 nombres por equipo y la popularidad decreciente son supuestos del autor; Shadow DOM sigue dejando pasar la herencia y las variables CSS, de modo que el aislamiento no es una garantía de que el aspecto no se contamine.

### Kilobytes de la primera carga

Se estimó, con dependencias de 45 (marco), 12 (enrutador), 80 (biblioteca de interfaz), 25 (fechas) y 30 KB (utilidades) comprimidos y 60 KB propios por equipo, la primera carga de una página con seis piezas. Un **monolito** en un solo paquete y una **federación con dependencias compartidas (singleton)** pesan **552 KB**; una **federación sin compartir** y **un iframe por equipo** pesan **1 512 KB**.

```python
compartidas = 45 + 12 + 80 + 25 + 30          # 192 KB
con_compartir = compartidas + 6 * 60           # 552 KB
sin_compartir = 6 * (compartidas + 60)         # 1 512 KB
```

![Barras con los kilobytes de la primera carga de seis microfrontends: 552 en el monolito y en la federación con dependencias compartidas, y 1 512 sin compartir o con un iframe por equipo.](../../../content/part-19/figures/se-p19-c014-kb-de-la-primera-carga.svg)

**Cómo leer la figura.** Cada barra es una composición y su longitud, los kilobytes comprimidos que se descargan la primera vez. La diferencia (960 KB) son cinco copias de las cinco dependencias que se descargan de más. Compartir las dependencias exige una versión que todos acepten. **Dónde deja de valer:** los tamaños son supuestos; con la caché del navegador, las copias idénticas servidas desde la misma dirección se descargan una vez, y los iframes de orígenes distintos no comparten caché de la misma forma en navegadores que particionan la caché por sitio.

### Combinaciones de versiones

Cada equipo despliega por su cuenta y quedan **tres versiones vivas** de cada pieza. Con seis equipos, pueden coincidir **729 combinaciones** (3⁶). Probarlas todas no escala; un algoritmo voraz que elige, entre 120 candidatos por paso, el caso que cubre más pares sin cubrir encontró **15 casos** que cubren todos los pares de versiones entre dos equipos cualesquiera.

![Barras con las combinaciones de versiones que pueden coincidir en producción, 729, y los casos que cubren todos los pares, 15.](../../../content/part-19/figures/se-p19-c014-combinaciones-de-versiones.svg)

**Cómo leer la figura.** La barra larga son todas las combinaciones de seis equipos con tres versiones; la corta, los casos necesarios para que cada par de versiones de dos equipos aparezca al menos una vez. La reducción es posible porque la mayoría de los defectos de interacción dependen de dos factores. **Dónde deja de valer:** los defectos que exigen tres o más piezas a la vez quedan sin cubrir; el voraz no garantiza el mínimo de casos (el número es del algoritmo y la muestra usados); y las tres versiones vivas son un supuesto.

### Cargas completas, degradadas y en blanco

Se simularon 100 000 cargas de una página con seis remotos, cada uno con **0,5 % de fallo** y una latencia lognormal con mediana de 150 ms y **1 % de respuestas lentas** (2 500 ms más). Con **dependencia dura**, el **97,07 %** sale completa y el **2,93 %** en blanco; el percentil 95 del tiempo es **2 587 ms**. Con **límite de error y plazo de 800 ms**, el **91,29 %** sale completa, el **8,71 %** degradada y **ninguna** en blanco; el percentil 95 es **800 ms**.

![Barras agrupadas con el porcentaje de cargas completas, degradadas y en blanco con dependencia dura y con límite de error y plazo de 800 milisegundos.](../../../content/part-19/figures/se-p19-c014-cargas-completas-degradadas-y-en-blanco.svg)

**Cómo leer la figura.** Cada grupo es un resultado de la carga y cada barra, el porcentaje de las 100 000 cargas con una de las dos composiciones. El límite de error cambia páginas en blanco por páginas degradadas y acota el tiempo, pero pierde más cargas completas porque también sustituye lo que tarda más del plazo. **Dónde deja de valer:** los seis remotos independientes, el 0,5 % de fallo, el 1 % de respuestas lentas y la latencia lognormal son supuestos del autor; con fallos correlacionados (un mismo proveedor) las cifras cambian; y una página degradada solo es aceptable si las piezas prescindibles lo son de verdad.

## Definiciones de trabajo

- **[elemento personalizado](../../../glosario/entradas/e/elemento-personalizado.md):** etiqueta nueva registrada en el navegador y asociada a una clase con ciclo de vida.
- **[Shadow DOM](../../../glosario/entradas/s/shadow-dom.md):** árbol de marcado y estilos propio de un elemento, aislado del resto de la página.
- **[microfrontend](../../../glosario/entradas/m/microfrontend.md):** parte de una interfaz que un equipo construye, prueba y despliega por su cuenta.
- **[dependencia compartida](../../../glosario/entradas/d/dependencia-compartida.md):** biblioteca que varias piezas usan desde una sola copia.
- **[límite de error](../../../glosario/entradas/l/limite-de-error.md):** punto de la composición que sustituye una pieza que falla o tarda por un marcador.

Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento define un elemento con Shadow DOM, y un estilo global que intenta, sin éxito, cambiar su botón. Antes de ejecutarlo en un navegador, predice el color del botón.

```html
<style> button { background: red; } </style>
<aviso-carrito></aviso-carrito>
<script>
  class AvisoCarrito extends HTMLElement {
    connectedCallback() {
      const raiz = this.attachShadow({ mode: "open" });
      raiz.innerHTML = "<style>button{background:teal;color:#fff}</style><button>Pagar</button>";
    }
  }
  customElements.define("aviso-carrito", AvisoCarrito);
</script>
```

Resultado esperado: el botón de la página queda rojo y el del componente, verde azulado: la regla global `button` no entra en el árbol de sombra. Si el componente no declarara su propio color, el botón sería el predeterminado del navegador y no rojo, pero heredaría la fuente y el color del texto del contenedor, porque esas propiedades sí atraviesan el límite. Este ejemplo no se ejecutó en un navegador para esta clase; es el comportamiento descrito por MDN y el HTML Standard, y conviene comprobarlo en tu navegador.

## Ejemplo profesional

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda. Cada equipo publica su contrato (atributos, eventos, variables) y una prueba de pares verifica en cada lanzamiento las combinaciones de la versión nueva con las vivas de los demás. Compara esta decisión con la de un monolito modular para un equipo de ocho personas y argumenta cuál elegirías.

## Práctica guiada

1. Predice los nombres repetidos, los kilobytes y las combinaciones; ejecuta `python scripts/experiments_part19_ext.py microfrontends` y compara.
2. Escribe en un navegador el ejemplo mínimo y observa el botón; añade una variable CSS `--color-marca` y úsala dentro de la sombra desde fuera.
3. Añade a tu elemento un evento `composed` y comprueba cuál es el objetivo del evento que ve la página.
4. Cambia en el modelo las dependencias compartidas y calcula de nuevo los kilobytes.
5. Cambia el número de versiones vivas a 2 y a 4 y calcula las combinaciones y los casos por pares.
6. Cambia el plazo de 800 ms a 400 y a 1 600 y anota cuántas cargas salen completas y degradadas.
7. Entrega `microfrontends-log.md` y pide a otra persona que decida con tus cifras si partir la interfaz de un producto que ella conozca.

## Ejercicios

1. **Aislamiento:** lista cinco cosas que atraviesan un límite de Shadow DOM y cinco que no, con la fuente que lo respalda.
2. **Composición:** elige una forma de componer para un producto de tres equipos y justifica con bytes, versiones y fallos.
3. **Contrato:** define atributos, eventos y variables CSS de un componente `carrito-resumen` y cómo versionarías un cambio incompatible.
4. **Fallo:** decide qué piezas de una pantalla de pago son esenciales y cuáles prescindibles, y qué marcador muestra cada una.

## Reto verificable

Entrega `microfrontends-log.md` con la tabla de nombres repetidos, los kilobytes de las cuatro composiciones, las combinaciones y los casos por pares, la comparación de las dos composiciones ante el fallo y la decisión escrita. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede indicar qué supuesto cambiaría la decisión. No se aprueba por mostrar una arquitectura sin su costo: debe indicarse qué se paga a cambio de la independencia.

## Caso conductor

La plataforma de entregas de tareas tiene un portal con calendario, entregas, notas y mensajes. `SE-P19-C004` construyó su estado y `SE-P19-C009` lo hizo funcionar sin conexión. Ahora el equipo de notas quiere publicar su sección sin coordinar con el equipo del calendario. Recupera `SE-P19-C015`: el taller compone un flujo resiliente, y esta clase decide qué piezas se aíslan, qué se comparte y qué ocurre si el servicio de mensajes no responde. Cambia después una sola decisión, actualizar el marco de una pieza, y revisa qué pruebas de pares deben ejecutarse.

## Preguntas frecuentes

### ¿Shadow DOM es seguridad?

No. Aísla estilos y marcado para evitar choques accidentales, pero el código de la página puede abrir un árbol en modo `open` y leerlo. La seguridad entre partes que no confían entre sí exige aislamiento de origen, como un `iframe` de otro origen con sus atributos de restricción (`SE-P19-C008`).

### ¿Los Web Components reemplazan a un marco?

No. Resuelven la encapsulación y la interoperabilidad entre marcos, no el estado ni el enrutamiento ni la actualización eficiente de la vista; muchos proyectos los usan en las fronteras entre equipos y un marco en el interior.

### ¿Por qué no usar siempre iframes?

Porque pagan su aislamiento con bytes duplicados (1 512 KB frente a 552 KB en el modelo), comunicación solo por mensajes y problemas de altura, foco y navegación. Son una buena opción cuando se necesita aislar código no confiable o heredado.

### ¿Cuántas versiones debo mantener vivas?

Las que tu política de despliegue deje coexistir. Con tres versiones por equipo, el modelo da 729 combinaciones y 15 casos para cubrir pares; con dos versiones por equipo bajan las combinaciones a 64. El mejor remedio es acortar la coexistencia: desplegar de forma compatible hacia atrás y retirar la versión antigua pronto.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un estilo ajeno cambia un botón y nadie sabe por qué**. Activa dos hojas de estilo que definen `.btn` (la del catálogo en rojo y la del carrito en azul) en una página compuesta. **Síntoma:** el botón del carrito sale rojo según el orden de carga. **Hipótesis rivales:** (a) la hoja del carrito no cargó; (b) la especificidad la sobrescribe; (c) dos equipos usan el mismo nombre. **Prueba:** inspecciona las reglas aplicadas al botón y observa dos reglas `.btn` de distinto origen; cambia el orden de carga y mira si cambia el color. **Causa:** nombres compartidos en un espacio global. **Corrección:** prefijo o hash en los nombres, o Shadow DOM. **Regresión:** una comprobación que falla si dos hojas definen la misma clase.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El estilo de un equipo cambia la pieza de otro | Nombres de clase globales repetidos | Prefijo, hash o Shadow DOM |
| La página pesa tres veces más tras partirla | Cada pieza empaqueta sus dependencias | Compartir como singleton con una versión acordada |
| Un despliegue rompe una pieza ajena | Versión compartida incompatible | Contratos versionados y pruebas de pares |
| La pantalla queda en blanco si cae una pieza | Dependencia dura | Límite de error, plazo y marcador |
| Un campo dentro de una sombra no tiene nombre accesible | Referencia por identificador a través del límite | Exponer el nombre con los mecanismos de elementos de formulario |
| Se parte la interfaz de un equipo de cinco personas | Moda en lugar de restricción | Monolito modular hasta que la coordinación lo exija |

## Entorno y archivos clave

```text
work/SE-P19-C014/
├── README.md
├── componentes/
│   ├── aviso-carrito.js
│   └── contrato.md
├── modelo/
│   └── microfrontends.py
├── tests/test_pares.py
└── evidence/microfrontends-log.md
```

El `README` declara plataforma, versión de Python, semillas y comandos. El experimento es `scripts/experiments_part19_ext.py microfrontends`; usa solo la biblioteca estándar y sus recuentos son idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). No se ejecutó ningún navegador ni Module Federation.

## Seguridad, ética y accesibilidad

- un componente de tercero que se carga en tu página ejecuta código con tus permisos: aplica las políticas de contenido y la integridad de recursos de `SE-P19-C008`;
- un `iframe` de otro origen aísla el código no confiable, y los atributos de restricción (`sandbox`) reducen lo que puede hacer;
- una pieza sustituida por un marcador debe seguir siendo accesible: el marcador necesita texto, rol y un modo de reintentar;
- los componentes de formulario dentro de una sombra deben conservar nombre accesible, validación y orden de foco;
- los datos del modelo son sintéticos: no uses medidas de personas reales en la evidencia.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «divide el frontend en microfrontends» suele proponer la técnica de moda sin preguntar por la organización. Pídele primero qué restricción de equipos lo justifica, los kilobytes de la primera carga de cada alternativa, el número de versiones vivas y los casos de pares, y qué pasa si una pieza falla. Revisa que el contrato de cada componente sea explícito y que la decisión de no partir figure entre las opciones.

## Transferencia

Traslada el modelo a otra pantalla de otro dominio ficticio (por ejemplo, un panel de reservas con cuatro equipos): cambia los tamaños, las versiones vivas y las tasas de fallo, y conserva el procedimiento. La transferencia está lograda cuando explicas qué parte de la conclusión depende de tus supuestos y qué es un principio general de composición.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de qué cruza y qué no cruza un límite de Shadow DOM |
| corrección | nombres repetidos, kilobytes, combinaciones y cargas reproducibles |
| diseño | composición elegida y justificada con bytes, versiones y fallos |
| diagnóstico | reproducción de un choque de estilos con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: navegadores, Module Federation, fallos correlacionados |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [MDN: Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) — elementos personalizados, Shadow DOM y plantillas; autoridad: Mozilla (documentación técnica).
- [MDN: Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) — encapsulación de estilos y marcado y lo que atraviesa el límite; autoridad: Mozilla.
- [HTML Standard: custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html) — registro, ciclo de vida y elementos asociados a formularios; autoridad: WHATWG.
- [Micro Frontends (Martin Fowler)](https://martinfowler.com/articles/micro-frontends.html) — formas de composición y costos de coordinación; autoridad: artículo técnico, no norma.
- [micro-frontends.org](https://micro-frontends.org/) — enfoque de equipos verticales e integración; autoridad: sitio de divulgación técnica, no norma.
- [Module Federation](https://module-federation.io/) — carga de módulos de otras compilaciones y dependencias compartidas; autoridad: proyecto Module Federation.
- [NIST: Automated Combinatorial Testing for Software](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software) — pruebas combinatorias por pares y de mayor orden; autoridad: NIST.
- [MDN: iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe) — contexto de navegación incrustado y atributos de aislamiento; autoridad: Mozilla.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un producto real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; esa comprobación no verifica las afirmaciones que cada fuente sustenta.

## Límites y siguiente paso

Se ejecutó un modelo con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió Module Federation, ningún navegador ni ningún producto, y el comportamiento de Shadow DOM descrito proviene de la documentación, no de una ejecución para esta clase. La clase siguiente, `SE-P19-C015`, compone un flujo web con piezas que pueden fallar y exige comprobar el aislamiento y la degradación que aquí se midieron.

## Glosario

- **[ranura (`slot`)](../../../glosario/entradas/r/ranura.md):** punto de un componente donde se inserta contenido de la página.
- **[singleton compartido](../../../glosario/entradas/s/singleton-compartido.md):** dependencia de la que existe una sola copia para todas las piezas de la página.
- **[marcador de sustitución](../../../glosario/entradas/m/marcador-de-sustitucion.md):** contenido mínimo que ocupa el lugar de una pieza que falló o tardó.
- **[prueba de pares](../../../glosario/entradas/p/prueba-de-pares.md):** conjunto de casos en que cada par de valores de dos factores aparece al menos una vez.
- **[versión viva](../../../glosario/entradas/v/version-viva.md):** versión de una pieza que sigue sirviéndose a usuarios en un momento dado.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Aislamiento de fallos](../../../glosario/entradas/a/aislamiento-de-fallos.md) · [Dependencia compartida](../../../glosario/entradas/d/dependencia-compartida.md) · [Elemento personalizado](../../../glosario/entradas/e/elemento-personalizado.md) · [Límite de error](../../../glosario/entradas/l/limite-de-error.md) · [Marcador de sustitución](../../../glosario/entradas/m/marcador-de-sustitucion.md) · [Microfrontend](../../../glosario/entradas/m/microfrontend.md) · [Prueba de pares](../../../glosario/entradas/p/prueba-de-pares.md) · [Ranura](../../../glosario/entradas/r/ranura.md) · [Shadow DOM](../../../glosario/entradas/s/shadow-dom.md) · [Singleton compartido](../../../glosario/entradas/s/singleton-compartido.md) · [Versión viva](../../../glosario/entradas/v/version-viva.md).

---

[← SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C014.html) · [SE-P19-C015 — Taller: construir un flujo web resiliente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c015-taller-construir-un-flujo-web-resiliente/README.md)
