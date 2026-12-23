# Glosario · vista: Glosario sencillo

[↑ Glosario](../README.md) · [Todas las vistas](README.md)

![Glosario del programa: conceptos y vistas de consulta](../../site/assets/program/glosario.svg)

> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.

Los 616 conceptos troncales (los que estructuran una parte) con su definición en una frase, explicada como se la explicarías a una persona que empieza, sin entrar en el detalle técnico. Para el detalle, ver [el glosario técnico](tecnico.md) o la entrada completa.

Criterio de pertenencia (determinista y reproducible): el concepto es troncal (varias clases lo definen o es tema y sección a la vez) y no es una guía de rol. Las entradas siguen siendo las del glosario único; esta vista no crea conceptos ni los duplica.

## A

- [Acceso de emergencia](../entradas/a/acceso-de-emergencia.md) — Una llave de repuesto para casos graves: das permisos fuertes por poco tiempo, dejas escrito por qué y lo revisas después.
- [Aceptación desde el consumidor](../entradas/a/aceptacion-desde-el-consumidor.md) — Probar un producto como lo haría alguien que no lo conoce: si esa persona no logra usarlo siguiendo la guía, el producto no está terminado.
- [Acoplamiento](../entradas/a/acoplamiento.md) — Cuánto necesita una pieza conocer a otra para funcionar. Cuanto más se conocen, más cuesta cambiar una sin romper la otra.
- [Actividad](../entradas/a/actividad.md) — Todo lo que la gente hace dentro del producto: entrar, hacer clic, mandar mensajes. Mide movimiento, no si les sirvió.
- [Actualización diferencial](../entradas/a/actualizacion-diferencial.md) — Enviar solo lo que cambió entre dos versiones de un programa en vez de mandarlo entero, para gastar menos datos y energía.
- [Actualización perdida](../entradas/a/actualizacion-perdida.md) — Dos personas editan el mismo dato a la vez y una de las ediciones desaparece sin que nadie vea un error.
- [Adaptador](../entradas/a/adaptador.md) — Una pieza que traduce entre dos sistemas que hablan distinto, para que uno pueda usar al otro sin conocer sus detalles.
- [Adopción](../entradas/a/adopcion.md) — De las personas a quienes iba dirigido el producto, cuántas empezaron a usarlo dentro de un plazo.
- [ADR](../entradas/a/adr.md) — Una nota corta que deja escrito qué se decidió en el diseño, por qué y qué alternativas se descartaron, para no volver a discutirlo.
- [Afirmación refutable](../entradas/a/afirmacion-refutable.md) — Una afirmación tan concreta (qué, cuánto y en quién) que un resultado podría demostrar que es falsa.
- [Agregación](../entradas/a/agregacion.md) — Resumir muchas medidas en una sola por cada tramo de tiempo, por ejemplo guardar un promedio por minuto en vez de una medida cada quince segundos.
- [Agrupar por necesidad](../entradas/a/agrupar-por-necesidad.md) — Juntar pedidos distintos que en el fondo buscan lo mismo, para resolver la necesidad y no cada pedido por separado.
- [Aislamiento](../entradas/a/aislamiento.md) — Que una cosa funcione sin depender de lo que dejó otra: una prueba que no se rompe por lo que hizo la anterior, o los datos de un cliente que nadie más puede ver.
- [Alcance](../entradas/a/alcance.md) — Hasta dónde llega algo: lo que se va a hacer, lo que cubre una regla o lo que alcanza una variable en el código.
- [Almacén de características](../entradas/a/almacen-de-caracteristicas.md) — Un lugar donde se guardan los datos de entrada de un modelo de IA para usar los mismos al entrenar y al responder.
- [Alternativas existentes](../entradas/a/alternativas-existentes.md) — Todo lo que la gente hace hoy para resolver su problema, incluso no hacer nada. Ese es el verdadero competidor.
- [Ambigüedad](../entradas/a/ambiguedad.md) — Una frase que puede entenderse de dos maneras razonables con consecuencias distintas; en requisitos es una fuente de errores.
- [Amplificación por reintentos](../entradas/a/amplificacion-por-reintentos.md) — Cuando un servicio falla y todos reintentan a la vez, la carga se multiplica y lo hunde más.
- [Análisis](../entradas/a/analisis.md) — Revisar todo lo recogido para encontrar repetidos, choques y huecos, y convertirlos en decisiones o preguntas.
- [Análisis de alcance](../entradas/a/analisis-de-alcance.md) — Averiguar qué partes habría que revisar si se hace un cambio, siguiendo los vínculos entre los documentos.
- [Análisis de impacto](../entradas/a/analisis-de-impacto.md) — Estimar qué más se afecta si cambias algo, antes de cambiarlo, siguiendo las dependencias.
- [Análisis de sensibilidad](../entradas/a/analisis-de-sensibilidad.md) — Mover un dato de un cálculo y ver cuánto cambia el resultado, para saber qué supuestos importan de verdad.
- [Análisis estático](../entradas/a/analisis-estatico.md) — Revisar el código con reglas automáticas sin ejecutarlo, para detectar patrones que suelen traer errores.
- [API pública](../entradas/a/api-publica.md) — Todo lo que tu software promete a otros: nombres, formas de uso y comportamiento. Cambiarlo puede romper a quien depende de ello.
- [Árbol de búsqueda](../entradas/a/arbol-de-busqueda.md) — Una forma de guardar datos ordenados en ramas, de modo que cada decisión descarta la mitad y buscar es rápido.
- [Árbol de utilidad](../entradas/a/arbol-de-utilidad.md) — Una lista ordenada de situaciones de calidad (rapidez, seguridad…) con su importancia y su dificultad, para decidir qué proteger primero.
- [Archivo de bloqueo](../entradas/a/archivo-de-bloqueo.md) — El archivo que anota las versiones exactas de todo lo que instalaste, para que otra persona, o tú mañana, instale exactamente lo mismo.
- [Arranque en frío](../entradas/a/arranque-en-frio.md) — La demora cuando no hay nada listo y hay que preparar un entorno desde cero para atender una petición.
- [Artefacto e instalación](../entradas/a/artefacto-e-instalacion.md) — Comprobar un paquete como lo recibirá quien lo use: construirlo, instalarlo limpio y ver que funciona.
- [Asignación masiva](../entradas/a/asignacion-masiva.md) — Fallo en el que el servidor copia a un objeto todos los campos que le llegan, y así alguien puede cambiar un dato que no debía poder tocar, como su propio rol.
- [Atomicidad](../entradas/a/atomicidad.md) — Una operación se hace entera o no se hace; nadie ve un resultado a medias.
- [Atributos de calidad](../entradas/a/atributos-de-calidad.md) — Las cualidades del sistema que no son qué hace sino cómo lo hace: rapidez, fiabilidad, seguridad, facilidad de uso.
- [Audiencia](../entradas/a/audiencia.md) — El grupo de personas para quien escribes, descrito por lo que sabe, lo que quiere lograr y el tiempo que tiene.
- [Autenticación](../entradas/a/autenticacion.md) — Comprobar que quien llama es quien dice ser.
- [Autorización](../entradas/a/autorizacion.md) — Decidir qué puede hacer alguien que ya sabemos quién es.

## B

- [Backtracking](../entradas/b/backtracking.md) — Probar un camino, y si se llega a un callejón sin salida, volver atrás y probar otro, hasta resolver o agotar las opciones.
- [Bandera de funcionalidad](../entradas/b/bandera-de-funcionalidad.md) — Un interruptor en el código que enciende o apaga una función sin tener que publicar de nuevo el programa.
- [Benchmark](../entradas/b/benchmark.md) — Una medición repetible de cuánto tarda o gasta un trozo de código, con las condiciones anotadas para poder repetirla.
- [Benchmark versionado](../entradas/b/benchmark-versionado.md) — Tratar una medición de rendimiento como parte del proyecto: guardada, repetible y con su historia.
- [Biblioteca](../entradas/b/biblioteca.md) — Código ya hecho que tu programa llama cuando lo necesita; tú decides cómo usarlo.
- [Bisección](../entradas/b/biseccion.md) — Buscar en el historial, dividiendo a la mitad cada vez, el cambio exacto que introdujo un error.
- [Bloom filter](../entradas/b/bloom-filter.md) — Una estructura muy pequeña que responde «seguro que no está» o «quizá está», sin guardar los datos.
- [BM25](../entradas/b/bm25.md) — Una fórmula para ordenar documentos según qué tanto contienen las palabras buscadas, dando más peso a las palabras raras.
- [Borde de la red](../entradas/b/borde-de-la-red.md) — Los puntos de ejecución cercanos a quien usa el servicio, para responder rápido sin ir siempre al servidor central.
- [Brecha](../entradas/b/brecha.md) — La distancia entre la evidencia que tienes y la que necesitas.
- [Build aislado](../entradas/b/build-aislado.md) — Construir un paquete sin depender de lo que casualmente haya instalado en tu máquina, solo de lo que el proyecto declara.
- [Bulkhead](../entradas/b/bulkhead.md) — Repartir un recurso en compartimentos, como los de un barco, para que un fallo en uno no hunda a los demás.

## C

