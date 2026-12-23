# SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable

[← SE-P51-C011 — Taller: evaluar una institución de punta a punta](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C012.html) · Fin del programa →

## Punto profesional y fundamento pedagógico

**Punto profesional.** El proyecto existe para que entregues una arquitectura que se pueda auditar: un **dossier** corto, en que cada capacidad, requisito, decisión, brecha, paquete de trabajo y riesgo se conecta con los demás, y un programa que comprueba esas conexiones. La idea central es la **trazabilidad**: de cada decisión se puede llegar al requisito que la motivó, de cada requisito a la capacidad que sirve, de cada brecha al paquete que la cierra y de cada riesgo al control que lo mitiga. Un dossier sin trazabilidad es un conjunto de documentos; con ella es un argumento revisable.

**Por qué aparece aquí.** Es la clase 12 de la parte: un proyecto de ocho horas que usa lo aprendido en `SE-P51-C001` a `SE-P51-C011` para construir el entregable de un arquitecto empresarial. Cierra la [Parte 51](../README.md) y deja la base para las partes siguientes, que profundizarán en datos, integración y operación con el mismo caso.

**Error conceptual que debe corregir.** Creer que la calidad de un dossier se mide por su tamaño o por la cantidad de diagramas. Se mide por lo que se puede comprobar: que ningún requisito flota sin capacidad, ninguna decisión sin requisito ni alternativas, ninguna brecha sin paquete y ningún riesgo sin control. La segunda corrección: creer que un verificador que no encuentra errores demuestra que el dossier es bueno. Demuestra que las piezas se refieren unas a otras; no que las decisiones sean acertadas ni las cifras ciertas.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas violaciones tiene un dossier con seis errores sembrados y qué tipos de errores son los más difíciles de ver a simple vista. Después construyes tu dossier y lo pasas por el verificador.

**Evidencia de aprendizaje.** Un directorio `dossier/` con capacidades, requisitos, ADR, brechas, hoja de ruta y riesgos, y la salida del verificador con cero hallazgos sobre el dossier corregido y con al menos tres hallazgos sobre una variante defectuosa que tú construyes.

