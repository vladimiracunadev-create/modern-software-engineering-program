# SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar

[← SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C010.html) · [SE-P51-C011 — Taller: evaluar una institución de punta a punta →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que entiendas el gobierno de arquitectura como un mecanismo concreto y no como una reunión mensual: reglas escritas (estándares), quién las hace cumplir (un comité o un responsable), cómo se piden y se vencen las excepciones, cómo se mide la conformidad del portafolio de aplicaciones y cómo se decide entre **construir, comprar o reutilizar** una solución con su **costo total de propiedad** (TCO, *total cost of ownership*) y su **costo de salida**. Lo que sabrás hacer es medir cuántas excepciones están vencidas, calcular la conformidad de cada aplicación con los estándares y comparar tres opciones a distintos horizontes, con el riesgo de dependencia de un proveedor visible.

**Por qué aparece aquí.** `SE-P51-C009` dejó una decisión registrada. El gobierno es lo que mantiene vivas las decisiones: comprueba que lo construido las respeta, administra los desvíos y reabre las que caducan. En el ADM de TOGAF corresponde a la fase G (gobierno de la implementación). Prepara `SE-P51-C011`, el taller que junta las herramientas de la parte.

**Error conceptual que debe corregir.** Creer que el gobierno es control y freno. Un gobierno que solo dice que no empuja a los equipos a esquivarlo; uno útil publica criterios, responde en plazos acotados y mide. La segunda corrección: creer que el costo de una solución es su precio de licencia o de desarrollo. El costo total incluye operación durante años y, si la solución es de un proveedor, lo que cuesta salir de ella; una opción barata hoy puede ser la más cara si no se puede abandonar.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas de diez excepciones están vencidas y qué opción gana a cinco años. Después calculas la conformidad de ocho aplicaciones con seis estándares y comparas tres opciones a tres horizontes.

**Evidencia de aprendizaje.** `gobierno-de-arquitectura.md` con los estándares de una organización tuya, el registro de excepciones con su vencimiento, la conformidad del portafolio y la comparación de construir, comprar o reutilizar con TCO y costo de salida.

**Límite de la conclusión.** Las diez excepciones, los plazos, la conformidad y los costos (en miles de unidades monetarias ficticias, ¤) son supuestos del autor sobre una institución ficticia. Las cifras de TCO no corresponden a ningún producto ni proveedor real; el alza anual del 8 % del SaaS es una hipótesis.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Describe el gobierno de arquitectura: estructuras, procesos, contratos de arquitectura y gestión de desvíos. | No fija plazos de excepciones ni umbrales de conformidad. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Pide que una descripción de arquitectura identifique las decisiones y su justificación. | No trata de gobierno organizacional. |
| [OMB, Federal Enterprise Architecture Framework v2](https://trumpwhitehouse.archives.gov/omb/management/egov) | Muestra un marco gubernamental con modelos de referencia y revisión de portafolio. | Es un contexto distinto de una municipalidad chilena. |
| [IEEE Computer Society, SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Incluye la economía de la ingeniería de software, con análisis de costos y decisión entre alternativas. | No da cifras de TCO. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C009`: el ADR tiene condiciones de revisión. La pregunta activa es: **¿cuántas excepciones a tus estándares están abiertas hoy, desde cuándo y quién las revisa?**

## Prerrequisitos

- Haber completado `SE-P51-C001` y `SE-P51-C009`.
- Saber calcular un porcentaje y un total acumulado.
- Python 3.11 o posterior.

## Problema auténtico

La municipalidad tiene estándares: TLS vigente, identidad central, respaldos probados, registro de acceso, contrato de API documentado y despliegue automatizado. Cada aplicación debería cumplirlos. En la práctica, diez excepciones están abiertas, algunas desde hace más de un año, y nadie sabe cuáles venció ni quién las aprobó. Al mismo tiempo, el equipo debe decidir si construir un módulo nuevo, contratar un SaaS o usar la plataforma común que ya existe.

Sin gobierno, cada equipo decide por su lado y la excepción se vuelve la regla. Con gobierno, hay un registro con vencimiento, una medición de conformidad por aplicación y un criterio de comparación entre opciones que incluye la salida.

## Objetivos observables

Al terminar podrás:

1. diseñar un registro de excepciones con riesgo, plazo y responsable y detectar las vencidas;
2. medir la conformidad de cada aplicación del portafolio con los estándares y la conformidad global;
3. identificar los estándares menos cumplidos y las aplicaciones más rezagadas;
4. comparar construir, comprar y reutilizar con TCO a varios horizontes y con costo de salida;
5. explicar cuándo una excepción es legítima y cuándo es deuda que se acumula.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Estándares» y «Construir / comprar / reutilizar»; luego «Conformidad por aplicación», «TCO a N años», «Costo de salida» y «Excepciones: riesgo, plazo, responsable»; luego «Portafolio: qué invertir, mantener o retirar» y «Revisión del comité»; luego «Decisión y ADR».](../../../site/assets/figures/mermaid-0f3ad7dbc2.svg)

**Cómo leer el diagrama:** empieza en «Estándares» y «Construir / comprar / reutilizar» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Estándares publicados.** Sin criterios escritos, el gobierno es arbitrario.
- **Excepciones con vencimiento.** Una excepción sin plazo es un cambio de estándar encubierto.
- **Conformidad medible.** Se mide por aplicación y por estándar.
- **Portafolio.** Se decide qué mantener, invertir o retirar según conformidad e importancia.
- **TCO.** Horizonte y supuestos cambian el ganador.
- **Costo de salida.** La parte del costo que no se ve al comprar.

## Conceptos y decisiones

### 1. Estándares y comités

Un **estándar interno** es una regla breve y verificable («toda aplicación expuesta usa TLS 1.2 o superior»). Un **comité de revisión de arquitectura** (ARB) o un responsable decide excepciones y reabre decisiones. Su calidad se mide por el plazo de respuesta y por la proporción de decisiones que se cumplen.

### 2. Excepciones con riesgo y plazo

Cada excepción registra el estándar que incumple, el riesgo (1 a 3), los días abierta y el plazo concedido. Con diez excepciones, cuatro están vencidas: la de TLS (30 días de retraso, riesgo 3), la de versión vigente de PHP (35), la de base de datos con soporte (155) y la de API documentada (120). La antigüedad media de las abiertas es de 183 días. Una excepción de riesgo máximo vencida es una decisión que nadie renovó.

### 3. Conformidad por aplicación

De ocho aplicaciones evaluadas contra seis estándares, el portal ciudadano cumple 6; cobranza, 5; el CRM, 4; el gestor documental, 3; el catastro y las patentes, 2 cada uno; el sistema de permisos, 1; y la ficha social, 0. La conformidad global es 47,9 %. Los estándares menos cumplidos son el despliegue automatizado (una aplicación de ocho), el contrato documentado (dos) y la identidad central (cuatro).

### 4. Qué hacer con la conformidad

La conformidad no ordena por sí sola: el sistema de permisos cumple 1 de 6, pero sostiene la capacidad de prioridad 10 (`SE-P51-C002`). Cruza conformidad con importancia: baja conformidad e importancia alta es inversión; baja conformidad e importancia baja es candidato a retiro.

### 5. Construir, comprar o reutilizar

Tres opciones con costo inicial, costo anual y costo de salida (en miles de ¤): construir (360, 90, 120), comprar un SaaS (60, 118, 150) y reutilizar la plataforma común (40, 75, 30). A cinco años, el costo acumulado es 810, 650 y 415. A tres años, 630, 414 y 265; a ocho, 1.080, 1.004 y 640. Reutilizar gana en los tres horizontes porque sus supuestos lo favorecen. Comprar es más barato que construir a todos los plazos.

### 6. El costo de salida y la dependencia de un proveedor

El costo de salida es lo que cuesta dejar la solución: migrar datos, reescribir integraciones, formar al equipo. Dividido por el costo anual da una idea de cuántos años de operación vale la salida: 1,33 para construir, 1,27 para comprar y 0,40 para reutilizar. Una salida cara es una forma de dependencia del proveedor (*lock-in*). Un precio que sube mueve el resultado: si el SaaS sube 8 % anual, el costo a cinco años pasa de 650 a 752.

### 7. Excepción legítima frente a deuda

Una excepción es legítima si tiene un motivo, un riesgo aceptado por alguien con autoridad, un plan para cerrarla y una fecha. Sin esas cuatro cosas es deuda. La medición de «vencidas» separa ambos casos.

### 8. Cuándo el gobierno estorba

Cuando las decisiones tardan más que el trabajo, cuando los estándares no se pueden cumplir con las herramientas disponibles o cuando nadie mide si ayudan. Un gobierno se justifica por lo que previene, y eso se revisa.

## Excepciones abiertas

La primera figura muestra el plazo concedido y los días abiertos de cada excepción.

![Mancuernas con el plazo concedido y los días abiertos de diez excepciones: cuatro están vencidas, TLS por 30 días, PHP vigente por 35, base de datos con soporte por 155 y API documentada por 120.](../../../content/part-51/figures/se-p51-c010-excepciones.svg)

**Cómo leer la figura.** Cada fila es una excepción; el punto hueco es el plazo concedido y el lleno, los días abiertos. Si el lleno está a la derecha del hueco, está vencida. Mira las cuatro filas con la mayor separación. **Dónde deja de valer:** el plazo es un acuerdo; una excepción puede estar vencida por la falta de un comité que la revise y no por negligencia del equipo.

## Conformidad del portafolio

La segunda medida cuenta los estándares cumplidos por aplicación.

![Barras horizontales con los estándares cumplidos de seis por aplicación: portal ciudadano 6, cobranza 5, CRM 4, gestor documental 3, catastro y patentes 2, sistema de permisos 1 y ficha social 0.](../../../content/part-51/figures/se-p51-c010-conformidad.svg)

**Cómo leer la figura.** Cada barra es una aplicación; su largo, los estándares que cumple de seis. Mira las dos últimas: son las de menor conformidad. **Dónde deja de valer:** cuenta estándares sin pesarlos; cumplir «registro de acceso» no equivale a cumplir «respaldo probado». Tampoco cruza con importancia.

## Construir, comprar o reutilizar

La tercera medida compara los costos acumulados.

![Barras agrupadas con el costo acumulado a 3, 5 y 8 años: construir 630, 810 y 1.080; comprar 414, 650 y 1.004; reutilizar 265, 415 y 640 miles de unidades monetarias.](../../../content/part-51/figures/se-p51-c010-tco.svg)

**Cómo leer la figura.** Tres grupos de barras, uno por horizonte; en cada uno, tres opciones. Mira que las diferencias entre construir y comprar se acortan a ocho años. **Dónde deja de valer:** los costos son supuestos; la figura no incluye el costo de salida ni el riesgo de que el precio suba, que se ve en la tabla del texto.

## Definiciones de trabajo

- **[Estándar interno](../../../glosario/entradas/e/estandar-interno.md):** regla breve y verificable que toda solución debe cumplir.
- **[Excepción](../../../glosario/entradas/e/excepcion.md):** desvío autorizado de un estándar, con riesgo, plazo y responsable.
- **[Conformidad](../../../glosario/entradas/c/conformidad.md):** proporción de estándares que cumple una aplicación.
- **[Portafolio](../../../glosario/entradas/p/portafolio.md):** conjunto de aplicaciones que una institución mantiene.
- **[TCO](../../../glosario/entradas/t/tco.md):** costo total de propiedad a lo largo de un horizonte.
- **[Costo de salida](../../../glosario/entradas/c/costo-de-salida.md):** costo de dejar una solución.
- **Dependencia de proveedor (*lock-in*):** costo alto de cambiar de proveedor.
- **[Comité de revisión de arquitectura (ARB)](../../../glosario/entradas/c/comite-de-revision-de-arquitectura.md):** instancia que decide desvíos y revisa soluciones.

## Ejemplo mínimo

Tres excepciones y fecha de revisión a 90 días:

```text
X1 TLS            riesgo 3  concedida 90 d  abierta 120 d  -> vencida (+30)
X2 Documentación  riesgo 1  concedida 180 d abierta 100 d  -> vigente
X3 Respaldo       riesgo 3  concedida 90 d  abierta 90 d   -> vigente, vence hoy
```

X1 se revisa primero por riesgo y vencimiento. X3 vence hoy: se decide hoy renovarla con plan o cerrarla. X2 puede esperar. El registro sirve si alguien lo mira cada semana.

## Ejemplo profesional

Resultado del experimento:

```text
python scripts/experiments_part51_b.py 622
10 excepciones abiertas; vencidas: 4: ['X01', 'X03', 'X07', 'X09']
Riesgo 3 vencido: ['X01']; antigüedad media de las abiertas: 183 días
Conformidad global: 47,9 %
A 3 años gana: Reutilizar plataforma común (265)
A 5 años gana: Reutilizar plataforma común (415)
A 8 años gana: Reutilizar plataforma común (640)
SaaS con alza de 8 % anual: 752 frente a 650 con precio fijo
```

El gobierno saca tres acciones concretas: renovar o cerrar X01 de inmediato (riesgo 3 vencido), llevar el sistema de permisos y la ficha social al plan de inversión (conformidad más baja con prioridad alta y media) y exigir un costo de salida en toda compra. El ADR de la decisión de construir, comprar o reutilizar incluye el costo de salida y el supuesto de precio.

## Práctica guiada

1. Lista los estándares de tu organización (aunque sean cinco) y escribe cómo se verifica cada uno.
2. Registra las excepciones abiertas con riesgo, plazo y días abiertos; marca las vencidas.
3. Antes de ejecutar, predice cuántas de las diez del caso están vencidas.
4. Ejecuta `python scripts/experiments_part51_b.py 622` y compara.
5. Mide la conformidad de tus aplicaciones y cruza con su importancia.
6. Compara tres opciones de una decisión tuya con TCO a tres horizontes y costo de salida; entrega `gobierno-de-arquitectura.md`.

## Ejercicios

1. Explica por qué una excepción sin plazo es un cambio de estándar encubierto.
2. Una aplicación cumple 1 de 6 estándares y no es importante. ¿Qué haces? ¿Y si lo es?
3. Cambia el costo de salida del SaaS a 400 y recalcula la relación con el costo anual. ¿Cambia la decisión?
4. Redacta un criterio de aprobación de excepciones de riesgo 3.
5. ¿Qué pasa con el TCO si el horizonte es de dos años? ¿Quién gana y por qué podría ser engañoso?

## Reto verificable

Escribe una función que, dado el registro de excepciones, devuelva las vencidas ordenadas por riesgo y días de retraso, y otra que calcule la conformidad por aplicación. Pruébalas con el caso y con un registro sin excepciones vencidas.

## Caso conductor

El comité de arquitectura de Valle Claro se reúne cada dos semanas durante una hora. Su primera medida fue publicar el registro de excepciones. Al mes, las cuatro vencidas se resolvieron: una se cerró, dos se renovaron con plan y una se escaló. El hecho de que el registro fuera visible redujo las excepciones nuevas.

## Preguntas frecuentes

### ¿Quién integra un comité de arquitectura?

Personas que decidan: arquitectura empresarial, seguridad, datos, un representante de los equipos. Tamaño pequeño.

### ¿Cuánto debe durar una excepción?

Lo que dure el plan para cerrarla; rara vez más de seis meses.

### ¿Reutilizar siempre es mejor?

No: depende de que la plataforma común cubra la necesidad. Aquí sus supuestos son favorables.

### ¿Cómo evito el lock-in?

No se evita del todo: se mide, se negocia y se planifica la salida (formatos abiertos, datos exportables).

## Fallo controlado y diagnóstico

**Fallo.** Una auditoría descubre una aplicación expuesta con TLS 1.0 y una excepción vencida hace un mes.

**Diagnóstico paso a paso.** (1) Se consulta el registro: la excepción X01 venció. (2) Se verifica que el comité no revisó vencimientos en dos meses. (3) Se confirma que el responsable había cambiado de cargo. (4) Se concluye que la excepción no tenía dueño vigente.

**Corrección.** Se asigna un responsable por cargo, no por persona; se agrega al orden del día del comité la lista de vencidas; se automatiza una alerta a los 15 días. La lección es que una excepción sin dueño se pudre; la medición de vencidas es la forma barata de verlo.

## Errores comunes y cómo corregirlos

- **Excepciones sin plazo.** Corrige con vencimiento obligatorio.
- **Medir conformidad sin cruzar con importancia.** Corrige combinándolas.
- **Comparar solo el precio inicial.** Corrige con TCO a varios horizontes y salida.
- **Un solo horizonte.** Corrige mostrando tres.
- **Comité que solo dice que no.** Corrige midiendo plazo de respuesta y publicando criterios.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: funciones `EXCEPTIONS`, `tco` y `e622`; se ejecuta con `python scripts/experiments_part51_b.py 622`.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Una excepción de seguridad vencida expone a personas reales; tratar el registro como un documento de riesgo con acceso restringido. Un gobierno que solo mide conformidad puede premiar el cumplimiento formal. Revisa que la accesibilidad sea un estándar con dueño. Las figuras escriben los valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede aprobar excepciones «razonables» a gran velocidad. Exige que no tenga autoridad de aprobación, que cada propuesta incluya riesgo, plazo y responsable, y que el registro lo mantenga una persona. Revisa que no cierre excepciones sin evidencia de que el estándar se cumple.

## Transferencia

Lista las excepciones abiertas de tu organización, aunque sean informales. Calcula cuáles están vencidas y quién las aprobó. Compara una compra reciente con alternativas usando TCO a cinco años y costo de salida.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Estándares | Escritos y verificables | «Buenas prácticas» |
| Excepciones | Riesgo, plazo, responsable y vencimiento | Lista sin fechas |
| Conformidad | Por aplicación y global, cruzada con importancia | Un porcentaje solo |
| TCO | Tres horizontes y supuestos | Precio de licencia |
| Salida | Costo y relación con el costo anual | No considerada |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).
- OMB. [Federal Enterprise Architecture Framework, archivo de la Casa Blanca](https://trumpwhitehouse.archives.gov/omb/management/egov).
- IEEE Computer Society. [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering).

## Límites y siguiente paso

Las excepciones, la conformidad y los costos (en miles de ¤) son supuestos del autor; no corresponden a un producto ni a un proveedor. El alza anual del 8 % es una hipótesis. No se evaluó ninguna herramienta de gobierno ni de FinOps. El siguiente paso, `SE-P51-C011`, es un taller que reúne las herramientas de la parte para evaluar una institución de punta a punta.

## Glosario

| Término | Definición breve |
|---|---|
| ARB | Comité de revisión de arquitectura |
| Excepción | Desvío autorizado con riesgo, plazo y responsable |
| Conformidad | Proporción de estándares que cumple una aplicación |
| TCO | Costo total de propiedad a un horizonte |
| Costo de salida | Costo de abandonar una solución |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Comité de revisión de arquitectura](../../../glosario/entradas/c/comite-de-revision-de-arquitectura.md) · [Conformidad](../../../glosario/entradas/c/conformidad.md) · [Costo de salida](../../../glosario/entradas/c/costo-de-salida.md) · [Estándar interno](../../../glosario/entradas/e/estandar-interno.md) · [Excepción](../../../glosario/entradas/e/excepcion.md) · [Portafolio](../../../glosario/entradas/p/portafolio.md) · [TCO](../../../glosario/entradas/t/tco.md).

---

[← SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C010.html) · [SE-P51-C011 — Taller: evaluar una institución de punta a punta →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md)