- [Calentamiento](../entradas/c/calentamiento.md) — El tiempo que necesita una instancia nueva para llenar sus cachés y abrir conexiones antes de rendir bien.
- [Calibración](../entradas/c/calibracion.md) — Que cuando un pronóstico dice «80 % seguro», acierte más o menos 8 de cada 10 veces.
- [Cambio compatible](../entradas/c/cambio-compatible.md) — Un cambio en un servicio que no rompe a nadie que ya lo usaba.
- [Cambio dirigido](../entradas/c/cambio-dirigido.md) — Un cambio pequeño y fijo que se añade a propósito para comprobar si varias soluciones lo manejan igual de bien.
- [Cambio rompedor](../entradas/c/cambio-rompedor.md) — Un cambio que puede dejar de funcionar a quien ya usaba la versión anterior.
- [Camino crítico](../entradas/c/camino-critico.md) — La cadena de tareas dependientes más larga: su duración fija lo más rápido que puede terminar el trabajo.
- [Camino dorado](../entradas/c/camino-dorado.md) — La forma recomendada y automatizada de hacer una tarea frecuente, con las protecciones ya puestas.
- [Candidatos equivalentes](../entradas/c/candidatos-equivalentes.md) — Opciones que se comparan en igualdad de condiciones: misma interfaz, mismos errores, para que la comparación sea justa.
- [Capa](../entradas/c/capa.md) — Un grupo de responsabilidades parecidas que se apilan, y cada capa solo usa la de abajo.
- [Capa anticorrupción](../entradas/c/capa-anticorrupcion.md) — Un traductor entre dos sistemas para que el modelo de uno no contamine el del otro.
- [Capacidad](../entradas/c/capacidad.md) — Palabra con varios sentidos: lo que un sistema puede atender, lo que un equipo puede entregar o lo que una organización sabe hacer.
- [Capacidad de mejora](../entradas/c/capacidad-de-mejora.md) — El tiempo que el equipo reserva en cada ciclo para mejorar su propia forma de trabajar.
- [Captura de cambios](../entradas/c/captura-de-cambios.md) — Leer el registro de cambios de una base de datos para enviar cada alta, modificación o baja a otro sistema.
- [Cardinalidad](../entradas/c/cardinalidad.md) — Cuántos valores distintos puede tomar una etiqueta; cuantos más, más series crea una métrica y más cuesta guardarla.
- [Carga cognitiva](../entradas/c/carga-cognitiva.md) — El esfuerzo mental que tiene que hacer un equipo para recordar cosas que no son su trabajo principal.
- [Cargas adversarias](../entradas/c/cargas-adversarias.md) — Entradas elegidas a propósito para sacar el peor comportamiento de un algoritmo, no al azar.
- [Carrera de datos](../entradas/c/carrera-de-datos.md) — Un error en que el resultado cambia según el orden en que dos hilos hacen sus pasos sobre el mismo dato.
- [Causa común](../entradas/c/causa-comun.md) — Un solo evento que estropea a la vez varias piezas que se creían independientes.
- [Ciclo de trabajo](../entradas/c/ciclo-de-trabajo.md) — La fracción del tiempo que un dispositivo permanece despierto; el resto duerme para ahorrar batería.
- [Circuit breaker](../entradas/c/circuit-breaker.md) — Un cortacorriente para llamadas: si un servicio falla seguido, deja de llamarlo un rato y lo vuelve a probar después.
- [Clase base frágil](../entradas/c/clase-base-fragil.md) — Cuando cambiar por dentro una clase madre rompe a sus clases hijas aunque su interfaz no haya cambiado.
- [Clave caliente](../entradas/c/clave-caliente.md) — Una clave que recibe muchísimas más peticiones que las demás y sobrecarga a la máquina que la guarda.
- [Clave de idempotencia](../entradas/c/clave-de-idempotencia.md) — Un código único que identifica una operación para que, si se repite por un reintento, no se haga dos veces.
- [Clave sustituta](../entradas/c/clave-sustituta.md) — Un identificador inventado por el sistema, sin significado de negocio, que identifica un registro de forma estable.
- [Cobertura](../entradas/c/cobertura.md) — La fracción de lo que se debía cubrir o detectar que realmente se cubrió; puede ser de código, de defectos o de pruebas.
- [Cobertura combinatoria](../entradas/c/cobertura-combinatoria.md) — Asegurar que cada combinación de ciertos valores aparece al menos una vez en las pruebas.
- [Cobertura de pares](../entradas/c/cobertura-de-pares.md) — Asegurar que cada combinación de valores de dos factores aparece al menos una vez, sin probar todas las combinaciones posibles.
- [Código de conducta](../entradas/c/codigo-de-conducta.md) — El documento que dice qué comportamiento se espera en una comunidad y cómo se reportan y resuelven los problemas.
- [Código de control](../entradas/c/codigo-de-control.md) — Unos bits extra que se agregan a un mensaje para detectar si se dañó al viajar.
- [Código de salida](../entradas/c/codigo-de-salida.md) — El número con que un programa avisa cómo terminó; por convención, cero significa que salió bien.
- [Cohesión](../entradas/c/cohesion.md) — Qué tanto cambian y se entienden juntas las partes de un módulo. Alta cohesión: todo lo que está junto debe estarlo.
- [Cola de trabajo](../entradas/c/cola-de-trabajo.md) — Una fila de tareas donde varios trabajadores compiten: cada tarea la toma uno solo y se borra al terminarla.
- [Comando](../entradas/c/comando.md) — Un mensaje que pide hacer algo a un destinatario concreto, y que puede ser rechazado.
- [Commit atómico](../entradas/c/commit-atomico.md) — Un cambio que hace una sola cosa, deja el proyecto funcionando y se puede deshacer sin arrastrar otras cosas.
- [Compactación](../entradas/c/compactacion.md) — Conservar solo el último mensaje de cada clave para quedarse con el estado actual y no con toda la historia.
- [Comparación en sombra](../entradas/c/comparacion-en-sombra.md) — Probar un sistema nuevo con copias del tráfico real sin que sus respuestas se usen, y comparar con el actual.
- [Comparación pareada](../entradas/c/comparacion-pareada.md) — Comparar dos versiones sobre los mismos casos, para que cada caso dé un par de resultados comparables.
- [Compatibilidad hacia adelante](../entradas/c/compatibilidad-hacia-adelante.md) — Que un lector viejo siga entendiendo los datos escritos con un formato nuevo.
- [Compatibilidad hacia atrás](../entradas/c/compatibilidad-hacia-atras.md) — Que lo que funcionaba con la versión anterior siga funcionando con la nueva.
- [Compensación](../entradas/c/compensacion.md) — Una acción nueva que contrarresta un paso anterior sin borrarlo, como reembolsar un cobro.
- [Complejidad accidental](../entradas/c/complejidad-accidental.md) — La dificultad que añade la solución elegida y que podría evitarse resolviendo el problema de otra forma.
- [Complejidad esencial](../entradas/c/complejidad-esencial.md) — La dificultad que viene del propio problema y no se puede quitar sin cambiar el problema.
- [Composición frente a herencia](../entradas/c/composicion-frente-a-herencia.md) — Preferir armar un objeto con piezas que tiene antes que heredar de otro, porque hereda menos dependencias.
- [Comprobación automática](../entradas/c/comprobacion-automatica.md) — Una verificación que hace una máquina antes o durante la revisión humana: compilar, probar, analizar.
- [Comprobación de forma](../entradas/c/comprobacion-de-forma.md) — Una revisión mecánica de algo que no depende del sentido del cambio: formato, tamaño, licencia.
- [Compromiso de capacidad](../entradas/c/compromiso-de-capacidad.md) — Un acuerdo de pagar por cierta capacidad durante un periodo, la uses o no, a cambio de un mejor precio.
- [Compromisos entre atributos](../entradas/c/compromisos-entre-atributos.md) — Cuando mejorar una cualidad cuesta otra: por ejemplo, más seguridad suele costar algo de velocidad.
- [Compuerta](../entradas/c/compuerta.md) — Una prueba de paso o fallo que un cambio debe superar para avanzar.
- [Conciliación](../entradas/c/conciliacion.md) — Comparar dos fuentes que registran lo mismo y explicar las diferencias.
- [Concurrencia](../entradas/c/concurrencia.md) — Varias tareas en curso que avanzan de forma independiente, estén o no ejecutándose exactamente a la vez.
- [Concurrencia estructurada](../entradas/c/concurrencia-estructurada.md) — Que cada tarea hija viva dentro de un bloque que la espera, propague sus errores y la cancele al salir.
- [Condición de aborto](../entradas/c/condicion-de-aborto.md) — Una regla automática que detiene un experimento y deshace la falla si algo sale mal.
- [Condición de carrera](../entradas/c/condicion-de-carrera.md) — El resultado depende de qué tarea llega primero, y ese orden no está controlado.
- [Condición de parada](../entradas/c/condicion-de-parada.md) — La regla que dice cuándo un agente debe detenerse y qué hacer después.
- [Condición de salida](../entradas/c/condicion-de-salida.md) — La señal medible que indica cuándo retirar un patrón de diseño que ya no hace falta.
- [Configuración versionada mínima](../entradas/c/configuracion-versionada-minima.md) — Los pocos archivos de entorno que se guardan en el repositorio para que otra persona pueda reproducir el trabajo.
- [Confinamiento de rutas](../entradas/c/confinamiento-de-rutas.md) — Comprobar que una ruta de archivo, ya resuelta, queda dentro de la carpeta permitida.
- [Conflicto](../entradas/c/conflicto.md) — Dos objetivos o restricciones incompatibles que se resuelven decidiendo, no ignorándolos.
- [Conflicto semántico](../entradas/c/conflicto-semantico.md) — Dos cambios que se unen sin error de texto pero que juntos no tienen sentido o rompen el programa.
- [Construcción reproducible](../entradas/c/construccion-reproducible.md) — Construir el mismo código con las mismas herramientas y obtener el mismo resultado, bit a bit.
- [Consulta parametrizada](../entradas/c/consulta-parametrizada.md) — Consulta que se envía a la base de datos con la estructura por un lado y los valores por otro, de modo que un valor nunca puede convertirse en parte de la orden.
- [Consumidor idempotente](../entradas/c/consumidor-idempotente.md) — Quien recibe mensajes y, aunque le llegue el mismo dos veces, deja el mismo resultado.
- [Contención](../entradas/c/contencion.md) — Tiempo que las tareas pasan esperando un candado porque otra lo tiene.
- [Contenedor](../entradas/c/contenedor.md) — Un proceso aislado que ve solo su parte del sistema y tiene recursos limitados, pero comparte el núcleo de la máquina.
- [Contenedor de desarrollo](../entradas/c/contenedor-de-desarrollo.md) — La descripción de un entorno de trabajo aislado y repetible: imagen, herramientas y ajustes.
- [Contenido de una especificación](../entradas/c/contenido-de-una-especificacion.md) — Lo que debe tener un documento para que quien lo lee pueda decidir sin tener que preguntar.
- [Contexto delimitado](../entradas/c/contexto-delimitado.md) — Un límite dentro del cual cada palabra del modelo tiene un único significado preciso.
- [Contextos](../entradas/c/contextos.md) — Las condiciones físicas, sociales y técnicas en que ocurre un trabajo y que cambian si resulta o no.
- [Contradicción](../entradas/c/contradiccion.md) — Dos requisitos que no se pueden cumplir a la vez.
- [Contraejemplo](../entradas/c/contraejemplo.md) — El recorrido concreto, paso a paso, que muestra que una propiedad que se creía cierta falla.
- [Contraejemplo mínimo](../entradas/c/contraejemplo-minimo.md) — La entrada más pequeña que hace fallar una regla propuesta; sirve para refutarla.
- [Contrapresión](../entradas/c/contrapresion.md) — Cuando el que consume va lento y avisa al que produce que baje el ritmo, en vez de acumular sin límite.
- [Contrato](../entradas/c/contrato.md) — La descripción verificable de lo que una pieza promete y de lo que espera de quien la usa.
- [Contrato de bootstrap](../entradas/c/contrato-de-bootstrap.md) — Una guía que lleva desde una máquina con lo mínimo hasta una prueba que pasa en verde.
- [Contrato de comparación](../entradas/c/contrato-de-comparacion.md) — Las reglas que debe cumplir un orden para que ordenar tenga sentido: coherente y transitivo.
- [Contrato de datos](../entradas/c/contrato-de-datos.md) — Un acuerdo entre quien produce datos y quien los usa sobre su forma, significado, calidad y servicio.
- [Contrato de la biblioteca](../entradas/c/contrato-de-la-biblioteca.md) — La API pública de una biblioteca: tipos, operaciones, errores y costos esperados.
- [Contrato entre equipos](../entradas/c/contrato-entre-equipos.md) — Una interfaz documentada entre dos equipos con responsable, versiones y una vía para pedir cambios.
- [Contrato inteligente](../entradas/c/contrato-inteligente.md) — Un programa guardado en una cadena de bloques que se ejecuta solo y de forma idéntica cuando se le invoca.
- [Contrato multicapa](../entradas/c/contrato-multicapa.md) — Publicar juntas varias caras de un mismo producto (librería, comando, formato) con versiones y errores alineados.
- [Control](../entradas/c/control.md) — Palabra con tres sentidos: gobernar un sistema, una medida de seguridad o una comprobación.
- [Convención de mensajes](../entradas/c/convencion-de-mensajes.md) — Una forma común de escribir los mensajes de cambio para que las personas y las máquinas los entiendan.
- [Copia consistente](../entradas/c/copia-consistente.md) — Una copia de una base de datos que corresponde a un único instante confirmado, no a pedazos de momentos distintos.
- [Correlación](../entradas/c/correlacion.md) — Enlazar las líneas de registro, métricas y trazas que pertenecen a la misma operación.
- [Correlación entre comprobaciones](../entradas/c/correlacion-entre-comprobaciones.md) — Cuánto fallan o aciertan juntas dos comprobaciones; si siempre coinciden, la segunda aporta poco.
- [Corte vertical](../entradas/c/corte-vertical.md) — Dividir el trabajo en pedazos que atraviesan todas las capas y ya entregan algo que se puede usar.
- [Coste del retraso](../entradas/c/coste-del-retraso.md) — Lo que se pierde por cada unidad de tiempo en que un trabajo no está disponible; sirve para priorizar.
- [Costo de construir](../entradas/c/costo-de-construir.md) — Lo que cuesta dejar algo funcionando: diseño, desarrollo, pruebas y migración inicial.
- [Costo de oportunidad](../entradas/c/costo-de-oportunidad.md) — Lo que dejas de ganar al elegir una opción en vez de la mejor alternativa.
- [Costo por resultado](../entradas/c/costo-por-resultado.md) — El costo total de operar dividido por los resultados útiles logrados, no por las peticiones recibidas.
- [Criterio de aceptación](../entradas/c/criterio-de-aceptacion.md) — Una condición concreta y observable que debe cumplirse para que un trabajo se dé por aceptado.
- [Criterio de salida](../entradas/c/criterio-de-salida.md) — La condición comprobable que dice cuándo un trabajo está terminado o puede pasar a la etapa siguiente.
- [Cuarentena](../entradas/c/cuarentena.md) — Un lugar aparte donde se guardan los registros que no se pudieron traducir con seguridad, con el motivo del rechazo.
- [Cuasi-identificador](../entradas/c/cuasi-identificador.md) — Un dato que solo no identifica a nadie, pero combinado con otros sí (edad, comuna y profesión, por ejemplo).
- [Cuórum](../entradas/c/cuorum.md) — El mínimo de copias que deben responder para dar una operación por válida; suele ser la mayoría.

## D