**Límite de la conclusión.** El verificador comprueba seis reglas de trazabilidad definidas por el autor; no valida el contenido de las decisiones, la veracidad de los datos ni el cumplimiento de ninguna norma. El dossier de ejemplo es mínimo (17 elementos) y ficticio. Para un dossier real habría que añadir costos, plazos y aprobaciones.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Respalda la gestión de requisitos y el repositorio de arquitectura como mecanismos para mantener la coherencia entre fases. | No define las seis reglas del verificador. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Respalda que una descripción de arquitectura registre decisiones y su justificación y las vincule con preocupaciones. | No exige un formato de dossier. |
| [adr.github.io, Architectural Decision Records](https://adr.github.io/) | Respalda el registro de decisiones con alternativas y consecuencias. | No fija el número mínimo de alternativas. |
| [IEEE Computer Society, SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Trata la trazabilidad de requisitos como práctica de la ingeniería de requisitos. | No ofrece un verificador. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C001` a `SE-P51-C011`. La pregunta activa es: **si un auditor eligiera al azar una decisión de tu arquitectura, ¿podrías mostrarle en dos minutos el requisito que la motivó, las alternativas que descartaste y el riesgo que aceptaste?**

## Prerrequisitos

- Haber completado `SE-P51-C001` a `SE-P51-C011`.
- Saber escribir un ADR (`SE-P51-C009`) y una hoja de ruta (`SE-P51-C008`).
- Python 3.11 o posterior.

## Problema auténtico

La alcaldía de Valle Claro pide el dossier de arquitectura del programa de modernización, para entregarlo a la contraloría. La contraloría hará tres preguntas por muestreo: ¿por qué se decidió esto?, ¿dónde está el requisito?, ¿qué pasa si falla? Un documento de cien páginas sin conexiones obligaría a buscar a mano cada respuesta; un dossier trazable permite responder en minutos y mostrar que las piezas encajan.

El proyecto consiste en construir ese dossier para un caso (el tuyo o el de Valle Claro) y en escribir un verificador que compruebe las conexiones, incluidas las que un humano revisa mal: una decisión que cita un requisito inexistente, una brecha que nadie cierra, un riesgo cuyo control quedó en blanco.

## Objetivos observables

Al terminar podrás:

1. estructurar un dossier con capacidades, requisitos, ADR, brechas, paquetes y riesgos;
2. definir y aplicar reglas de trazabilidad verificables automáticamente;
3. construir una variante defectuosa con al menos tres violaciones y comprobar que el verificador las encuentra;
4. distinguir lo que el verificador comprueba de lo que no;
5. entregar el dossier con una sección de límites y de lo no evaluado.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Verificador»; luego «Capacidades» y «Brechas»; luego «Requisitos»; luego «ADR»; luego «Paquetes de trabajo»; luego «Riesgos»; luego «Controles».](../../../site/assets/figures/mermaid-a7daab0ea0.svg)

**Cómo leer el diagrama:** empieza en «Verificador» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Trazabilidad.** La capacidad de seguir un elemento hacia su origen y su destino.
- **Reglas verificables.** Una regla es útil si un programa puede decir si se cumple.
- **Variante defectuosa.** La prueba de un verificador es que encuentre errores sembrados.
- **Límites.** El verificador no juzga el contenido.
- **Dossier mínimo.** Pocas piezas, bien conectadas, valen más que muchas sueltas.

## Conceptos y decisiones

### 1. Las seis secciones

Un dossier mínimo tiene: **capacidades** dentro del alcance (3 en el caso), **requisitos** (4), **ADR** (2), **brechas** (3), **paquetes de trabajo** de la hoja de ruta (3) y **riesgos** con su control (2). Suman 17 elementos. El verificador comprueba 11 de ellos por trazabilidad (requisitos, ADR, paquetes y riesgos).

### 2. Las seis reglas

R1: todo requisito apunta a una capacidad dentro del alcance. R2: todo ADR cita al menos un requisito existente. R3: todo ADR registra al menos dos alternativas. R4: todo paquete de trabajo nace de una brecha existente. R5: toda brecha tiene al menos un paquete. R6: todo riesgo tiene un control. Son reglas del autor, elegidas por ser comprobables.

### 3. La cadena

Capacidad, requisito, ADR, brecha, paquete y riesgo: cada eslabón apunta al anterior o al siguiente. La figura de la clase la muestra con las cantidades del dossier corregido: 3, 4, 2, 3, 3 y 2.

### 4. La variante defectuosa

Para probar el verificador se construye una variante con seis violaciones sembradas: un requisito (R5) que apunta a una capacidad fuera de alcance (C09), un ADR (ADR-03) que cita un requisito inexistente y tiene una sola alternativa, un paquete (P4) cuya brecha no existe, una brecha (G4) sin paquete y un riesgo (Datos personales) sin control. El verificador encuentra los seis hallazgos; el dossier corregido, ninguno.

### 5. Qué no comprueba

No comprueba que el requisito sea el correcto, que las alternativas sean las que importan, que el paquete cierre de verdad la brecha ni que el control mitigue el riesgo. Una cadena completa con contenido pobre pasa el verificador. Por eso el dossier incluye revisión humana y la sección de límites.

### 6. Cómo entregarlo

El dossier se guarda como texto estructurado (por ejemplo, un archivo por sección) en el repositorio y el verificador se ejecuta en la integración continua. Cada cambio vuelve a comprobar las conexiones. El informe de `SE-P51-C011` y el ADR de `SE-P51-C009` son insumos directos.

### 7. Cuándo basta con menos

Para un sistema pequeño, un dossier de tres páginas con las seis reglas es suficiente; la trazabilidad no necesita volumen. Lo que importa es que se pueda comprobar.

## La cadena de trazabilidad

La primera figura muestra los seis eslabones y sus cantidades.

![Cadena de seis eslabones con sus cantidades en el dossier corregido: 3 capacidades, 4 requisitos, 2 ADR, 3 brechas, 3 paquetes y 2 riesgos con control.](../../../content/part-51/figures/se-p51-c012-cadena.svg)

**Cómo leer la figura.** Cada caja es una sección del dossier con su cantidad; las flechas indican que cada eslabón apunta al anterior. Mira que no hay ningún eslabón suelto. **Dónde deja de valer:** la cadena es lineal por claridad; en la realidad un requisito puede motivar varios ADR y un ADR puede cerrar varias brechas.

## Qué encuentra el verificador

La segunda medida cuenta las violaciones por tipo.

![Barras con seis tipos de violación, una cada uno en el dossier defectuoso: requisito fuera de alcance, ADR sin requisito, ADR con pocas alternativas, paquete sin brecha, brecha sin paquete y riesgo sin control; el dossier corregido tiene cero.](../../../content/part-51/figures/se-p51-c012-defectos.svg)

**Cómo leer la figura.** Cada par de barras es un tipo de violación; la coral, el dossier defectuoso; la verde, el corregido. Mira que el corregido no tiene ninguna. **Dónde deja de valer:** las violaciones se sembraron a propósito; en un dossier real aparecerían mezcladas con otras que ninguna regla detecta.

## Cuántos elementos tiene cada sección

La tercera medida muestra el tamaño del dossier de ejemplo.

![Barras horizontales con los elementos de cada sección: 3 capacidades, 4 requisitos, 2 ADR, 3 brechas, 3 paquetes y 2 riesgos, 17 en total; 11 se verifican por trazabilidad.](../../../content/part-51/figures/se-p51-c012-secciones.svg)

**Cómo leer la figura.** Cada barra es una sección; su largo, el número de elementos. Mira que los requisitos son la sección más grande, porque cada capacidad tiene al menos uno. **Dónde deja de valer:** un dossier real tendría decenas de elementos por sección; el método escala, el tamaño del ejemplo no.

## Definiciones de trabajo

- **[Dossier de arquitectura](../../../glosario/entradas/d/dossier-de-arquitectura.md):** conjunto acotado de documentos que describe y justifica una arquitectura.
- **[Trazabilidad](../../../glosario/entradas/t/trazabilidad.md):** posibilidad de seguir un elemento hacia su origen y su destino.
- **[Requisito](../../../glosario/entradas/r/requisito.md):** necesidad que la arquitectura debe satisfacer.
- **[Paquete de trabajo](../../../glosario/entradas/p/paquete-de-trabajo.md):** unidad de la hoja de ruta que cierra una brecha.
- **[Control](../../../glosario/entradas/c/control.md):** medida que reduce un riesgo.
- **[Variante defectuosa](../../../glosario/entradas/v/variante-defectuosa.md):** copia de un dossier con errores sembrados para probar el verificador.

## Ejemplo mínimo

Un dossier de una capacidad:

```text
capacidades: C01
requisitos:  R1 -> C01
adrs:        ADR-01 cita R1; alternativas: construir, comprar
brechas:     G1
roadmap:     P1 cierra G1
riesgos:     "Dependencia del proveedor" -> estrategia de salida
```

Todas las reglas se cumplen. Si se borra la alternativa «comprar», R3 falla. Si P1 apunta a G2, R4 y R5 fallan a la vez (paquete sin brecha y brecha sin paquete). El verificador lo dice en milisegundos.

## Ejemplo profesional

Resultado del experimento:

```text
python scripts/experiments_part51_b.py 624
dossier defectuoso: 6 hallazgos
    requisito R5 apunta a una capacidad fuera de alcance (C09)
    ADR-03 no cita ningún requisito
    ADR-03 con menos de 2 alternativas
    paquete P4 sin brecha de origen
    brecha G4 sin paquete de trabajo
    riesgo Datos personales sin control
dossier corregido: 0 hallazgos
Elementos trazables del dossier corregido: 11
```

El entregable no es la salida del verificador sino el dossier; la salida es la evidencia de que las conexiones son coherentes. El revisor humano se concentra entonces en lo que el verificador no ve: si las alternativas descartadas eran las razonables y si el control del riesgo de datos personales es suficiente.

## Práctica guiada

1. Elige un sistema o un programa (el caso de Valle Claro o uno tuyo).
2. Escribe las seis secciones del dossier con al menos dos elementos cada una.
3. Antes de ejecutar, predice cuántas violaciones tiene un dossier con un riesgo sin control y una brecha sin paquete.
4. Ejecuta `python scripts/experiments_part51_b.py 624` y estudia las reglas.
5. Adapta el verificador a tu formato y ejecútalo sobre tu dossier.
6. Construye una variante defectuosa con al menos tres violaciones y confirma que se detectan.
7. Entrega el directorio `dossier/` y la salida del verificador sobre ambas versiones.

## Ejercicios

1. Explica por qué una cadena completa no basta para que el dossier sea bueno.
2. Propón una séptima regla (por ejemplo, que todo requisito tenga una medida) y escribe cómo la probarías.
3. Un ADR cita un requisito que existe pero de otra capacidad. ¿Qué regla detecta el problema, si alguna?
4. Un riesgo tiene control «ninguno». ¿Cómo debería tratarlo el verificador?
5. Redacta la sección «qué no se evaluó» de tu dossier.

## Reto verificable

Amplía el verificador con una regla que detecte ADR que no tienen condición de revisión y con otra que detecte paquetes de trabajo sin esfuerzo estimado. Pruébalas con el dossier corregido y con una variante que las active.

## Caso conductor

Valle Claro entregó a la contraloría un dossier de 11 páginas y la salida del verificador con cero hallazgos. La contraloría eligió al azar el riesgo de datos personales y siguió la cadena hasta el requisito en dos minutos. Pidió además ver la variante defectuosa para convencerse de que el verificador detecta errores; el hecho de que la entregaran fue la parte más persuasiva.

## Preguntas frecuentes

### ¿Cuántas reglas necesito?

Las que correspondan a conexiones que no quieres romper. Seis es un comienzo.

### ¿Esto reemplaza la revisión humana?

No. Evita que la revisión se gaste en conexiones que un programa comprueba mejor.

### ¿Cómo lo integro con mi repositorio?

Como un script que se ejecuta en cada cambio y falla si hay hallazgos.

### ¿Qué formato uso?

Cualquier texto estructurado y versionable: JSON, YAML o Markdown con encabezados convencionales.

## Fallo controlado y diagnóstico

**Fallo.** El verificador pasa, pero la contraloría encuentra que el control de un riesgo es «formación» sin descripción.

**Diagnóstico paso a paso.** (1) Se abre el riesgo: tiene un control con texto no vacío. (2) La regla R6 solo comprueba que haya un texto. (3) El texto no dice qué, quién ni cuándo. (4) Se concluye que la regla era demasiado débil.

**Corrección.** Se endurece R6: el control debe tener responsable y fecha. La lección es que un verificador comprueba lo que se le pide; las reglas se afinan con los fallos que aparecen.

## Errores comunes y cómo corregirlos

- **Dossier voluminoso sin conexiones.** Corrige con trazabilidad verificada.
- **Verificador sin variante defectuosa.** Corrige sembrando errores y comprobando que se detectan.
- **Reglas que solo miran que el campo no esté vacío.** Corrige con reglas de contenido mínimo.
- **No fechar el dossier.** Corrige con fecha de corte y versión.
- **Omitir lo no evaluado.** Corrige con una sección de límites.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: funciones `dossier_check` y `e624`; se ejecuta con `python scripts/experiments_part51_b.py 624`.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Un dossier de arquitectura reúne información sensible: dependencias, riesgos y controles. Clasifica su acceso ([Parte 38](../../part-38-seguridad-privacidad-y-cumplimiento/README.md)) y publica una versión resumida si debe ser pública. Verifica que los riesgos de privacidad y accesibilidad figuren con control y responsable. Las figuras escriben los valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede redactar secciones de un dossier con fluidez, pero la trazabilidad la sostienen los identificadores, no la prosa. Exige que cada elemento tenga un identificador estable, que el agente no cree elementos sin que una persona los apruebe y que el verificador se ejecute antes de cada revisión humana. Revisa que no «arregle» una violación inventando el elemento que falta.

## Transferencia

Aplica el dossier a un programa real de tu organización. Registra cuántas violaciones encuentra el verificador la primera vez y cuánto tardas en cerrarlas. Anota qué conexión nunca habías visto explícita.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Estructura | Seis secciones con identificadores | Documento único |
| Trazabilidad | Reglas verificables y salida del programa | «Está todo conectado» |
| Prueba del verificador | Variante defectuosa con tres o más violaciones detectadas | Solo el caso feliz |
| Contenido | Decisiones con alternativas y condición de revisión | Títulos sin análisis |
| Límites | Sección de lo no evaluado | Ausente |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).
- adr.github.io. [Architectural Decision Records](https://adr.github.io/).
- IEEE Computer Society. [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering).

## Límites y siguiente paso

Las seis reglas son del autor; el verificador comprueba conexiones y no contenido; el dossier es mínimo y ficticio. No se evaluó ninguna herramienta de gestión de arquitectura. Esta clase cierra la [Parte 51](../README.md). Los datos, la integración y la operación se profundizan en las partes siguientes del programa; la arquitectura de información y la producción estadística se tratan en una parte aparte (ADR-008).

## Glosario

| Término | Definición breve |
|---|---|
| Dossier | Conjunto acotado de documentos que describe y justifica una arquitectura |
| Trazabilidad | Posibilidad de seguir un elemento hacia su origen y su destino |
| Variante defectuosa | Copia con errores sembrados para probar el verificador |
| Control | Medida que reduce un riesgo |
| Paquete de trabajo | Unidad de la hoja de ruta que cierra una brecha |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Control](../../../glosario/entradas/c/control.md) · [Dossier de arquitectura](../../../glosario/entradas/d/dossier-de-arquitectura.md) · [Paquete de trabajo](../../../glosario/entradas/p/paquete-de-trabajo.md) · [Requisito](../../../glosario/entradas/r/requisito.md) · [Trazabilidad](../../../glosario/entradas/t/trazabilidad.md) · [Variante defectuosa](../../../glosario/entradas/v/variante-defectuosa.md).

---

[← SE-P51-C011 — Taller: evaluar una institución de punta a punta](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C012.html) · Fin del programa →
