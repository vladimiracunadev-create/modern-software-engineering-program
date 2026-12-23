# SE-P05-C014 — Tipos algebraicos y genéricos

[← SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C014.html) · [SE-P05-C015 — Concurrencia elemental →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que diseñes tipos que no puedan representar estados imposibles. Debes poder distinguir un tipo producto («esto y esto y esto») de un tipo suma («esto o esto o esto»), modelar con una suma lo que hoy modelas con banderas, usar `match` de forma exhaustiva y entender qué garantizan y qué no garantizan las anotaciones genéricas de Python, que no se comprueban al ejecutar.

**Por qué aparece aquí.** `SE-P05-C001` enseñó que un valor tiene un tipo y `SE-P05-C006` eligió colecciones por operaciones; `SE-P05-C012` y `SE-P05-C013` rechazan datos rotos en la frontera. Esta clase da el paso siguiente: que el tipo, una vez validado el dato, haga imposible volver a construir uno roto. Prepara `SE-P05-C015`, donde los estados compartidos entre hilos exigen justo esa clase de precisión.

**Error conceptual que debe corregir.** Creer que un registro con banderas booleanas (`pagado`, `enviado`, `cancelado`) es un modelo, y que una anotación `list[int]` impide guardar una cadena. El registro con cuatro banderas permite dieciséis estados de los que solo cinco tienen sentido; la anotación es una promesa para un verificador estático, no una comprobación del intérprete.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas combinaciones permite un pedido con cuatro banderas y cuántas son válidas. Luego añades una variante nueva a un conjunto de eventos y mides cuántos eventos trata mal en silencio una cadena de `if` y cuántos hace visibles un `match` que termina con `assert_never`; por último guardas mil valores mezclados en una lista anotada `list[int]` y compruebas qué ocurre en ejecución. Cada predicción se escribe antes de la ejecución.

**Evidencia de aprendizaje.** `tipos-log.md` con las predicciones, la salida de `python scripts/experiments_part05_amp.py tipos`, la enumeración de estados de un tipo del dominio de la CLI diagnóstica, su reescritura como suma y una nota que diga qué comprobaría un verificador estático y qué debe validar el programa al ejecutar.

**Límite de la conclusión.** Los eventos, las reglas del pedido y los valores son sintéticos y los escribió el autor. No se ejecutó ningún verificador estático (mypy, pyright): lo que se dice de ellos es lectura de su documentación. El comportamiento de `assert_never` y de `match` es el de CPython 3.12.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Python: typing](https://docs.python.org/3/library/typing.html) | Define `Generic`, `TypeVar`, uniones, `Literal` y `assert_never`, y aclara que el intérprete no impone las anotaciones. | No dice qué verificador usar ni qué reglas aplica. |
| [PEP 484: sugerencias de tipos](https://peps.python.org/pep-0484/) | Introduce las anotaciones como información para herramientas externas, sin comprobación en ejecución. | No define la semántica completa de cada verificador. |
| [PEP 634: coincidencia estructural](https://peps.python.org/pep-0634/) | Especifica la sentencia `match`, sus patrones de clase y de captura. | No exige que sea exhaustiva; eso lo comprueba un verificador. |
| [PEP 636: tutorial de coincidencia estructural](https://peps.python.org/pep-0636/) | Explica con ejemplos los patrones de clase, de unión y el caso comodín. | No compara su costo con una cadena de `if`. |
| [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) | `@dataclass(frozen=True)` genera una clase cuyos campos no se pueden reasignar y que admite `match` por posición. | No hace inmutables los objetos que los campos referencian. |
| [Python: modelo de datos](https://docs.python.org/3/reference/datamodel.html) | Las clases son objetos y las comprobaciones de tipo ocurren por pertenencia a una clase en ejecución. | No cubre las anotaciones estáticas. |

## Antes de empezar

Recupera `SE-P05-C001` (tipos), `SE-P05-C006` (colecciones) y la política de frontera de `SE-P05-C012`. La pregunta activa es: **si el pedido tiene banderas `pagado`, `enviado` y `cancelado`, ¿qué impide que exista uno enviado y cancelado y no pagado?**

## Prerrequisitos

- Python 3.11 o posterior (`assert_never` se añadió en 3.11; `match` en 3.10); el experimento usa solo la biblioteca estándar (`dataclasses`, `itertools`, `random`, `typing`).
- Saber definir una clase simple y una función con anotaciones de tipo.
- Haber visto los errores de dominio y la validación en la frontera (`SE-P05-C005` y `SE-P05-C012`).

## Problema auténtico

La CLI diagnóstica modela el resultado de una prueba como `{"ok": bool, "valor": ..., "error": ...}`. Dos de las ocho combinaciones de esos campos tienen sentido para una persona que lee el código; la función que informa mira `ok` y `valor` y, cuando llega `ok = True` con `error` lleno, imprime un éxito con un mensaje de error en la misma línea. Meses después se añade el estado «omitido» a la cadena de `if` que formatea resultados; una de las ramas no se actualiza y los omitidos se informan como fallidos sin ningún error. Un tercer problema es una función genérica `ultimo(xs: list[int])` que recibe cadenas desde un archivo y devuelve la última sin protestar.

## Objetivos observables

Al terminar podrás:

1. enumerar los estados que permite un tipo y compararlos con los que tienen sentido;
2. modelar un dominio con tipos suma (variantes con datos propios) y tipos producto (registros);
3. escribir un `match` exhaustivo que falle de forma visible cuando se añade una variante;
4. explicar qué comprueba el intérprete, qué comprueba un verificador estático y qué hay que validar en la frontera;
5. usar genéricos (`TypeVar`, `Generic`) sin confundir la anotación con una garantía en ejecución.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Banderas independientes», «Tipo suma con variantes», «Anotaciones genéricas» y «Validación en la frontera»; luego «Estados imposibles representables», «Solo estados válidos», «match exhaustivo», «Verificador estático» y «Sin comprobación en ejecución»; luego «assert_never ante variante nueva».](../../../site/assets/figures/mermaid-ca5a9d8194.svg)

El mapa se lee de las banderas a la garantía: las banderas independientes permiten estados imposibles, la suma los elimina y el `match` exhaustivo obliga a tratar cada variante; las anotaciones genéricas informan a un verificador estático pero se borran en ejecución, de modo que lo que llega de fuera sigue necesitando la validación de la frontera. La línea punteada marca lo que el lenguaje no hace por sí solo.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Tipos producto y suma | Elegir entre «y» y «o» decide qué estados existen. | Estados representables y válidos |
| Estados imposibles | Cada bandera independiente duplica los casos que alguien debe razonar. | 16 frente a 5 combinaciones |
| `match` y exhaustividad | Una variante nueva debe romper donde no se trata. | Eventos mal tratados con `if` y con `match` |
| Valores inmutables | Compartir es seguro y la suma no cambia de variante en silencio. | `frozen=True` |
| Genéricos | Permiten reutilizar sin perder el tipo, pero solo para quien los comprueba. | Valores aceptados por una anotación |
| Frontera y tipos | Los tipos no sustituyen la validación de lo que llega de fuera. | Dato validado antes de construir la variante |

## Conceptos y decisiones

### 1. Producto y suma

Un **tipo producto** combina campos: un registro `Probe(id, costo, autorizado)` tiene un valor para cada campo a la vez, y el número de valores posibles es el producto de los de cada campo (tres banderas booleanas dan 2 × 2 × 2 = 8). Un **tipo suma** (o unión etiquetada) es *una* de varias variantes, cada una con sus propios datos, y el número de valores es la suma de los de cada variante: `Ok(valor)` o `Err(mensaje)` son dos casos y nunca ambos. En Python se escribe con clases pequeñas y una unión: `Resultado = Ok | Err`, y se consulta con `match` o con `isinstance`. Los nombres «algebraicos» vienen de esa aritmética de contar valores.

La pregunta de diseño es cuántos valores *tienen sentido* frente a cuántos *permite construir* el tipo. Cada campo independiente que el dominio relaciona con otro (el «enviado» depende de que esté «pagado») crea combinaciones sin sentido.

### 2. Estados representables y estados válidos

El experimento enumeró las 16 combinaciones de cuatro banderas (`pagado`, `enviado`, `entregado`, `cancelado`) y aplicó tres reglas del autor: enviado exige pagado, entregado exige enviado y cancelado excluye a las tres. Son válidas **5**: ninguna, pagado, pagado y enviado, pagado y enviado y entregado, y solo cancelado. Quedan **11** combinaciones representables que el programa debe vigilar a mano. Con la forma «ok, hay valor, hay error» son 8 combinaciones y solo **2** válidas.

![Barras agrupadas: un pedido con cuatro banderas permite 16 combinaciones y solo 5 tienen sentido; un resultado con las banderas ok, hay valor y hay error permite 8 y solo 2 tienen sentido.](../../../content/part-05/figures/se-p05-c014-estados-representables-y-validos.svg)

**Cómo leer la figura.** Cada grupo es un diseño; la barra coral es lo que el tipo permite construir y la verde, lo que tiene sentido. La distancia entre ambas es el trabajo de vigilancia que se delega en el código, en las pruebas o en la suerte. **Dónde deja de valer:** las reglas del pedido son un modelo del autor; en un dominio donde los campos son realmente independientes no hay estados imposibles que eliminar, y una suite de pruebas razonable es suficiente.

La reescritura como suma deja una variante por estado, con solo los datos que ese estado necesita: `Creado(id)`, `Pagado(id, monto)`, `Enviado(id, guia)`, `Entregado(id)`, `Cancelado(id, motivo)`. Un `Cancelado` ya no tiene una guía de envío que mantener a cero; un `Enviado` siempre tiene guía. El tipo expresa la regla y las pruebas dejan de repetirla.

### 3. `match` y exhaustividad

La sentencia `match` compara un valor con patrones, entre ellos patrones de clase que extraen campos (`case Pagado(monto=m):`). Python no obliga a cubrir todas las variantes: la exhaustividad la comprueba un verificador estático si el último caso es `case _: assert_never(e)`, función de `typing` (3.11) que el verificador acepta solo si no queda ninguna variante sin tratar, y que en ejecución lanza `AssertionError` si llega a ejecutarse.

El experimento definió cinco variantes de evento, añadió una sexta (`Reembolsado`) después y generó 2 000 eventos sintéticos con la semilla 505, de los que **410** eran de la variante nueva. Una cadena de `if isinstance(...)` que cubre las anteriores y devuelve 0 por omisión trató esos 410 como «sin efecto»: el saldo (pagos menos reembolsos, con 10 unidades por evento) salió **3 720** en lugar de **−380**, sin ningún error. El `match` con `assert_never` lanzó error en esos **410** eventos y ninguno se trató mal en silencio.

![Barras con 2 000 eventos de los que 410 son de la variante añadida: la cadena de if los trata como sin efecto en 410 casos y el match con assert_never lanza un error en esos 410 y no trata ninguno mal en silencio.](../../../content/part-05/figures/se-p05-c014-eventos-tratados-mal-al-anadir-una-variante.svg)

**Cómo leer la figura.** La barra gris es la cantidad de eventos de la variante nueva; la coral, los que la cadena de `if` trató mal sin avisar; la dorada, los que el `match` convirtió en error; la verde, los que el `match` trató mal en silencio. **Dónde deja de valer:** sin un verificador estático el error del `match` aparece al ejecutar, no al editar, y un caso por defecto legítimo (ignorar lo desconocido) es a veces la decisión correcta, por ejemplo al leer mensajes de una versión futura de un protocolo; entonces se documenta y se cuenta lo ignorado.

```python
from dataclasses import dataclass
from typing import assert_never

@dataclass(frozen=True)
class Ok:
    valor: float

@dataclass(frozen=True)
class Err:
    mensaje: str

def informar(r: Ok | Err) -> str:
    match r:
        case Ok(valor=v):
            return f"ok {v}"
        case Err(mensaje=m):
            return f"error {m}"
        case _:
            assert_never(r)

print(informar(Ok(0.4)), informar(Err("tcp-check agotó el plazo")))
```

### 4. Inmutabilidad y igualdad por valor

Las variantes se definen con `@dataclass(frozen=True)`: sus campos no se pueden reasignar, lo que hace seguro compartirlas (`SE-P05-C011`) y usarlas como claves de diccionario, y la igualdad compara campos, no identidades. La inmutabilidad es **superficial**: una variante congelada con un campo `list` permite modificar esa lista. Si el dominio exige inmutabilidad completa se usan tuplas y `frozenset` en los campos. Una transición de estado (un `Pagado` pasa a `Enviado`) no modifica el valor: construye uno nuevo, y una función `avanzar(pedido, evento) -> pedido` con `match` sobre el par concentra las transiciones válidas en un lugar.

### 5. Genéricos: qué prometen y qué no

Un **tipo genérico** se escribe con un parámetro de tipo: `list[int]`, o una clase propia `Caja[T]` con `T = TypeVar("T")` y `Generic[T]`. Para un verificador estático, `ultimo(xs: list[T]) -> T` dice que lo devuelto es del tipo de los elementos. En ejecución esa información **se borra**: `list[int]` y `list[str]` son la misma clase, `Caja[int]` creada con el argumento `"texto"` crea la caja sin error, y `isinstance(x, list[int])` lanza `TypeError` porque el intérprete no puede comprobarlo.

El experimento añadió 1 000 valores mezclados, enteros o cadenas elegidos con la semilla 505, a una lista anotada `list[int]`: **489** eran cadenas y Python no lanzó ningún error; `isinstance(xs, list[int])` lanzó `TypeError`, y `Caja[int]` creada con `"no es entero"` guardó un `str`.

![Barras con 1 000 valores añadidos a una lista anotada list[int]: 489 son cadenas y Python no lanza ningún error; la anotación solo la usa un verificador estático.](../../../content/part-05/figures/se-p05-c014-valores-aceptados-por-una-anotacion-generica.svg)

**Cómo leer la figura.** La barra coral son las cadenas que entraron en una lista anotada como de enteros; la verde son los errores de ejecución que lanzó la anotación (ninguno). La conclusión es que la anotación no protege el programa en ejecución. **Dónde deja de valer:** con un verificador estático (mypy, pyright), que no se ejecutó aquí, las asignaciones de cadenas a una `list[int]` se marcan antes de ejecutar; pero ese verificador solo ve lo que se anotó, y los valores que llegan de un archivo o de la red solo se validan en la frontera.

La regla de diseño: usa genéricos para **reutilizar sin perder información de tipo** (un `Resultado[T]`, una caché `Cache[K, V]`), usa un verificador estático para que esa información se compruebe, y mantén la validación de la frontera (`SE-P05-C012`) para lo que no controlas. Un dato validado se convierte en la variante correcta; a partir de allí el núcleo opera sobre tipos que ya no admiten el estado roto.

## Definiciones de trabajo

- **[tipo producto](../../../glosario/entradas/t/tipo-producto.md):** tipo cuyos valores combinan un valor de cada campo a la vez.
- **[tipo suma](../../../glosario/entradas/t/tipo-suma.md):** tipo cuyos valores son de una sola de varias variantes, cada una con sus datos.
- **[exhaustividad](../../../glosario/entradas/e/exhaustividad.md):** propiedad de un `match` que trata todas las variantes del tipo.
- **[estado imposible](../../../glosario/entradas/e/estado-imposible.md):** combinación que el tipo permite construir y el dominio no admite.
- **[borrado de tipos](../../../glosario/entradas/b/borrado-de-tipos.md):** pérdida en ejecución de los parámetros de tipo de un genérico.

Las definiciones son operativas para la CLI diagnóstica. La documentación de `typing` y los PEP enlazados al final detallan la semántica de cada herramienta.

## Ejemplo mínimo

Predice cuántas combinaciones imprime cada línea antes de ejecutar.

```python
import itertools

todas = list(itertools.product([False, True], repeat=3))        # ok, hay_valor, hay_error
validas = [c for c in todas if (c[0] and c[1] and not c[2]) or (not c[0] and not c[1] and c[2])]
print(len(todas), len(validas))
```

Resultado: `8 2`. De ocho combinaciones solo dos tienen sentido; una suite `Ok(valor) | Err(mensaje)` tiene exactamente esos dos casos. Es el resultado del problema auténtico, reducido a tres líneas.

## Ejemplo profesional

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes. Una prueba añade una variante ficticia a la unión en una copia temporal y comprueba que el verificador estático (cuando existe en la integración continua) marca cada `match` incompleto, y que sin él la ejecución falla de forma visible. Las funciones genéricas de utilidad (`primero(xs: Sequence[T]) -> T | None`) llevan una anotación y una prueba, porque la anotación sola no protege nada en producción.

## Práctica guiada

1. Enumera con `itertools.product` los estados de un tipo de la CLI diagnóstica y cuenta los válidos antes de ejecutar nada.
2. Reescribe el tipo como suma con una variante por estado y comprueba con una prueba que no puedes construir uno inválido.
3. Escribe `informar` con `match` y `assert_never`; añade una variante y observa el fallo.
4. Ejecuta `python scripts/experiments_part05_amp.py tipos` y compara con tus predicciones; corrige el razonamiento, no solo el número.
5. Guarda mil valores mezclados en una lista anotada `list[int]` con tu semilla y cuenta las cadenas aceptadas.
6. Escribe una función genérica con `TypeVar` y comprueba qué hace en ejecución con un argumento de otro tipo.
7. Entrega `tipos-log.md` y pide a otra persona que añada una variante y diga qué `match` dejan de ser exhaustivos.

## Ejercicios

1. **Enumeración:** calcula los estados representables y válidos de un cuestionario con las banderas `iniciado`, `enviado`, `corregido` y `anulado` bajo reglas que definas.
2. **Suma:** escribe las variantes del cuestionario con solo los datos de cada estado.
3. **Exhaustividad:** escribe una función con `match` que informe cada variante y observa qué ocurre al añadir una.
4. **Genéricos:** escribe `Resultado[T]` con `Generic[T]` y explica qué comprueba un verificador y qué no el intérprete.
5. **Frontera:** escribe la función que valida un diccionario del archivo y construye la variante, rechazando lo demás.

## Reto verificable

Entrega `tipos-log.md` con la enumeración de estados, la reescritura como suma, el `match` exhaustivo, la comparación de eventos mal tratados con `if` y con `match`, y una nota sobre lo que comprobaría un verificador estático. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede añadir una variante y señalar qué debe cambiar. No se aprueba por usar clases si el tipo sigue permitiendo estados imposibles.

## Caso conductor

La CLI diagnóstica ya valida texto, fechas y fronteras (`SE-P05-C012` y `SE-P05-C013`). Ahora hace que el resultado de una prueba y el estado de un plan no puedan estar a medias. Recupera `SE-P05-C015`: cuando varios hilos comparten un estado, cada combinación imposible es una carrera esperando ocurrir, y esta clase deja los tipos que reducen ese espacio. Cambia después una sola decisión (una variante más, o una bandera menos) y observa qué prueba falla.

## Preguntas frecuentes

### ¿Python tiene tipos suma?

No como construcción propia: se simulan con una unión de clases y `match`. La exhaustividad la comprueba un verificador estático, no el intérprete.

### ¿Cuándo es mejor un `Enum`?

Cuando las variantes no llevan datos propios (un estado simple). Cuando cada una necesita campos distintos, las dataclasses son más precisas.

### ¿Hace falta mypy o pyright?

Para obtener la comprobación estática, sí; no se ejecutó aquí. Sin ellos, las anotaciones son documentación verificable por humanos y el diseño sigue sirviendo, pero la exhaustividad se descubre al ejecutar.

### ¿No basta con validar en la frontera?

Valida lo que entra, pero el núcleo puede producir estados imposibles por error de programación; un tipo que no los permite elimina esa clase de defecto.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una variante nueva se trata como «sin efecto»**. **Síntoma:** el saldo calculado es 3 720 en lugar de −380 y ninguna prueba falla. **Hipótesis rivales:** (a) el cálculo del saldo está mal; (b) la función no trata la variante nueva y devuelve el valor por defecto. **Prueba:** cuenta los eventos de la variante nueva (410) y comprueba que la función devuelve 0 para todos; si coincide, (b) se confirma. **Corrección:** un `match` que termina en `assert_never` y una rama para `Reembolsado`. **Regresión:** una prueba con un evento de cada variante que falla si alguna no está tratada. **Qué no prueba:** que no haya otras funciones sin actualizar; solo cierra esta.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un estado imposible aparece en producción | Banderas independientes en el tipo | Suma con una variante por estado |
| Una variante nueva se ignora sin error | Cadena de `if` con valor por defecto | `match` con `assert_never` y verificador estático |
| Una lista «de enteros» contiene cadenas | La anotación no se comprueba al ejecutar | Validar en la frontera; verificador estático |
| Un registro congelado cambia | Un campo es una lista mutable | Tuplas o `frozenset` en los campos |
| `isinstance(x, list[int])` falla | Los genéricos se borran en ejecución | Comprobar `list` y validar los elementos |

## Entorno y archivos clave

```text
work/SE-P05-C014/
├── README.md
├── tipos/
│   ├── resultado.py
│   └── pedido.py
├── tests/
│   ├── test_estados.py
│   └── test_exhaustividad.py
└── evidence/tipos-log.md
```

El `README` declara plataforma, versión de Python, semilla (505) y comandos. El experimento es `scripts/experiments_part05_amp.py tipos` y usa `dataclasses`, `itertools`, `random` y `typing`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). No se ejecutó ningún verificador estático. Para recuperarte, borra `work/SE-P05-C014/` y recrea los archivos desde el README.

## Seguridad, ética y accesibilidad

- un estado imposible que llega a producción puede conceder acceso o cobrar de más: modela los estados de autorización y de pago como sumas y no como banderas;
- no uses datos reales de personas en las pruebas de variantes; usa eventos sintéticos como los del experimento;
- un `assert_never` que se activa en producción debe registrar un identificador, no el contenido del evento, y avisar a quien opera;
- escribe los mensajes de error de variante desconocida con el nombre del tipo y la regla, en texto claro, para que se lean con un lector de pantalla;
- documenta qué verificador y qué versión usa el equipo, porque sin él la exhaustividad no se comprueba antes de ejecutar.

## Puente hacia el trabajo con agentes

Un agente que añade un campo al registro tiende a añadir otra bandera, y uno que añade una variante olvida los `match` que no tienen `assert_never`. Pídele que enumere los estados que permite el tipo antes y después del cambio, que use una variante por estado, que termine cada `match` con `assert_never` y que ejecute el verificador estático del proyecto. Revisa especialmente cualquier `case _:` que devuelva un valor por defecto y cualquier anotación genérica que se use como si validara.

## Transferencia

Traslada el diseño a otro dominio sintético (por ejemplo, el ciclo de vida de una reserva de laboratorio): cambia las variantes y las reglas, y conserva la enumeración de estados, la suma y el `match` exhaustivo. La transferencia está lograda cuando explicas qué dependía de las reglas del pedido del experimento y qué es un principio general de modelado.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de producto y suma con el recuento de valores |
| corrección | estados y eventos reproducibles |
| diseño | tipo que no admite estados imposibles |
| diagnóstico | reproducción de la variante ignorada con hipótesis, prueba y regresión |
| incertidumbre | separación de lo que comprueba el intérprete, un verificador y la frontera |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Python: typing](https://docs.python.org/3/library/typing.html) — `Generic`, `TypeVar`, uniones y `assert_never`; autoridad: Python Software Foundation.
- [PEP 484: Type Hints](https://peps.python.org/pep-0484/) — anotaciones como información para herramientas externas; autoridad: Python Software Foundation.
- [PEP 634: Structural Pattern Matching: Specification](https://peps.python.org/pep-0634/) — especificación de `match`; autoridad: Python Software Foundation.
- [PEP 636: Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/) — patrones de clase, de unión y caso comodín; autoridad: Python Software Foundation.
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) — `frozen=True` y comparación por valor; autoridad: Python Software Foundation.
- [Python: modelo de datos](https://docs.python.org/3/reference/datamodel.html) — clases y comprobación de pertenencia en ejecución; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se ejecutó ningún verificador estático ni se midió su efecto en un proyecto real, y las reglas del pedido son un modelo del autor. El bloque continúa con `SE-P05-C015`, que aplica el mismo cuidado con los estados imposibles a programas con varios hilos de ejecución.

## Glosario

- **[variante](../../../glosario/entradas/v/variante.md):** uno de los casos posibles de un tipo suma, con sus propios datos.
- **[unión de tipos](../../../glosario/entradas/u/union-de-tipos.md):** tipo cuyos valores son de uno de varios tipos, escrito `A | B`.
- **[verificador estático](../../../glosario/entradas/v/verificador-estatico.md):** herramienta que comprueba las anotaciones sin ejecutar el programa.
- **[dataclass congelada](../../../glosario/entradas/d/dataclass-congelada.md):** registro cuyos campos no pueden reasignarse después de crearse.
- **[genérico](../../../glosario/entradas/g/generico.md):** tipo o función con un parámetro de tipo que se completa al usarlo.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Borrado de tipos](../../../glosario/entradas/b/borrado-de-tipos.md) · [Dataclass congelada](../../../glosario/entradas/d/dataclass-congelada.md) · [Estado imposible](../../../glosario/entradas/e/estado-imposible.md) · [Exhaustividad](../../../glosario/entradas/e/exhaustividad.md) · [Genérico](../../../glosario/entradas/g/generico.md) · [Tipo producto](../../../glosario/entradas/t/tipo-producto.md) · [Tipo suma](../../../glosario/entradas/t/tipo-suma.md) · [Unión de tipos](../../../glosario/entradas/u/union-de-tipos.md) · [Variante](../../../glosario/entradas/v/variante.md) · [Verificador estático](../../../glosario/entradas/v/verificador-estatico.md).

---

[← SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C014.html) · [SE-P05-C015 — Concurrencia elemental →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md)