- [Decisión de entrega](../entradas/d/decision-de-entrega.md) — El juicio explícito, con criterios y defectos conocidos a la vista, de si se puede construir sobre un documento.
- [Decisión humana abierta](../entradas/d/decision-humana-abierta.md) — Un punto que el sistema no puede cerrar solo y que debe decidir una persona con autoridad, dejando constancia.
- [Defectos introducidos](../entradas/d/defectos-introducidos.md) — Fallos pequeños que se ponen a propósito en un programa para comprobar si las pruebas los detectan; si ninguna prueba falla, esa prueba no vigila lo que creías.
- [Defensa por profundidad](../entradas/d/defensa-por-profundidad.md) — Hacer preguntas cada vez más específicas sobre un mismo trabajo hasta ver hasta dónde llega de verdad el conocimiento.
- [Definición de listo](../entradas/d/definicion-de-listo.md) — El acuerdo sobre qué información debe tener una tarea antes de empezar a construirla.
- [Definición de terminado](../entradas/d/definicion-de-terminado.md) — La lista de comprobaciones que un trabajo debe pasar para considerarse realmente terminado y usable.
- [Degradación](../entradas/d/degradacion.md) — Pasar a propósito a un nivel con menos capacidad pero más previsible cuando algo falta.
- [Degradación elegante](../entradas/d/degradacion-elegante.md) — Dar una respuesta reducida pero útil cuando la completa no es posible, en vez de fallar del todo.
- [Dependencia](../entradas/d/dependencia.md) — Algo que necesita de otra cosa para funcionar: una biblioteca, un servicio, una tarea previa o un equipo.
- [Dependencia externa](../entradas/d/dependencia-externa.md) — Una dependencia cuyo plazo y calidad controla alguien ajeno al equipo, como otro equipo o un proveedor.
- [Dependencia transitiva](../entradas/d/dependencia-transitiva.md) — Un paquete que usas sin saberlo porque otro paquete del que dependes lo usa.
- [Deriva](../entradas/d/deriva.md) — La diferencia entre lo que un registro dice que existe y lo que realmente existe, por cambios hechos por fuera del flujo previsto.
- [Deriva de concepto](../entradas/d/deriva-de-concepto.md) — Cambia la relación entre lo que el modelo recibe y la respuesta correcta, así que sus aciertos bajan sin que cambien los datos.
- [Deriva de covariables](../entradas/d/deriva-de-covariables.md) — Cambian los datos que llegan al modelo, aunque la relación con la respuesta correcta siga igual.
- [Descarte de carga](../entradas/d/descarte-de-carga.md) — Rechazar a propósito parte de las peticiones cuando hay más de las que se pueden atender, para no caer del todo.
- [Descomponer la petición](../entradas/d/descomponer-la-peticion.md) — Separar un pedido en quién lo hace, qué quiere lograr, qué hace hoy y qué le pasa si no se resuelve.
- [Descomposición](../entradas/d/descomposicion.md) — Separar un todo en partes que se pueden tratar por separado.
- [Descomposición exacta](../entradas/d/descomposicion-exacta.md) — Repartir el cambio de una métrica entre sus factores de modo que la suma cuadre siempre, sin depender del orden.
- [Descomposición por responsabilidad](../entradas/d/descomposicion-por-responsabilidad.md) — Dividir un programa según las razones por las que cada parte puede cambiar, no según su tamaño o su tecnología.
- [Descubrimiento](../entradas/d/descubrimiento.md) — La forma en que una aplicación averigua qué extensiones o proveedores hay disponibles y qué ofrecen.
- [Desfase de reloj](../entradas/d/desfase-de-reloj.md) — La diferencia entre la hora de dos relojes; si pides restaurar a «las 12:00» con un reloj adelantado, puedes incluir justo el error que querías evitar.
- [Despliegue por etapas](../entradas/d/despliegue-por-etapas.md) — Publicar una versión a fracciones crecientes de los equipos o usuarios, con una regla para detenerla.
- [Despliegue progresivo](../entradas/d/despliegue-progresivo.md) — Mostrar un cambio a más y más gente poco a poco, midiendo entre etapas para frenar si algo sale mal.
- [Detector de fallos](../entradas/d/detector-de-fallos.md) — Una pieza que sospecha que otra máquina cayó porque dejó de recibir sus señales de vida; puede equivocarse.
- [Determinismo](../entradas/d/determinismo.md) — Mismas entradas, mismo resultado, siempre.
- [Diagnóstico](../entradas/d/diagnostico.md) — La conclusión razonada de por qué algo se comporta así, respaldada por una reproducción; no es el síntoma ni una lista de ideas.
- [Diagnóstico incorporado](../entradas/d/diagnostico-incorporado.md) — Un comando del propio proyecto que muestra versiones, plataforma y comprobaciones para entender un problema, sin secretos.
- [Diagrama como código](../entradas/d/diagrama-como-codigo.md) — Un diagrama escrito como texto del que se genera el dibujo, para versionarlo y revisarlo como cualquier código.
- [Diseño de errores](../entradas/d/diseno-de-errores.md) — Decidir de antemano qué le dice un fallo a quien usa una biblioteca, un SDK o un comando.
- [Diseño desde consumidor](../entradas/d/diseno-desde-consumidor.md) — Probar un paquete desde fuera del repositorio, como lo haría quien lo instala, para ver qué le falta o le sobra.
- [Disparador](../entradas/d/disparador.md) — Una condición medible, con umbral y responsable, que obliga a revisar el plan.
- [Disparador de revisión](../entradas/d/disparador-de-revision.md) — Una condición medible (métrica, umbral y duración) que reabre una decisión ya tomada.
- [Dispersión](../entradas/d/dispersion.md) — Un poco de azar sumado a la espera de un reintento para que todos los clientes no vuelvan a la vez.
- [Disponibilidad compuesta](../entradas/d/disponibilidad-compuesta.md) — La disponibilidad de un sistema que depende de varias piezas, calculada combinando la de cada una.
- [Disponibilidad en cadena](../entradas/d/disponibilidad-en-cadena.md) — La probabilidad de que una operación salga bien cuando necesita que varias dependencias respondan: casi siempre baja.
- [División de código](../entradas/d/division-de-codigo.md) — Cortar el código de una aplicación en varios archivos para cargar solo el que hace falta ahora y dejar el resto para cuando se pida.
- [Doble de prueba](../entradas/d/doble-de-prueba.md) — Un sustituto de una pieza real que se usa en las pruebas para que sean más rápidas, aisladas y repetibles.
- [Documentación ejecutable](../entradas/d/documentacion-ejecutable.md) — Documentación cuyos ejemplos se ejecutan y comprueban solos, para que no se queden desactualizados.
- [Dominio](../entradas/d/dominio.md) — El área del mundo que el software representa, o también el nombre de una zona de internet.
- [Durabilidad](../entradas/d/durabilidad.md) — La probabilidad de no perder un dato con el paso del tiempo.

## E

- [Editor e ide](../entradas/e/editor-e-ide.md) — Un editor trabaja con texto; un IDE añade herramientas para programar: ejecutar, depurar, navegar el código.
- [Efecto](../entradas/e/efecto.md) — Todo lo que un trozo de código hace fuera de devolver un valor: leer un archivo, escribir en pantalla, llamar a la red.
- [Efectos en los bordes](../entradas/e/efectos-en-los-bordes.md) — Diseñar para que el núcleo solo calcule decisiones y los efectos (red, disco, hora) ocurran en la orilla del programa.
- [Elicitación](../entradas/e/elicitacion.md) — Las técnicas para hacer aparecer lo que se necesita, incluso lo que nadie dice ni escribe.
- [Encapsulación](../entradas/e/encapsulacion.md) — Esconder una decisión detrás de una interfaz para poder cambiarla sin tocar a quien la usa.
- [Encapsulación como protección](../entradas/e/encapsulacion-como-proteccion.md) — Impedir que un objeto quede en un estado inválido y que otros dependan de cómo está hecho por dentro.
- [Enfoque de construcción](../entradas/e/enfoque-de-construccion.md) — La forma de producir una aplicación: dónde corre la interfaz, quién la dibuja y qué parte es común.
- [Enlace frente a evidencia](../entradas/e/enlace-frente-a-evidencia.md) — Decir que una prueba cubre un requisito no es lo mismo que mostrar un resultado fechado que lo demuestra.
- [Entorno aislado](../entradas/e/entorno-aislado.md) — Un espacio de ejecución que limita lo que un proceso puede leer, escribir o contactar, hagan lo que hagan las reglas.
- [Entorno de vista previa](../entradas/e/entorno-de-vista-previa.md) — Una copia completa y temporal de la aplicación creada para revisar un cambio antes de aprobarlo.
- [Entorno virtual](../entradas/e/entorno-virtual.md) — Una carpeta que aísla las librerías de un proyecto para que no se mezclen con las de otros.
- [Entrega al menos una vez](../entradas/e/entrega-al-menos-una-vez.md) — El mensaje llega una o más veces, nunca cero, y por eso pueden aparecer duplicados.
- [Entrelazamiento](../entradas/e/entrelazamiento.md) — En computación cuántica, una relación entre qubits tan fuerte que no se pueden describir por separado.
- [Entrevista como método](../entradas/e/entrevista-como-metodo.md) — Una conversación planificada con una persona para recoger su experiencia, registrarla y analizarla con criterio.
- [Escalada](../entradas/e/escalada.md) — Pasar una tarea a una persona con toda la evidencia necesaria para que decida.
- [Escalamiento](../entradas/e/escalamiento.md) — Llevar un asunto al nivel siguiente de responsabilidad cuando el actual no puede resolverlo.
- [Escalera de degradación](../entradas/e/escalera-de-degradacion.md) — La lista ordenada de niveles de servicio reducido que un sistema adopta ante fallos, cada uno con su límite.
- [Escalera de herramientas](../entradas/e/escalera-de-herramientas.md) — El orden en que conviene usar instrumentos de diagnóstico: de lo más simple y barato a lo más profundo.
- [Escalón de tráfico](../entradas/e/escalon-de-trafico.md) — Un despliegue a una fracción pequeña del tráfico para ver si el cambio se comporta bien.
- [Escape](../entradas/e/escape.md) — Un defecto que pasó todas las revisiones y se descubre después de dar el trabajo por terminado.
- [Escenario de calidad](../entradas/e/escenario-de-calidad.md) — Una forma de escribir una exigencia de calidad con seis partes: quién, qué pasa, dónde, en qué condiciones, cómo responde y cuánto.
- [Escritura atómica](../entradas/e/escritura-atomica.md) — Un guardado que deja siempre el estado anterior o el nuevo completos, nunca uno a medias.
- [Espacio de estados](../entradas/e/espacio-de-estados.md) — Todas las situaciones por las que puede pasar la resolución de un problema, vistas como un mapa de pasos posibles.
- [Espacio de nombres](../entradas/e/espacio-de-nombres.md) — Un mecanismo del sistema que le da a un grupo de procesos su propia vista de un recurso, como si fuera el único.
- [Especificación](../entradas/e/especificacion.md) — El texto acordado de lo que el sistema debe hacer, escrito para construirlo, probarlo y auditarlo sin preguntar al autor.
- [Especificación formal](../entradas/e/especificacion-formal.md) — Una descripción en una notación exacta que una herramienta puede comprobar.
- [Especificación informal](../entradas/e/especificacion-informal.md) — Una descripción en lenguaje natural sin reglas que permitan decidir con certeza si dos personas la entienden igual.
- [Especificación semiformal](../entradas/e/especificacion-semiformal.md) — Una descripción con estructura comprobable, como una tabla de decisión o una plantilla con campos obligatorios.
- [Estabilidad](../entradas/e/estabilidad.md) — Un ordenamiento es estable si los elementos iguales conservan el orden que tenían entre sí.
- [Estabilidad de segmentos](../entradas/e/estabilidad-de-segmentos.md) — Cuánto se repite un agrupamiento al volver a calcularlo con otra muestra o semilla.
- [Estado](../entradas/e/estado.md) — Lo que un sistema recuerda en un momento dado, o la situación en que está una entidad.
- [Estado imposible](../entradas/e/estado-imposible.md) — Una combinación de datos que el programa permite escribir pero que no tiene sentido en la realidad.
- [Estado seguro](../entradas/e/estado-seguro.md) — La situación en que, ante una falla, el sistema hace el menor daño posible, definida de antemano.
- [Estados e invariantes](../entradas/e/estados-e-invariantes.md) — Las situaciones por las que pasa algo (borrador, enviada, revisada) y lo que siempre debe cumplirse en cada una.
- [Estampida](../entradas/e/estampida.md) — El golpe de consultas a la base de datos cuando muchas entradas de la caché expiran o faltan a la vez.
- [Estrategia](../entradas/e/estrategia.md) — La forma de descomponer un problema en partes que se pueden resolver o demostrar.
- [Estrategia de caché](../entradas/e/estrategia-de-cache.md) — La regla que decide si se responde desde la caché, desde la red o desde ambas.
- [Estrategia voraz](../entradas/e/estrategia-voraz.md) — Elegir en cada paso lo mejor en ese momento sin volver atrás; es rápido, pero no siempre da la mejor solución.
- [Estructura](../entradas/e/estructura.md) — Lo que queda de un problema cuando se quitan los detalles: las relaciones entre sus partes.
- [Estructura del paquete](../entradas/e/estructura-del-paquete.md) — La forma declarada de un paquete de trabajo: qué contiene y cómo se enlazan sus piezas.
- [Estructuras enlazadas](../entradas/e/estructuras-enlazadas.md) — Datos guardados en nodos sueltos conectados por referencias, en vez de en un bloque continuo.
- [Estructuras persistentes](../entradas/e/estructuras-persistentes.md) — Estructuras que, al modificarlas, crean una versión nueva sin perder la anterior y comparten lo que no cambió.
- [Etiqueta](../entradas/e/etiqueta.md) — Un nombre y un valor que distinguen una serie de otra (por ejemplo, curso=MAT120); cada combinación distinta de etiquetas crea una serie nueva.
- [Evaluación](../entradas/e/evaluacion.md) — Un conjunto de casos con un criterio para medir la calidad de un componente, sobre todo en sistemas con IA.
- [Evento](../entradas/e/evento.md) — Un mensaje que cuenta algo que ya ocurrió, no se puede cambiar y no sabe quién lo va a leer.
- [Evento privilegiado](../entradas/e/evento-privilegiado.md) — Un evento que activa un proceso automático con permisos o secretos aunque lo origine alguien sin confianza.
- [Evidencia](../entradas/e/evidencia.md) — Un resultado concreto, con fecha y versión, que sostiene una afirmación.
- [Evidencia de cumplimiento](../entradas/e/evidencia-de-cumplimiento.md) — Los registros fechados que demuestran que se cumple una obligación.
- [Evidencia trazable](../entradas/e/evidencia-trazable.md) — El vínculo verificable entre una afirmación y los registros que existen y la respaldan.
- [Excepción](../entradas/e/excepcion.md) — Una situación fuera de lo normal que se señala en el código, o una regla que se salta con permiso y registro.
- [Exhaustividad](../entradas/e/exhaustividad.md) — Que una comprobación por casos cubre todos los casos posibles, sin dejar ninguno sin tratar.
- [Expandir y contraer](../entradas/e/expandir-y-contraer.md) — Cambiar algo incompatible en etapas compatibles: añadir lo nuevo, migrar a todos y quitar lo viejo.
- [Experimento de demanda](../entradas/e/experimento-de-demanda.md) — Una prueba que mide si la gente hace algo que le cuesta (pagar, registrarse), no solo si dice que le interesa.
- [Explicación](../entradas/e/explicacion.md) — Una página que da contexto y razones para comprender un tema, sin pasos ni listas de órdenes.
- [Exploración frente a producto](../entradas/e/exploracion-frente-a-producto.md) — Distinguir entre probar ideas rápido y descartables, y construir algo que se va a mantener.
- [Explosión de estados](../entradas/e/explosion-de-estados.md) — El número de situaciones posibles crece muy rápido al sumar partes que actúan a la vez, y se vuelve imposible revisarlas todas.
- [Exposición](../entradas/e/exposicion.md) — En un riesgo, la combinación de qué tan probable es y cuánto daño haría.
- [Extracción](../entradas/e/extraccion.md) — Copiar el comportamiento de un modelo haciéndole muchísimas preguntas y usando sus respuestas.

