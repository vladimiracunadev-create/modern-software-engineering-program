# Estándar permanente de desarrollo pedagógico

## Principio central

El repositorio es un programa profesional de aprendizaje. Cada clase debe permitir
comprender, razonar, practicar y verificar el tema sin depender de conocimiento
implícito. Una estructura completa no compensa contenido superficial.

La referencia de calidad es la Parte 6 de
[`modern-cybersecurity-program`](https://github.com/vladimiracunadev-create/modern-cybersecurity-program/tree/main/classes/parte-6-analisis-de-malware):
explicación fluida desde primeros principios, conceptos desarrollados en contexto,
diagramas interpretados, práctica coherente y fuentes que respaldan afirmaciones.
No se copia su contenido ni se usa su extensión como plantilla.

## Contrato cualitativo de una clase

Una clase que se presente como desarrollada debe integrar, como mínimo:

1. objetivo que explique capacidad, propósito y límite;
2. resultados de aprendizaje observables;
3. tabla de temas donde cada fila explique por qué importa;
4. explicación en profundidad de **todos** los temas anunciados;
5. causas, mecanismos, decisiones, consecuencias y relaciones con clases previas;
6. ejemplos razonados y contraejemplos que cambien la conclusión;
7. definiciones técnicas en contexto y glosario no circular;
8. diagrama específico interpretado dentro del texto;
9. herramientas, versiones, entorno, archivos clave, preparación y recuperación;
10. laboratorio o práctica reproducible, segura y adecuada al tipo de clase;
11. ejercicios graduados y reto con criterio de aceptación verificable;
12. errores comunes expresados como síntoma → causa → solución;
13. preguntas frecuentes auténticas que resuelvan ambigüedades;
14. seguridad, privacidad, accesibilidad, ética y licencias aplicables;
15. fuentes primarias u oficiales vinculadas a afirmaciones concretas;
16. navegación a prerrequisitos, clase anterior y siguiente;
17. límites honestos: qué no se ejecutó, midió o validó.

Una tabla, un enlace o una lista no sustituyen la explicación. Un generador puede
crear estructura y comprobaciones, pero no demuestra profundidad pedagógica.

## Contrato de una parte

Cada parte debe explicar:

- propósito, problemas profesionales y audiencia;
- resultados de aprendizaje acumulativos;
- prerrequisitos enlazados;
- bloques temáticos y progresión;
- recorrido clase por clase: qué enseña, por qué aparece allí y qué evidencia produce;
- proyecto integrador, criterios de salida y pregunta de control por bloque;
- fuentes de la parte y relación explícita con sus clases.

## Contrato de continuidad y experiencia visual

La clase no se presenta como un archivo aislado. Antes del contenido principal debe
activar lo aprendido, explicar por qué aparece ahora, anticipar qué evidencia se
construirá y declarar cómo esa evidencia alimenta la clase siguiente. Cada parte debe
mantener un caso conductor, proyecto o pregunta profesional que permita revisitar el
mismo sistema con lentes progresivamente más exigentes.

El portal debe ayudar a orientarse y razonar, no limitarse a decorar Markdown:

- muestra parte, posición, clase anterior, capacidad actual y conexión siguiente;
- diferencia visualmente explicación, práctica, evidencia, fuentes y límites;
- transforma diagramas en una representación legible y conserva una alternativa
  textual o notación fuente accesible;
- interpreta cada visual dentro del texto: qué relación muestra, por qué importa y
  dónde deja de ser válida;
- usa tablas, mapas, secuencias o comparaciones solo cuando reducen carga cognitiva;
- evita imágenes ornamentales, iconos ambiguos y color como único portador de sentido;
- conserva lectura cómoda en móvil, teclado, zoom y movimiento reducido;
- mantiene el contenido íntegro disponible sin depender de JavaScript externo.

Una estética consistente debe reforzar jerarquía, continuidad y atención. No compensa
contenido superficial, pero una presentación descuidada sí puede impedir aprender de
contenido correcto.

## Figuras: regla anti-duplicado

Una figura existe porque muestra algo que el texto y la tabla no dan: un **patrón**,
una **comparación visual**, una **distribución**, una **relación**, una **secuencia** o
un **mecanismo**. Nunca se admite una figura que redibuje las filas y columnas de la
tabla Markdown que la precede: la segunda copia no aporta nada y cuesta atención.

Prueba de aceptación, antes de publicar una figura: si se borra la figura, ¿qué
conclusión se pierde? Si la respuesta es «ninguna, está en la tabla», se rediseña
(o se elimina y la clase cita otra evidencia). El párrafo explicativo posterior debe
interpretar el gráfico —qué se ve, qué conclusión sostiene y dónde deja de valer—,
no describir celdas.

Reglas concretas:

- el `alt` describe el gráfico y su conclusión; no empieza por «Tabla»;
- el eje, la unidad y la leyenda son visibles; una escala logarítmica se declara;
- cada valor que sustenta la conclusión está rotulado en la figura;
- el color nunca es el único portador de sentido (marcadores, trazos, rótulos);
- los números son los medidos en la clase, sin añadir ni redondear de otra manera;
- el texto cabe: las primitivas de `scripts/figure_kit.py` fallan si no cabe;
- una tabla-figura solo se admite como excepción explícita y justificada en
  `scripts/figure_tab_baseline.json` (`allowed_tables`); la prueba
  `tests/test_figure_redesign.py` impide que su número suba (meta: 0).

Qué primitiva usar según el tipo de dato (funciones de `scripts/figure_kit.py`):

| Tipo de dato | Primitiva | Por qué |
| --- | --- | --- |
| Media, p99 y máximo de varias configuraciones | `grouped_bars` (`log=True` si abarcan más de dos décadas) o `percentile_intervals` | muestra la cola frente a lo típico con una escala común |
| Cantidad por categoría, un solo valor | `grouped_bars` con una serie | comparación de longitudes con el valor rotulado |
| Partes de un total (tiempo, esfuerzo, presupuesto) | `stacked_bars` (`percent=True` para proporciones) | enseña la composición y qué parte domina |
| Fracción o porcentaje por dos condiciones cruzadas | `heatmap` | revela dónde está la frontera de fallo |
| Antes y después por caso | `dumbbell` | la distancia entre puntos es la mejora o la regresión |
| Tendencia frente a un parámetro (tamaño, N, carga) | `line_chart` (`log_x`/`log_y` si crece por órdenes de magnitud) | pendiente, cruces y saturación |
| Observaciones individuales y su dispersión | `scatter` | muestra correlación, agrupaciones y atípicos |
| Intervalos o rangos mínimo–típico–máximo | `percentile_intervals` | un rango por fila con marcadores distintos |
| Quién hace qué y en qué orden, con plazos | `timeline` | secuencia, solapes y esperas |
| Estados, flujos, arquitecturas, mecanismos | `Fig.box` / `Fig.arrow` / `Fig.group`, `flow()` de `figures_part45_a.py` | relaciones que no son cantidades |

Una tabla Markdown sigue siendo la forma correcta de dar los valores exactos; la figura
la complementa con lo que el ojo ve y la tabla no.

### Diagramas Mermaid

Los mapas conceptuales y los diagramas de parte, clase y rol se escriben como bloque
`mermaid` en la fuente de `content/`, que sigue siendo la fuente editable. La
publicación los sustituye por un SVG determinista de `scripts/mermaid_render.py`, con la
tipografía y la paleta de `scripts/figure_kit.py`; nunca se publica el código de un
diagrama como texto, ni en GitHub ni en el portal. Se aplican las mismas reglas que a
cualquier figura: el diagrama muestra una relación, un orden o un mecanismo y no
repite una tabla; la conclusión va en el párrafo que lo sigue («El diagrama se lee…»);
el texto alternativo lo genera el renderizador con el recorrido en orden y sin
corchetes (MD039); el texto mide al menos 13 px y cabe en su nodo (el renderizador
falla si no cabe). Los retornos de un ciclo se escriben al final y con etiqueta. Detalle
de la sintaxis admitida en `docs/ADDING-A-PART.md`.

## Profundidad y estilo

- La extensión depende del tema; se prohíben cuotas uniformes de palabras.
- Evita párrafos intercambiables, frases robóticas y ejemplos ornamentales.
- Explica primero principios y mecanismos; las herramientas vienen después.
- Distingue hechos documentados, inferencias pedagógicas, ejemplos hipotéticos y
  decisiones dependientes del contexto.
- Una clase conceptual debe producir evidencia verificable; no necesita código falso.
- Una clase técnica debe declarar compatibilidad, versiones, limpieza y recuperación.

## Fuentes y vigencia

- Prioriza estándares, especificaciones, documentación oficial, proyectos primarios,
  libros con ISBN y artículos con DOI.
- Registra título, autoridad, localizador, estado y fecha de verificación.
- Explica qué afirmación o concepto respalda cada fuente.
- Marca fuentes retiradas o superadas y su reemplazo.
- No reproduzcas material protegido ni uses una bibliografía como decoración.

## Adaptación para anexos profesionales

Un anexo no sustituye una clase ni crea una parte. Es una unidad transversal de consulta, situada antes de los
casos de estudio, y conserva el mismo estándar de profundidad: escenario conductor, mecanismos y relaciones
causales, decisiones con límites, práctica guiada, ejercicios graduados, errores frecuentes, criterio de
aceptación verificable y fuentes vinculadas a las afirmaciones que sustentan. Debe incluir al menos cuatro
figuras SVG propias; cada figura se introduce, se interpreta y declara qué no permite concluir. Cuando el tema
sea jurídico, financiero o tributario, separa el modelo pedagógico de la decisión profesional situada y declara
jurisdicción, moneda, fecha y supuestos cuando corresponda.

## Revisión para publicación

La aprobación se realiza clase por clase y luego parte por parte:

1. cobertura de todos los temas;
2. revisión técnica y pedagógica contra este documento;
3. práctica y criterio de aceptación reproducibles;
4. fuentes y enlaces verificados;
5. ausencia de frases genéricas repetidas entre clases;
6. contenido íntegro visible en GitHub Pages;
7. recorrido, diagramas y navegación comprobados en escritorio y móvil;
8. validadores, pruebas, encoding y workflows verdes;
9. commit independiente para la parte.

Solo entonces puede describirse como desarrollada. Si se afirma que una práctica fue
ejecutada, probada, integrada u operada, esa afirmación debe acompañarse de evidencia
adicional definida en la arquitectura.

## Alcance corregido de fase 3

La fase 3 comprende **180 clases consecutivas**, de `SE-P00-C001` a `SE-P14-C012`, agrupadas
en las partes 00–14. Todas están desarrolladas y profundizadas con figuras y evidencia
reproducible; sigue pendiente una revisión editorial humana independiente antes de
presentarlas como aprobadas.

## Alcance de fase 4

La fase 4 comprende **180 clases** en las partes 15–22, 24–25, 27, 29 y 31–33 (el rango de
`SE-nnn` ya no es contiguo desde ADR-007; el alcance se declara por parte en
`scripts/program_state.py`). Esas partes están desarrolladas y profundizadas con
figuras y evidencia reproducible, a falta de una revisión editorial humana independiente.
Aplica la misma revisión cualitativa: disponer de guía, actividad,
rúbrica, fuentes y publicación no demuestra por sí solo que la clase esté terminada.