## F

- [Factor de camión](../entradas/f/factor-de-camion.md) — Cuántas personas tendrían que irse (o ser atropelladas por un camión) para que nadie sepa cómo funciona algo.
- [Fallo metaestable](../entradas/f/fallo-metaestable.md) — Un estado malo que se mantiene solo aun después de que desapareció lo que lo causó.
- [Falsa alarma](../entradas/f/falsa-alarma.md) — Un aviso que se activa aunque el problema que debía detectar no existe.
- [Falso positivo](../entradas/f/falso-positivo.md) — Cuando una herramienta dice que hay un defecto donde en realidad no lo hay.
- [Familias de ordenamiento](../entradas/f/familias-de-ordenamiento.md) — Los grandes modos de ordenar datos por comparación, con distintas garantías y costos.
- [Firma digital](../entradas/f/firma-digital.md) — Un valor calculado con una clave privada que cualquiera puede verificar con la clave pública para comprobar quién firmó y que nada cambió.
- [Fixture semántico común](../entradas/f/fixture-semantico-comun.md) — Un conjunto de entradas y salidas de referencia que todas las implementaciones deben cumplir igual.
- [Flujo](../entradas/f/flujo.md) — Una secuencia de datos que se procesan de uno en uno a medida que llegan.
- [Formatter](../entradas/f/formatter.md) — Una herramienta que ordena el aspecto del código (sangrías, espacios) con reglas fijas, para no discutirlo.
- [Fragmentación](../entradas/f/fragmentacion.md) — Dividir documentos en trozos del tamaño justo para buscarlos y entregárselos a un modelo.
- [Fragmento](../entradas/f/fragmento.md) — Un trozo de algo más grande: un pedazo de texto que se entrega a un sistema, o uno de los archivos en que se corta una aplicación para cargarla por partes.
- [Frontera](../entradas/f/frontera.md) — El punto donde cambian quién manda, qué significan las cosas, el rendimiento o el dueño.
- [Frontera entre capas](../entradas/f/frontera-entre-capas.md) — El punto donde el código compartido habla con el de una plataforma; cada cruce cuesta.
- [Fronteras entre modelos](../entradas/f/fronteras-entre-modelos.md) — Los puntos de un programa donde se mezclan estilos distintos (objetos, funciones, eventos) y hay que traducir.
- [Fuente única](../entradas/f/fuente-unica.md) — El lugar donde un dato se escribe una sola vez; todo lo demás lo enlaza o se genera de él.
- [Fuerzas del problema](../entradas/f/fuerzas-del-problema.md) — Las propiedades del problema (estado, tiempo, concurrencia…) que deben guiar qué estilo de programación elegir.
- [Funciones de orden superior](../entradas/f/funciones-de-orden-superior.md) — Funciones que reciben otras funciones o devuelven una, para que el comportamiento sea una pieza que se pasa.
- [Fusión de tres vías](../entradas/f/fusion-de-tres-vias.md) — Unir dos ramas comparando ambas con su ancestro común, para ver quién cambió qué.

## G

- [Garantía](../entradas/g/garantia.md) — Un compromiso verificable sobre qué hace una operación, incluso cuando algo falla.
- [Generación determinista](../entradas/g/generacion-determinista.md) — Un generador que, dada la misma entrada, produce siempre exactamente la misma salida.
- [Generador](../entradas/g/generador.md) — En pruebas por propiedades, el procedimiento que produce las entradas de prueba, con semilla para repetirlas.
- [Gestor de versiones](../entradas/g/gestor-de-versiones.md) — Una herramienta que instala y cambia entre versiones de un lenguaje, como Python o Node.
- [GitFlow](../entradas/g/gitflow.md) — Un modelo de ramas con una de desarrollo y otras de versión y corrección, pensado para software con varias versiones vivas.
- [Given-When-Then](../entradas/g/given-when-then.md) — Una forma de escribir un ejemplo: dado un contexto, cuando ocurre una acción, entonces se observa un resultado.
- [Granularidad de los enlaces](../entradas/g/granularidad-de-los-enlaces.md) — El nivel de detalle de lo que se enlaza en una trazabilidad: documentos enteros, secciones o frases.
- [GraphQL](../entradas/g/graphql.md) — Un lenguaje para pedir datos donde el cliente elige exactamente los campos que quiere recibir.
- [Gravedad de los datos](../entradas/g/gravedad-de-los-datos.md) — Las aplicaciones tienden a acercarse a donde están los datos, porque moverlos cuesta tiempo y dinero.
- [Grupo de control](../entradas/g/grupo-de-control.md) — La parte de la población que no recibe el cambio y se mide a la vez, para tener con qué comparar.
- [Guarda](../entradas/g/guarda.md) — Un límite en una métrica que no debe empeorar mientras se persigue otra, con umbral y responsable.
- [Guía práctica](../entradas/g/guia-practica.md) — Una página para lograr un objetivo concreto, que supone que ya sabes lo básico.

## H

- [Hallazgo](../entradas/h/hallazgo.md) — La descripción de un incumplimiento: qué criterio, dónde, cómo reproducirlo, a quién afecta y con qué evidencia.
- [Herencia](../entradas/h/herencia.md) — Que una clase reutilice y pueda sustituir a otra, quedando muy ligada a ella.
- [Herramientas](../entradas/h/herramientas.md) — Las funciones que un servidor ofrece y que un modelo puede decidir llamar.
- [Híbrido](../entradas/h/hibrido.md) — Combinar dos cosas distintas; en criptografía, un algoritmo clásico con uno nuevo para cubrir los riesgos de ambos.
- [Hilo](../entradas/h/hilo.md) — Una línea de ejecución dentro de un programa; los hilos de un mismo programa comparten su memoria.
- [Hipótesis de estado estable](../entradas/h/hipotesis-de-estado-estable.md) — La afirmación, con un umbral, de cómo se ve el sistema cuando funciona normal, para comprobar que sigue así durante un experimento.
- [Hipótesis falsable](../entradas/h/hipotesis-falsable.md) — Una afirmación con umbral y regla de decisión fijados antes de mirar, que un resultado podría desmentir.
- [Hipótesis rivales](../entradas/h/hipotesis-rivales.md) — Al menos dos explicaciones distintas de un fallo, planteadas a la vez, cada una con predicciones diferentes para poder descartarlas.
- [Historias de usuario](../entradas/h/historias-de-usuario.md) — Una unidad pequeña de valor, descrita en una tarjeta, conversada con el equipo y confirmada con una prueba.
- [Holgura](../entradas/h/holgura.md) — El tiempo que una tarea puede retrasarse sin atrasar todo el trabajo.
- [Huella](../entradas/h/huella.md) — Un valor calculado a partir del contenido de un archivo; si el contenido cambia, la huella cambia.

## I

- [IaaS](../entradas/i/iaas.md) — Alquilar máquinas, red y almacenamiento virtuales y encargarte tú de instalar y operar todo lo demás.
- [Idempotencia](../entradas/i/idempotencia.md) — Hacer la operación una vez o varias veces deja el mismo resultado. Permite reintentar sin miedo.
- [Idempotente](../entradas/i/idempotente.md) — Una operación que, si se repite una o mil veces, deja el mismo resultado que si se hubiera hecho una sola vez.
- [Identidad de una versión](../entradas/i/identidad-de-una-version.md) — Un identificador estable (etiqueta, commit o hash) que dice exactamente qué versión es.
- [Identificabilidad](../entradas/i/identificabilidad.md) — Qué tan posible es reconocer a una persona dentro de un conjunto de datos, sola o combinando datos.
- [Identificador de correlación](../entradas/i/identificador-de-correlacion.md) — Un código que acompaña a una operación para poder unir todos los registros que dejó en distintos lugares.
- [Implementaciones idiomáticas](../entradas/i/implementaciones-idiomaticas.md) — Una solución escrita con las costumbres propias del lenguaje o del estilo de programación, no traducida a la fuerza.
- [Incertidumbre](../entradas/i/incertidumbre.md) — Lo que no sabes y que sería relevante para decidir.
- [Incertidumbre residual](../entradas/i/incertidumbre-residual.md) — El rango de valores reales que todavía son compatibles con lo observado, expresado como intervalo.
- [Incompletitud](../entradas/i/incompletitud.md) — Falta decir qué debe hacer el sistema en una situación que sí puede ocurrir.
- [Índice como proyección](../entradas/i/indice-como-proyeccion.md) — Un índice es una copia ordenada de parte de los datos que acelera las búsquedas, pero cuesta mantenerla al día.
- [Índice que cubre](../entradas/i/indice-que-cubre.md) — Un índice que ya contiene todas las columnas que pide la consulta, así que el motor responde sin ir a leer la tabla.
- [Inferencia](../entradas/i/inferencia.md) — Una conclusión que sacas a partir de lo que observaste y de lo que supones.
- [Informe de decisión](../entradas/i/informe-de-decision.md) — El documento que cierra una comparación: qué se midió, qué se encontró, qué se decide y qué queda pendiente.
- [Informe de límites](../entradas/i/informe-de-limites.md) — La parte de un entregable que dice lo que se hizo, lo que no y lo que ninguna comprobación automática detecta.
- [Instancia](../entradas/i/instancia.md) — Una copia de la aplicación que está funcionando en este momento.
- [Instantánea](../entradas/i/instantanea.md) — Una copia de un resultado guardada para comparar exactamente en cada ejecución y detectar cambios no previstos.
- [Interbloqueo](../entradas/i/interbloqueo.md) — Varias tareas se esperan unas a otras, cada una reteniendo lo que otra necesita, y ninguna avanza.
- [Interfaz](../entradas/i/interfaz.md) — El punto donde dos partes intercambian información, control o responsabilidad.
- [Interfaz de secuencia](../entradas/i/interfaz-de-secuencia.md) — Las operaciones que ofrece una colección ordenada: acceso por posición, longitud, insertar, borrar.
- [Interferencia](../entradas/i/interferencia.md) — El efecto que tiene una carga de trabajo sobre otra porque comparten recursos y se estorban.
- [Invalidación](../entradas/i/invalidacion.md) — Borrar o actualizar un dato guardado en caché cuando el original cambió, para no servir un dato viejo.
- [Invariante](../entradas/i/invariante.md) — Algo que siempre debe ser cierto en ciertos puntos de un proceso o de la vida de un objeto.
- [Invariante del flujo](../entradas/i/invariante-del-flujo.md) — Una condición que debe cumplirse pase lo que pase, como que cada entrega quede registrada exactamente una vez.
- [Invariantes alrededor de transiciones](../entradas/i/invariantes-alrededor-de-transiciones.md) — Programar con estados cuidando lo que debe ser cierto antes y después de cada cambio de estado.
- [Inventario de diferencias](../entradas/i/inventario-de-diferencias.md) — Una tabla de las cosas que se comportan distinto entre plataformas, cada una con su causa y su decisión.
- [Inversión de prioridad](../entradas/i/inversion-de-prioridad.md) — Una tarea importante espera a una menos importante que tiene lo que necesita, y otra intermedia se le adelanta.
- [Inyección de fallas](../entradas/i/inyeccion-de-fallas.md) — Provocar a propósito una falla controlada para ver si el sistema la detecta y se recupera.
- [Inyección de fallos](../entradas/i/inyeccion-de-fallos.md) — Introducir un fallo deliberado en un sistema o en su modelo para observar si se detecta y cómo se recupera.
- [Issue](../entradas/i/issue.md) — Un problema que ya ocurrió y exige acción, con responsable, fecha y criterio de cierre.

## J

- [Job stories](../entradas/j/job-stories.md) — Un relato que parte de una situación, una motivación y un resultado buscado, sin depender de un tipo de usuario.
- [Journey de desarrollador](../entradas/j/journey-de-desarrollador.md) — El recorrido completo de una persona con una biblioteca, SDK o API, desde que la conoce hasta que la usa en producción.

## K

- [K-anonimato](../entradas/k/k-anonimato.md) — Que cada persona del conjunto de datos sea indistinguible de al menos k-1 más por sus datos de contexto.
- [Kappa de Cohen](../entradas/k/kappa-de-cohen.md) — Una medida de cuánto coinciden dos personas al clasificar lo mismo, descontando lo que coincidirían por azar.

## L

- [Language server protocol](../entradas/l/language-server-protocol.md) — Un protocolo común para que un editor y un servidor de lenguaje se entiendan; permite autocompletar y navegar el código en cualquier editor.
- [Lanzamiento por fases](../entradas/l/lanzamiento-por-fases.md) — Publicar una versión a una parte creciente de los usuarios en lugar de a todos de golpe.
- [Latencia](../entradas/l/latencia.md) — El tiempo que pasa entre que algo empieza y que llega el resultado.
- [Latencia de cola](../entradas/l/latencia-de-cola.md) — Qué tan lentas son las peticiones más lentas; se mide con un percentil alto como el p99.
- [Lector tolerante](../entradas/l/lector-tolerante.md) — Quien lee datos usa los campos que conoce e ignora los que no, para que nuevos campos no lo rompan.
- [Lectura obsoleta](../entradas/l/lectura-obsoleta.md) — Una lectura que devuelve un dato anterior a una escritura que ya se había confirmado.
- [Lectura partida](../entradas/l/lectura-partida.md) — Leer un valor y obtener una mezcla de dos escrituras distintas, porque otra tarea lo estaba cambiando.
- [Lenguaje ubicuo](../entradas/l/lenguaje-ubicuo.md) — El vocabulario que comparten las personas expertas del negocio y el equipo, usado igual en conversaciones y en el código.
- [Ley de Conway](../entradas/l/ley-de-conway.md) — Los sistemas terminan pareciéndose a la forma en que se comunica la organización que los construye.
- [Ley de Little](../entradas/l/ley-de-little.md) — En un sistema estable, cuántos elementos hay dentro es igual a cuántos llegan por segundo multiplicado por cuánto tardan en salir.
- [Límite declarado](../entradas/l/limite-declarado.md) — Decir de forma explícita lo que un trabajo no cubre ni demuestra.
- [Línea base](../entradas/l/linea-base.md) — Una versión acordada de los requisitos que sirve de referencia y solo cambia con una decisión formal.
- [Linter](../entradas/l/linter.md) — Una herramienta que revisa el código sin ejecutarlo y avisa de usos sospechosos o que rompen las convenciones.
- [Lista de permitidos](../entradas/l/lista-de-permitidos.md) — Lista cerrada de lo único que se acepta; todo lo que no esté en ella se rechaza, en lugar de intentar listar todo lo que está prohibido.
- [Lockfile](../entradas/l/lockfile.md) — Un archivo que fija exactamente qué versiones de las dependencias se instalaron, para repetir la instalación.
- [Lote](../entradas/l/lote.md) — Un grupo de elementos que se procesan juntos en una etapa.

## M

- [Maestro dorado](../entradas/m/maestro-dorado.md) — El registro de las salidas actuales de un programa, usado como referencia para detectar cambios.
- [Manifiesto](../entradas/m/manifiesto.md) — Una lista de elementos con su identificador y su huella, para verificar que un conjunto está completo y sin alterar.
- [Mantenimiento](../entradas/m/mantenimiento.md) — Corregir, adaptar y mejorar el software después de que ya está en uso; no es una etapa final, es parte de la vida del producto.
- [Mapa de contextos](../entradas/m/mapa-de-contextos.md) — El esquema de los contextos de un sistema y del tipo de relación entre cada par de ellos.
- [Máquina de estados](../entradas/m/maquina-de-estados.md) — Un modelo con un número finito de estados y reglas de qué evento lleva de uno a otro.
- [Marca de agua](../entradas/m/marca-de-agua.md) — El instante hasta el que se decide esperar a los datos que llegan tarde antes de cerrar una ventana de proceso.
- [Matriz de compatibilidad](../entradas/m/matriz-de-compatibilidad.md) — Una tabla de combinaciones que se prueban de verdad para saber qué funciona con qué.
- [Matriz de compromisos](../entradas/m/matriz-de-compromisos.md) — Una tabla que compara alternativas en cada criterio y muestra qué se gana y qué se pierde con cada una.
- [Matriz de soporte](../entradas/m/matriz-de-soporte.md) — La tabla de plataformas, versiones y escenarios que realmente se prueban, y por tanto se prometen.
- [Mecanismo](../entradas/m/mecanismo.md) — La explicación de cómo algo produce su efecto, paso a paso, no solo el nombre del fenómeno.
- [Metadata de proyecto](../entradas/m/metadata-de-proyecto.md) — Los datos declarados que describen un paquete: nombre, versión, dependencias y cómo construirlo.
- [Metadatos](../entradas/m/metadatos.md) — Datos que describen a otros datos, como el autor, la fecha o el tamaño de un archivo.
- [Metaprogramación](../entradas/m/metaprogramacion.md) — Escribir código que genera o modifica otro código, o que cambia el comportamiento del programa mientras corre.
- [Métrica contraria](../entradas/m/metrica-contraria.md) — Una medida que vigila el daño posible de perseguir una meta; si la meta premia el volumen, la contraria vigila la calidad.
- [Métrica de vanidad](../entradas/m/metrica-de-vanidad.md) — Un número que sube y se ve bien, pero que no cambia ninguna decisión si baja.
- [Métrica norte](../entradas/m/metrica-norte.md) — La medida única de resultado que resume el valor que se entrega y orienta las decisiones del equipo.
- [Métricas interpretadas](../entradas/m/metricas-interpretadas.md) — Mediciones que se reportan con su contexto: qué miden, con qué datos y qué límites tienen.
- [Migración](../entradas/m/migracion.md) — Un cambio ordenado y registrado en la estructura o en los datos de una base de datos.
- [Minimización](../entradas/m/minimizacion.md) — Recoger y guardar solo los datos que hacen falta para un fin declarado.
- [Mínimo necesario](../entradas/m/minimo-necesario.md) — Pedir solo el permiso o la información más pequeña sin la cual la función no puede hacerse.
- [Mínimo privilegio](../entradas/m/minimo-privilegio.md) — Dar a cada persona o programa solo los permisos que necesita para su tarea, y ninguno más.
- [Mirar los resultados](../entradas/m/mirar-los-resultados.md) — Revisar los datos de un experimento una y otra vez hasta que parezca que funciona; así se declaran ganadores falsos.
- [Modelo de amenazas](../entradas/m/modelo-de-amenazas.md) — Un mapa mantenido de qué hay que proteger, quién podría atacarlo, cómo y qué defensas existen.
- [Modelo de aplicación](../entradas/m/modelo-de-aplicacion.md) — Las reglas con que una plataforma crea, mantiene y termina el código en ejecución.
- [Modelo de información](../entradas/m/modelo-de-informacion.md) — La descripción de los datos que se guardan, sus claves y las reglas que deben cumplir.
- [Modelo de ingreso](../entradas/m/modelo-de-ingreso.md) — La regla que convierte el uso de un cliente en dinero: por usuario, por uso, suscripción plana.
- [Modelo incremental](../entradas/m/modelo-incremental.md) — Entregar el producto en partes utilizables, elegidas por valor y riesgo.
- [Modelo iterativo](../entradas/m/modelo-iterativo.md) — Trabajar en ciclos que repiten construir, mostrar y aprender, para corregir la dirección.
- [Modelo predictivo](../entradas/m/modelo-predictivo.md) — Planificar todo por fases (analizar, diseñar, construir, probar, entregar) con alcance, costo y plazo comprometidos de antemano.
- [Monolito](../entradas/m/monolito.md) — Un sistema que se publica como una sola unidad; no habla del tamaño sino de cómo se despliega.
- [Monolito modular](../entradas/m/monolito-modular.md) — Un monolito con módulos de fronteras estrictas que se podrían separar más adelante si hiciera falta.
- [MoSCoW](../entradas/m/moscow.md) — Una forma de priorizar: lo que debe estar, lo que debería, lo que podría y lo que no estará esta vez.
- [Mutación](../entradas/m/mutacion.md) — Un cambio malo que se introduce a propósito para comprobar si las pruebas lo detectan.
- [Mutante equivalente](../entradas/m/mutante-equivalente.md) — Un cambio que no altera ningún resultado observable, así que ninguna prueba podría detectarlo.

## N

- [N+1](../entradas/n/n-mas-1.md) — Una lista de N elementos que provoca N consultas más la primera, en lugar de traerlo todo de una vez.
- [Necesidades](../entradas/n/necesidades.md) — El resultado que una persona busca, dicho desde su punto de vista y sin nombrar la solución.
- [Negociación por intereses](../entradas/n/negociacion-por-intereses.md) — Negociar a partir de las razones detrás de cada posición, no de las posiciones mismas.
- [Nodo completo](../entradas/n/nodo-completo.md) — Un nodo de un árbol de métricas con nombre, fórmula, responsable y la decisión que informa.
- [Nombre accesible](../entradas/n/nombre-accesible.md) — El texto con el que un lector de pantalla anuncia un control, calculado a partir de su etiqueta o su contenido; si falta, la persona oye solo «botón».
- [Nonce](../entradas/n/nonce.md) — Un valor al azar que se usa una sola vez para que un documento firmado de una sesión anterior no sirva en la sesión de hoy.
- [Normalización](../entradas/n/normalizacion.md) — Llevar los datos a una forma estándar para poder compararlos o guardarlos sin duplicados.
- [Normalización Unicode](../entradas/n/normalizacion-unicode.md) — Convertir un texto a una forma canónica para que letras que se ven iguales se comparen como iguales.

## O

- [Objetivo de punto de recuperación](../entradas/o/objetivo-de-punto-de-recuperacion.md) — Cuántos datos como máximo aceptas perder tras una falla, medido en tiempo (RPO).
- [Obligaciones externas](../entradas/o/obligaciones-externas.md) — Exigencias de una ley, un contrato o una norma que el equipo no puede negociar como una preferencia.
- [Observabilidad](../entradas/o/observabilidad.md) — La capacidad de explicar lo que pasa dentro de un sistema a partir de lo que emite, incluso ante preguntas no previstas.
- [Observación](../entradas/o/observacion.md) — El registro de lo que ocurrió, con el método usado y su límite.
- [Obsolescencia](../entradas/o/obsolescencia.md) — Que algo deje de ser soportado o útil porque el entorno cambió o el fabricante lo abandonó.
- [Offline-first](../entradas/o/offline-first.md) — Diseñar para que la aplicación funcione con lo guardado localmente y la red solo sincronice después.
- [OpenAPI](../entradas/o/openapi.md) — Un formato para describir una API web: rutas, parámetros, respuestas y formatos de los datos.
- [Operabilidad](../entradas/o/operabilidad.md) — Qué tan fácil es que otras personas, distintas de quienes lo construyeron, mantengan un dispositivo durante toda su vida útil.
- [Operación](../entradas/o/operacion.md) — Una acción que el sistema ejecuta, o la actividad diaria de mantener un servicio funcionando.
- [Operaciones idempotentes](../entradas/o/operaciones-idempotentes.md) — Operaciones cuyo efecto es el mismo si se aplican una o varias veces.
- [Oportunidades](../entradas/o/oportunidades.md) — Un problema o necesidad con tamaño estimado, consecuencia medible y una ventana en la que vale la pena actuar.
- [Oráculo](../entradas/o/oraculo.md) — El mecanismo que decide si el resultado de una prueba es el correcto.
- [Orden de volatilidad](../entradas/o/orden-de-volatilidad.md) — Regla de recoger primero las pruebas que antes desaparecen, como la memoria, y después las que duran más, como el disco.
- [Orden e iteración](../entradas/o/orden-e-iteracion.md) — En qué orden entrega sus elementos una colección al recorrerla y qué garantías da sobre ello.
- [Outbox transaccional](../entradas/o/outbox-transaccional.md) — Guardar los mensajes a enviar en la misma base de datos y transacción que el cambio, para no perder ni duplicar.

## P

- [PaaS](../entradas/p/paas.md) — Alquilar un entorno ya gestionado donde subes tu código sin administrar el sistema operativo.
- [Página](../entradas/p/pagina.md) — El bloque de tamaño fijo (por ejemplo 4 096 bytes) con el que una base lee y escribe en disco; aunque cambies un solo dato, se reescribe la página entera.
- [Paginación por clave](../entradas/p/paginacion-por-clave.md) — Entregar una lista por trozos diciendo «dame lo que viene después de este elemento», en vez de «sáltate tantos»; el costo no sube a medida que avanzas.
- [Paquete de evidencia](../entradas/p/paquete-de-evidencia.md) — El conjunto de datos que prueba cómo se construyó, verificó y aprobó una versión.
- [Paquete del dispositivo](../entradas/p/paquete-del-dispositivo.md) — Un documento que reúne las decisiones clave de un dispositivo: identidad, versiones, reversión, claves y límites.
- [Paridad de entornos](../entradas/p/paridad-de-entornos.md) — Qué tan parecidos son los entornos (desarrollo, pruebas, producción) en versiones y configuración.
- [Partición](../entradas/p/particion.md) — Una parte de un conjunto mayor tratada como unidad: de datos, de disco o de un grupo de nodos.
- [Pasarela](../entradas/p/pasarela.md) — Un equipo que conecta dispositivos de una red local con una más grande, traduciendo protocolos.
- [Patrones de reparación](../entradas/p/patrones-de-reparacion.md) — Movimientos repetibles para arreglar una frase de requisito: cuantificar, acotar, completar y nombrar el sujeto.
- [Peor caso de ejecución](../entradas/p/peor-caso-de-ejecucion.md) — La cota máxima de tiempo que una tarea puede tardar en el peor escenario, imprescindible en sistemas de tiempo real.
- [Percentil](../entradas/p/percentil.md) — El valor bajo el cual queda una proporción dada de las mediciones; el p95 deja por debajo el 95 %.
- [Perfil como hipótesis](../entradas/p/perfil-como-hipotesis.md) — Leer un perfil de rendimiento como una pista de dónde mirar, no como la prueba de la causa.
- [Perfil de operaciones](../entradas/p/perfil-de-operaciones.md) — La descripción de qué operaciones hará un programa sobre una estructura y con qué frecuencia.
- [Pipeline](../entradas/p/pipeline.md) — Una cadena donde la salida de cada etapa es la entrada de la siguiente.
- [PKCE](../entradas/p/pkce.md) — Un truco del inicio de sesión que impide que alguien que vio el código de paso lo use: la aplicación guarda un secreto de un solo uso que solo ella conoce y lo demuestra al canjear el código.
- [Plan](../entradas/p/plan.md) — El cálculo previo de las acciones necesarias para llevar lo que existe a lo que se declaró, antes de aplicarlas.
- [Plan de ejecución](../entradas/p/plan-de-ejecucion.md) — La secuencia de pasos que la base de datos elige para resolver una consulta.
- [Planificador](../entradas/p/planificador.md) — La parte del sistema que decide qué hilo o tarea se ejecuta ahora.
- [Plataforma](../entradas/p/plataforma.md) — Capacidades, reglas e interfaces con su operación, para que otros construyan encima.
- [Plataforma mínima](../entradas/p/plataforma-minima.md) — El conjunto acotado de capacidades que una plataforma puede ofrecer y sostener con evidencia.
- [Poda segura](../entradas/p/poda-segura.md) — Descartar una rama completa de búsqueda sin explorarla, habiendo demostrado que no puede contener la mejor solución.
- [Política como código](../entradas/p/politica-como-codigo.md) — Una regla escrita de modo que una herramienta pueda comprobarla sola, en cada cambio.
- [Portabilidad](../entradas/p/portabilidad.md) — Poder ejecutar el mismo software en otro entorno y obtener el mismo resultado.
- [Portafolio](../entradas/p/portafolio.md) — El conjunto de aplicaciones que una institución mantiene.
- [Poscondición](../entradas/p/poscondicion.md) — Lo que una operación garantiza al terminar, siempre que se cumplieron sus condiciones de entrada.
- [Postcondición](../entradas/p/postcondicion.md) — Lo que una operación asegura al finalizar si se cumplió su precondición.
- [Postmortem sin culpa](../entradas/p/postmortem-sin-culpa.md) — Revisar un incidente asumiendo que cada persona actuó con la información que tenía, para mejorar el sistema y no culpar.
- [Potencia](../entradas/p/potencia.md) — La probabilidad de detectar un efecto que sí existe.
- [Precedencia](../entradas/p/precedencia.md) — El orden en que se consultan las fuentes de configuración cuando hay varias para el mismo valor.
- [Precisión](../entradas/p/precision.md) — Qué tan exacta es una medida o, en un aviso, qué proporción de lo que marcó era realmente un caso.
- [Precondición](../entradas/p/precondicion.md) — Lo que debe ser cierto al llamar a una operación; si no se cumple, el defecto es de quien llama.
- [Preguntas críticas](../entradas/p/preguntas-criticas.md) — Preguntas cuya respuesta desfavorable cambiaría o cancelaría una decisión; se contestan primero.
- [Preguntas de investigación](../entradas/p/preguntas-de-investigacion.md) — Preguntas de una entrevista que piden a la persona contar episodios concretos, no opiniones.
- [Preguntas sobre el pasado](../entradas/p/preguntas-sobre-el-pasado.md) — Preguntas que piden describir algo que la persona hizo en una situación real, en vez de lo que haría.
- [Presupuesto](../entradas/p/presupuesto.md) — Un límite que se mide y que tiene una acción asociada si se supera: de error, de tiempo, de costo.
- [Presupuesto de error](../entradas/p/presupuesto-de-error.md) — La cantidad de fallo que un objetivo de servicio permite en su ventana; mientras sobra, se puede innovar.
- [Presupuesto de fotograma](../entradas/p/presupuesto-de-fotograma.md) — El tiempo que hay para preparar cada imagen de una pantalla; a 60 imágenes por segundo son unos 16 milisegundos.
- [Presupuesto de recursos](../entradas/p/presupuesto-de-recursos.md) — Los límites medibles de tiempo de respuesta, energía y memoria que un dispositivo no debe superar.
- [Presupuesto de reintentos](../entradas/p/presupuesto-de-reintentos.md) — Un tope global a la fracción de peticiones que pueden reintentarse, para que los reintentos no hundan al servicio.
- [Presupuesto de rendimiento](../entradas/p/presupuesto-de-rendimiento.md) — Un límite medible sobre algo que el usuario nota, como el tiempo de carga, con una acción si se supera.
- [Primera divergencia](../entradas/p/primera-divergencia.md) — El primer punto donde un caso sano y uno con falla dejan de ser iguales; ahí suele estar la causa.
- [Problemas](../entradas/p/problemas.md) — Una brecha entre lo que una persona intenta lograr y lo que consigue, con una consecuencia real.
- [Procedencia](../entradas/p/procedencia.md) — El registro de quién construyó algo, con qué fuente y qué materiales, para poder confiar en su origen.
- [Procedimientos de verificación](../entradas/p/procedimientos-de-verificacion.md) — La descripción de qué se ejecuta, con qué datos y qué resultado se espera para dar algo por correcto.
- [Proceso](../entradas/p/proceso.md) — Un programa en ejecución, con su propia memoria y sus propios recursos.
- [Producción](../entradas/p/produccion.md) — Lo que el equipo entrega y se puede contar (líneas, funciones, tareas); no mide si sirvió.
- [Promoción](../entradas/p/promocion.md) — Avanzar el mismo artefacto de una etapa a la siguiente sin volver a construirlo.
- [Pronóstico por simulación](../entradas/p/pronostico-por-simulacion.md) — Repetir muchas veces un cálculo con datos aleatorios y mirar la distribución de resultados posibles.
- [Propiedad](../entradas/p/propiedad.md) — Una afirmación que debe cumplirse para cualquier entrada, y que se prueba con muchos casos generados.
- [Propietario de código](../entradas/p/propietario-de-codigo.md) — La persona o el equipo responsable de una parte del repositorio, a quien se pide revisar sus cambios.
- [Propuesta de valor](../entradas/p/propuesta-de-valor.md) — Una promesa concreta del progreso que una persona logra con tu producto en su trabajo.
- [Protocolos de mensajes](../entradas/p/protocolos-de-mensajes.md) — El acuerdo sobre la forma y el significado de los mensajes que se intercambian dos partes.
- [Proveniencia de datos](../entradas/p/proveniencia-de-datos.md) — El registro de dónde viene un dato y por qué transformaciones pasó.
- [Proxy](../entradas/p/proxy.md) — Un sustituto con la misma interfaz que controla el acceso al objeto real.
- [Prueba de caracterización](../entradas/p/prueba-de-caracterizacion.md) — Una prueba que fija lo que el código hace hoy, sea o no correcto, para poder cambiarlo con red de seguridad.
- [Prueba de contrato](../entradas/p/prueba-de-contrato.md) — Una prueba escrita contra una interfaz y ejecutada contra cada implementación para ver que todas cumplen lo mismo.
- [Prueba de regresión](../entradas/p/prueba-de-regresion.md) — Una prueba que falla con el defecto original y pasa con la corrección, y se queda para que no vuelva.
- [Prueba de restauración](../entradas/p/prueba-de-restauracion.md) — Restaurar una copia de seguridad en un entorno aparte y comprobar que realmente sirve.
- [Prueba de trabajo](../entradas/p/prueba-de-trabajo.md) — En una cadena de bloques, un cálculo costoso que hay que resolver para que un bloque sea válido.
- [Prueba discriminante](../entradas/p/prueba-discriminante.md) — Un experimento u observación cuyo resultado separa unas explicaciones de otras.
- [Prueba inestable](../entradas/p/prueba-inestable.md) — Una prueba que a veces pasa y a veces falla sin que cambie nada en el código.
- [Punto ciego](../entradas/p/punto-ciego.md) — Una familia de cambios que ninguna regla o prueba detecta.
- [Punto de control](../entradas/p/punto-de-control.md) — El estado mínimo guardado de forma duradera que permite reanudar un trabajo largo sin empezar de cero.
- [Punto de extensión](../entradas/p/punto-de-extension.md) — Un lugar previsto de un sistema donde se pueden añadir variantes o complementos sin modificarlo.
- [Punto de no retorno](../entradas/p/punto-de-no-retorno.md) — El paso de una migración desde el cual volver atrás exige recuperar una copia anterior.
- [Punto de sensibilidad](../entradas/p/punto-de-sensibilidad.md) — Un dato cuyo cambio pequeño cambia la decisión o el resultado de forma importante.
- [Puntuación de mutación](../entradas/p/puntuacion-de-mutacion.md) — La fracción de cambios malos inyectados que las pruebas lograron detectar.

## R

- [Radio de daño](../entradas/r/radio-de-dano.md) — Todo a lo que se podría acceder si alguien roba una credencial.
- [Radio de explosión](../entradas/r/radio-de-explosion.md) — Todo lo que algo puede dañar si sale mal.
- [Radio de impacto](../entradas/r/radio-de-impacto.md) — La fracción de clientes que se ve afectada por un fallo o un cambio.
- [Raíz de confianza](../entradas/r/raiz-de-confianza.md) — La clave o dato que quien verifica da por bueno sin comprobarlo; de él cuelga toda la cadena de confianza.
- [Rama por abstracción](../entradas/r/rama-por-abstraccion.md) — Cambiar una pieza por otra poniendo primero una capa intermedia, sin romper el programa mientras dura el cambio.
- [Rareza heredada](../entradas/r/rareza-heredada.md) — Un comportamiento extraño y no documentado del código existente que alguien podría estar usando.
- [Razón de contraste](../entradas/r/razon-de-contraste.md) — Una medida de qué tan distinguibles son dos colores; importa para que el texto sea legible.
- [Rebase](../entradas/r/rebase.md) — Volver a aplicar tus cambios sobre otra base, creando commits nuevos con la historia reescrita.
- [Receptor idempotente](../entradas/r/receptor-idempotente.md) — Quien recibe mensajes y, si le llega el mismo dos veces, no repite el efecto.
- [Rechazo implícito](../entradas/r/rechazo-implicito.md) — Devolver un valor distinto en vez de un error cuando algo falla, para no revelar nada a un atacante.
- [Recomendación condicionada](../entradas/r/recomendacion-condicionada.md) — Una conclusión que dice «haz esto si se cumple tal condición, y si no, esto otro».
- [Reconciliación](../entradas/r/reconciliacion.md) — Comparar de forma periódica dos registros del mismo hecho para detectar y corregir diferencias.
- [Reconstrucción de la solución](../entradas/r/reconstruccion-de-la-solucion.md) — Recuperar qué decisiones llevaron a un resultado a partir de lo que quedó registrado.
- [Reconstrucción independiente](../entradas/r/reconstruccion-independiente.md) — Construir el mismo artefacto desde la fuente por otra persona o sistema para ver si sale idéntico.
- [Recuperación](../entradas/r/recuperacion.md) — Volver a poner un servicio en marcha tras una falla, o buscar y traer información relevante para un modelo.
- [Recurso](../entradas/r/recurso.md) — Algo con identidad propia que el sistema puede nombrar y sobre lo que se puede actuar, como un pedido o un usuario.
- [Reducción por dimensiones](../entradas/r/reduccion-por-dimensiones.md) — Quitar una variable a la vez de un fallo para encontrar el caso más pequeño que lo sigue provocando.
- [Refactorización](../entradas/r/refactorizacion.md) — Mejorar la estructura interna del código sin cambiar lo que hace por fuera.
- [Referencia](../entradas/r/referencia.md) — Una descripción completa y neutral de cómo funciona algo, para consultar, no para aprender desde cero.
- [Reflujo](../entradas/r/reflujo.md) — Que el contenido se reacomode al ancho que hay, sin obligar a desplazarse a los lados además de hacia abajo, aunque se amplíe mucho el texto.
- [Reformular como problema](../entradas/r/reformular-como-problema.md) — Pasar de un pedido a un enunciado claro: quién, qué intenta lograr, qué se lo impide y con qué consecuencia.
- [Registro de auditoría](../entradas/r/registro-de-auditoria.md) — El historial de quién hizo qué, sobre qué y cuándo, que no se puede alterar.
- [Registro de cambios](../entradas/r/registro-de-cambios.md) — El documento para personas que cuenta qué cambió en cada versión.
- [Registro de decisiones](../entradas/r/registro-de-decisiones.md) — Un documento breve con contexto, opciones, decisión, responsable y fecha, para saber por qué se hizo algo.
- [Registro de esquemas](../entradas/r/registro-de-esquemas.md) — Un servicio que guarda las versiones de cada formato de datos y comprueba que los cambios sean compatibles.
- [Registro encadenado](../entradas/r/registro-encadenado.md) — Un registro donde cada entrada incluye la huella de la anterior, así que alterar una se nota en todas las siguientes.
- [Regla](../entradas/r/regla.md) — Una afirmación condicional: si pasa tal cosa, entonces debe pasar tal otra.
- [Regla de decisión](../entradas/r/regla-de-decision.md) — El procedimiento con que un proyecto acepta o rechaza una propuesta.
- [Regla de negocio](../entradas/r/regla-de-negocio.md) — Una decisión de la organización, independiente del sistema, sobre qué se acepta, cómo se calcula o qué se permite.
- [Regla entre campos](../entradas/r/regla-entre-campos.md) — Una condición que relaciona dos o más campos del mismo documento, como que la fecha de fin no sea anterior a la de inicio.
- [Reglas de parada](../entradas/r/reglas-de-parada.md) — El procedimiento que decide, después de cada observación, si seguir, detener por inutilidad o detener por éxito.
- [Regresión](../entradas/r/regresion.md) — Perder algo que antes funcionaba.
- [Regresión a la media](../entradas/r/regresion-a-la-media.md) — Los casos extremos de una medición con ruido tienden a acercarse al promedio la vez siguiente, sin que nada haya cambiado.
- [Reintentos](../entradas/r/reintentos.md) — Repetir una llamada que falló esperando que la falla fuera pasajera.
- [Relación](../entradas/r/relacion.md) — Un conjunto de pares que conecta elementos de dos conjuntos.
- [Release candidate](../entradas/r/release-candidate.md) — Una versión que podría publicarse tal cual si no aparece ningún problema en las últimas pruebas.
- [Relevo](../entradas/r/relevo.md) — El traspaso de la guardia de una persona a otra, junto con lo que está abierto y lo que ya se probó.
- [Relleno por lotes](../entradas/r/relleno-por-lotes.md) — Actualizar muchas filas en pedazos pequeños y repetibles para no bloquear la base de datos.
- [Rendimiento](../entradas/r/rendimiento.md) — La cantidad de trabajo atendido por unidad de tiempo, como peticiones por segundo.
- [Replicación asíncrona](../entradas/r/replicacion-asincrona.md) — Copiar los datos a otras máquinas sin esperar su confirmación; es rápido, pero una caída puede perder lo último.
- [Reproducción](../entradas/r/reproduccion.md) — Volver a provocar un fallo a voluntad, o volver a ejecutar algo para obtener lo mismo.
- [Reproducción determinista](../entradas/r/reproduccion-determinista.md) — Fijar todas las variables que influyen en un fallo para poder provocarlo igual cada vez.
- [Reproducibilidad](../entradas/r/reproducibilidad.md) — Obtener el mismo resultado con el mismo código y los mismos datos.
- [Reproducibilidad entre sistemas](../entradas/r/reproducibilidad-entre-sistemas.md) — Que el mismo código y datos produzcan el mismo resultado aunque se ejecuten en máquinas distintas.
- [Requisito funcional](../entradas/r/requisito-funcional.md) — Lo que el sistema debe hacer ante un estímulo y bajo una condición, de forma observable.
- [Requisitos de datos](../entradas/r/requisitos-de-datos.md) — Las condiciones sobre qué datos se guardan, por cuánto tiempo, quién accede y cómo se borran.
- [Resolución](../entradas/r/resolucion.md) — Llegar a una respuesta concreta: de un nombre a su dirección, de un conflicto a una decisión, de una dependencia a una versión.
- [Resolución por path](../entradas/r/resolucion-por-path.md) — El mecanismo con que la terminal decide qué programa ejecutar cuando escribes un nombre, buscando en una lista de carpetas.
- [Responsabilidad compartida](../entradas/r/responsabilidad-compartida.md) — El reparto de qué seguridad y operación toca al proveedor y cuál al cliente.
- [Restricciones](../entradas/r/restricciones.md) — Una decisión ya tomada o una condición externa que descarta alternativas sin discutirlas.
- [Resultado](../entradas/r/resultado.md) — El cambio observable en quien usa el producto o en su organización; es lo que de verdad importa.
- [Resultados deseados](../entradas/r/resultados-deseados.md) — Lo que la persona quiere lograr, con dirección de mejora y una forma de medirlo.
- [Retención](../entradas/r/retencion.md) — Cuánto tiempo se conserva cada tipo de dato antes de borrarlo.
- [Retención por cohorte](../entradas/r/retencion-por-cohorte.md) — De las personas que empezaron en un mismo periodo, qué fracción sigue usando el producto después.
- [Retiro](../entradas/r/retiro.md) — Quitar de forma controlada una capacidad, sus dependencias y sus datos al final de su vida útil.
- [Retroalimentación](../entradas/r/retroalimentacion.md) — Información que vuelve a quien actuó a tiempo para cambiar lo que hará después.
- [Retroalimentación con uso real](../entradas/r/retroalimentacion-con-uso-real.md) — Lo que se aprende del producto observando a personas que lo usan de verdad.
- [Retroceso](../entradas/r/retroceso.md) — Las acciones que devuelven el sistema al estado anterior a un paso.
- [Retroceso exponencial](../entradas/r/retroceso-exponencial.md) — Esperar cada vez más entre reintentos, duplicando el plazo, para no ahogar al servicio.
- [Retrospectiva](../entradas/r/retrospectiva.md) — Una reunión periódica para revisar cómo trabajó el equipo y acordar cambios que se puedan comprobar.
- [Retrospectiva basada en evidencia](../entradas/r/retrospectiva-basada-en-evidencia.md) — Cerrar una comparación con lo que realmente se midió y observó, no con opiniones.
- [Reversibilidad](../entradas/r/reversibilidad.md) — Cuánto cuesta deshacer una decisión; las fáciles de revertir se pueden tomar más rápido.
- [Revisión independiente](../entradas/r/revision-independiente.md) — Una evaluación hecha por alguien que no participó en el trabajo ni tiene interés en el resultado.
- [Revisión por muestreo](../entradas/r/revision-por-muestreo.md) — Comprobar un subconjunto elegido de afirmaciones de un documento para estimar la calidad del resto.
- [Revisión por pares](../entradas/r/revision-por-pares.md) — Una lectura estructurada hecha por personas con criterios distintos para encontrar defectos antes de publicar.
- [Revocación](../entradas/r/revocacion.md) — Retirar algo que se había concedido, como un permiso, una clave o un certificado.
- [Riesgo](../entradas/r/riesgo.md) — Un evento incierto que, si ocurre, afecta lo que se persigue.
- [Rotación](../entradas/r/rotacion.md) — El orden en que las personas del equipo se turnan para estar de guardia.
- [Rúbrica de investigabilidad](../entradas/r/rubrica-de-investigabilidad.md) — Criterios con los que dos personas deciden de forma independiente si un problema se puede investigar.
- [Runbook](../entradas/r/runbook.md) — Un procedimiento paso a paso para una situación conocida, que se puede seguir sin conocer el sistema.
- [Runtime](../entradas/r/runtime.md) — Todo lo que ayuda a ejecutar un programa mientras corre: memoria, bibliotecas, planificación.
- [Runtime e implementación](../entradas/r/runtime-e-implementacion.md) — La versión del lenguaje, su intérprete y las bibliotecas son tres cosas distintas que conviene fijar por separado.
- [Ruta crítica](../entradas/r/ruta-critica.md) — La cadena más larga de pasos dependientes; determina cuánto tarda todo.

## S

- [SaaS](../entradas/s/saas.md) — Software como servicio: el proveedor opera toda la aplicación y tú solo la usas.
- [Saga](../entradas/s/saga.md) — Una secuencia de pasos locales, cada uno con su compensación, para lograr algo que atraviesa varios servicios.
- [Salida accesible](../entradas/s/salida-accesible.md) — Que lo que un programa muestra al desarrollador (errores, trazas) se pueda leer también con lector de pantalla o sin color.
- [Sandbox](../entradas/s/sandbox.md) — Una caja de arena: un aislamiento que impide que una aplicación toque lo que no le corresponde.
- [Sdk](../entradas/s/sdk.md) — Un paquete con herramientas, bibliotecas y documentación para integrarse con un servicio o una plataforma.
- [Sección crítica](../entradas/s/seccion-critica.md) — Un tramo de código que toca datos compartidos y que solo una tarea a la vez puede ejecutar.
- [Secreto](../entradas/s/secreto.md) — Un dato cuya divulgación permitiría una acción no autorizada, como una contraseña o una clave.
- [Secuencia](../entradas/s/secuencia.md) — Una serie ordenada de elementos o de números que no se repiten, según el contexto.
- [Segmentación por necesidad](../entradas/s/segmentacion-por-necesidad.md) — Agrupar a las personas por el trabajo que quieren hacer y su contexto, no por edad o cargo.
- [Segmento inicial](../entradas/s/segmento-inicial.md) — El primer grupo concreto al que se dirige una propuesta, elegido por la necesidad que nadie cubre.
- [Selección parcial](../entradas/s/seleccion-parcial.md) — Obtener solo una parte del orden, como los k mayores, sin ordenar toda la colección.
- [Selectividad](../entradas/s/selectividad.md) — La fracción de filas que deja pasar una condición; si deja pocas, un índice ayuda.
- [Semántica antes que sintaxis](../entradas/s/semantica-antes-que-sintaxis.md) — Para comparar dos soluciones, primero comprobar que hacen lo mismo, y recién después compararlas por cómo se ven.
- [Semánticas de entrega](../entradas/s/semanticas-de-entrega.md) — Lo que se promete sobre cuántas veces llega un mensaje: como máximo una vez (puede perderse), al menos una vez (puede repetirse) o exactamente una vez (muy difícil de lograr).
- [Semilla](../entradas/s/semilla.md) — El valor inicial de un generador de azar que permite repetir exactamente la misma secuencia.
- [Semver](../entradas/s/semver.md) — Una convención para numerar versiones (mayor.menor.parche) que indica si un cambio rompe o no la compatibilidad.
- [Sensibilidad](../entradas/s/sensibilidad.md) — Cuánto cambia el resultado de un modelo al mover un supuesto mientras los demás quedan fijos.
- [Separación de funciones](../entradas/s/separacion-de-funciones.md) — Que ninguna persona pueda completar sola una actividad crítica de principio a fin.
- [Serie temporal](../entradas/s/serie-temporal.md) — La secuencia de valores medidos a lo largo del tiempo para una combinación concreta de etiquetas de una métrica.
- [Servicio](../entradas/s/servicio.md) — Un programa que atiende a otros programas, o una prestación que se ofrece a clientes.
- [Sesgo de escritura](../entradas/s/sesgo-de-escritura.md) — Dos transacciones leen lo mismo y escriben cosas distintas que juntas rompen una regla, sin que ninguna lo note.
- [Sesgo de versiones](../entradas/s/sesgo-de-versiones.md) — Conviven versiones distintas en uso porque hay clientes que tardan mucho en actualizarse.
- [Seudonimización](../entradas/s/seudonimizacion.md) — Cambiar un identificador (nombre, correo) por un seudónimo; se puede revertir si se tiene la tabla aparte.
- [SLI](../entradas/s/sli.md) — Un número que mide un aspecto del servicio que le importa a quien lo usa, como la proporción de respuestas correctas.
- [Slice reusable](../entradas/s/slice-reusable.md) — Una capacidad pequeña extraída de un sistema que se puede usar de forma independiente en otro.
- [SLO](../entradas/s/slo.md) — El valor objetivo que se fija para un SLI durante un periodo, por ejemplo 99,9 % en 30 días.
- [Sobreasignación](../entradas/s/sobreasignacion.md) — Prometer más recursos que los que existen, apostando a que no todos los usarán a la vez.
- [Solicitud de cambio](../entradas/s/solicitud-de-cambio.md) — La propuesta registrada de modificar algo acordado, con motivo, alcance y decisión.
- [Sonda](../entradas/s/sonda.md) — Una entrada elegida porque suele revelar defectos conocidos.
- [Spec-anchored](../entradas/s/spec-anchored.md) — La especificación como documento vivo que se mantiene junto al código a lo largo de su vida.
- [Spec-as-source](../entradas/s/spec-as-source.md) — La especificación como único documento que se edita; el código se genera a partir de ella.
- [Spec-first](../entradas/s/spec-first.md) — Escribir la especificación antes de implementar y usarla como guía, sin mantenerla después.
- [Squash](../entradas/s/squash.md) — Unir todos los cambios de una rama en un solo commit al integrarla.
- [SSRF](../entradas/s/ssrf.md) — Fallo en el que el servidor, con su acceso a la red interna, es engañado para pedir una dirección que la persona que lo usa no podría alcanzar por sí misma.
- [Subida reanudable](../entradas/s/subida-reanudable.md) — Una subida de archivo que, si se corta, puede continuar desde donde quedó en vez de empezar otra vez.
- [Subproblemas superpuestos](../entradas/s/subproblemas-superpuestos.md) — Cuando al resolver un problema los mismos subproblemas aparecen una y otra vez, conviene guardar sus resultados.
- [Subtipado conductual](../entradas/s/subtipado-conductual.md) — Que una subclase pueda reemplazar a su clase base sin romper lo que el resto del programa espera.
- [Sujeto](../entradas/s/sujeto.md) — La persona, programa o cosa a la que se refiere una afirmación de seguridad.
- [Supply chain mínima](../entradas/s/supply-chain-minima.md) — La versión más pequeña de la cadena de suministro de software: lo mínimo que hay que controlar y registrar.
- [Supuestos](../entradas/s/supuestos.md) — Creencias sobre personas, mercado o tecnología que deben ser ciertas para que la idea funcione y que aún no se comprobaron.

## T

- [Tablas de decisión](../entradas/t/tablas-de-decision.md) — Una tabla que lista las combinaciones de condiciones con la acción de cada una, para no olvidar casos.
- [Tamaño del mercado](../entradas/t/tamano-del-mercado.md) — Cuántas personas o cuánto dinero hay detrás de un segmento, con el método usado para estimarlo.
- [Tarea](../entradas/t/tarea.md) — Una acción con verbo y resultado que alguien necesita completar.
- [Tarea de regresión](../entradas/t/tarea-de-regresion.md) — Una tarea de evaluación creada a partir de un fallo ya diagnosticado para que no vuelva a pasar.
- [Tarea útil](../entradas/t/tarea-util.md) — El evento que prueba que la persona logró lo que buscaba, como una entrega aceptada.
- [Técnicas de detección](../entradas/t/tecnicas-de-deteccion.md) — Procedimientos para buscar un tipo concreto de defecto en una especificación.
- [Temporizador de vigilancia](../entradas/t/temporizador-de-vigilancia.md) — Un reloj que reinicia el dispositivo si el programa se cuelga y deja de avisarle que sigue vivo.
- [Terminación](../entradas/t/terminacion.md) — La propiedad de un algoritmo de acabar siempre, para cualquier entrada.
- [Throughput](../entradas/t/throughput.md) — La cantidad de trabajo completado por unidad de tiempo, como peticiones atendidas por segundo.
- [Tiempo agotado ambiguo](../entradas/t/tiempo-agotado-ambiguo.md) — Pasó el tiempo sin respuesta y no sabes si la operación se hizo o no.
- [Time to first success](../entradas/t/time-to-first-success.md) — El tiempo que tarda una persona nueva en lograr su primer resultado funcionando.
- [Timeout](../entradas/t/timeout.md) — El tiempo máximo que se espera una respuesta antes de rendirse.
- [Tipos de evidencia](../entradas/t/tipos-de-evidencia.md) — Una clasificación de la evidencia según su origen: lo que dijeron, lo que hicieron, lo que comprometieron o lo que quedó registrado.
- [Tolerancia de reloj](../entradas/t/tolerancia-de-reloj.md) — Margen de segundos que se acepta entre el reloj de quien emitió un mensaje y el de quien lo recibe; si es grande, un mensaje robado sirve durante más tiempo.
- [Trabajador](../entradas/t/trabajador.md) — Un proceso o hilo que toma trabajos de una cola y los ejecuta.
- [Trabajos por hacer](../entradas/t/trabajos-por-hacer.md) — El progreso que una persona intenta lograr en una circunstancia concreta, más allá del producto que usa.
- [Transacción](../entradas/t/transaccion.md) — Un conjunto de operaciones que se aplican enteras o no se aplican.
- [Traza](../entradas/t/traza.md) — El registro ordenado del recorrido de algo por un sistema.
- [Trazabilidad](../entradas/t/trazabilidad.md) — Poder seguir un artefacto hacia su origen y hacia sus consecuencias.
- [Trazabilidad bidireccional](../entradas/t/trazabilidad-bidireccional.md) — Poder ir de un requisito a lo que lo implementa y probarlo, y también al revés.
- [Trazas comparables](../entradas/t/trazas-comparables.md) — Registros del razonamiento de varios programas con el mismo formato, para poder compararlos.
- [Triaje por riesgo](../entradas/t/triaje-por-riesgo.md) — Leer un cambio empezando por las partes más riesgosas, no por el orden en que aparecen.
- [Tutorial](../entradas/t/tutorial.md) — Una página que guía a quien aprende paso a paso hacia un resultado seguro, sin ramificaciones.

## U

- [Unificación](../entradas/u/unificacion.md) — El mecanismo de la programación lógica que busca valores para las variables de modo que dos expresiones queden iguales.
- [Utilización](../entradas/u/utilizacion.md) — La fracción de la capacidad de un recurso que está ocupada.

## V

- [Validación](../entradas/v/validacion.md) — Comprobar con las personas que tienen la necesidad que lo que se especificó es lo que realmente se necesita.
- [Validador de estructura](../entradas/v/validador-de-estructura.md) — Un programa que comprueba propiedades mecánicas de una especificación, como campos obligatorios y referencias.
- [Validador de forma](../entradas/v/validador-de-forma.md) — Un programa que comprueba la estructura y las referencias de un documento, pero no su sentido.
- [Valor](../entradas/v/valor.md) — Un dato concreto que el programa puede manejar: un número, un texto, una lista.
- [Valor del aprendizaje](../entradas/v/valor-del-aprendizaje.md) — Cuánto mejora una decisión gracias a lo que se averigua antes de tomarla.
- [Valor presente con incertidumbre](../entradas/v/valor-presente-con-incertidumbre.md) — El valor presente neto expresado como un rango de resultados posibles, no como una sola cifra.
- [Variante](../entradas/v/variante.md) — Cada uno de los casos posibles de un tipo que es «una cosa u otra».
- [Variante defectuosa](../entradas/v/variante-defectuosa.md) — Una copia del código con un defecto puesto a propósito para comprobar si algo lo detecta.
- [Vecino ruidoso](../entradas/v/vecino-ruidoso.md) — Un cliente cuya carga empeora el servicio de otros que comparten los mismos recursos.
- [Vendorización](../entradas/v/vendorizacion.md) — Copiar el código de una dependencia dentro del propio repositorio para no depender de que siga disponible.
- [Ventana](../entradas/v/ventana.md) — Un conjunto de observaciones recientes que se compara con una referencia, o un intervalo de tiempo en que se mide algo.
- [Ventana de deprecación](../entradas/v/ventana-de-deprecacion.md) — El plazo entre avisar que algo se retirará y retirarlo, para que quienes lo usan puedan migrar.
- [Ventana de exposición](../entradas/v/ventana-de-exposicion.md) — El tiempo entre que se publica un aviso de seguridad y que se aplica la corrección.
- [Ventana de retención](../entradas/v/ventana-de-retencion.md) — El tiempo que el servidor recuerda una clave de idempotencia y su resultado.
- [Verificación](../entradas/v/verificacion.md) — Comprobar que el sistema o un artefacto cumple lo que se especificó.
- [Versionado](../entradas/v/versionado.md) — Identificar y ordenar las versiones de algo para saber cuál es cuál y qué cambió.
- [Versionado del protocolo](../entradas/v/versionado-del-protocolo.md) — Que quien llama y quien responde acuerden qué versión del protocolo usarán para entenderse.
- [Vigencia de la caché](../entradas/v/vigencia-de-la-cache.md) — El tiempo máximo que un dato guardado puede usarse sin volver a comprobarlo.
- [Vista de ejecución](../entradas/v/vista-de-ejecucion.md) — La vista de la arquitectura que muestra qué se llama mientras el sistema corre y cómo se comunican las piezas.
- [Vista lógica](../entradas/v/vista-logica.md) — La vista de la arquitectura que muestra los módulos y qué dependencias están permitidas entre ellos.
- [Volumen](../entradas/v/volumen.md) — La cantidad de datos o de operaciones, o un espacio de disco montado en un contenedor.

## W

- [Webhook](../entradas/w/webhook.md) — Un aviso por internet que un sistema envía a una dirección de otro cuando algo ocurre, en vez de que el otro pregunte.

## Z

- [Zona gris](../entradas/z/zona-gris.md) — Una situación que no es claramente de un lado ni del otro y en la que hay que decidir con criterio, dejando constancia.
