# Máscara

[↑ Glosario](../../README.md) · [← Margen de contribución](./margen-de-contribucion.md) · [Matriz →](./matriz.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Máscara selecciona posiciones mediante operaciones bit a bit.

Tomado del glosario de [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md).

## Por qué importa

La clase donde se define, [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md), existe con este propósito: la clase existe para interpretar un valor binario solo cuando se declaran base, ancho, signo y orden de bytes.

## Cómo funciona

Según [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md):

Esta regla hace que sumar *da la vuelta*. En ocho bits, `127 + 1` produce `10000000`, que con signo es `-128`: el acarreo que sale del byte se descarta y el resultado cae fuera del rango. La Figura 3 lo muestra con cuatro bits, donde la vuelta es visible en un círculo. Python no muestra este comportamiento porque sus enteros no tienen ancho; para simularlo se impone una máscara. La expresión `((n & 0xFF) ^ 0x80) - 0x80` interpreta los ocho bajos de `n` como un byte con signo: aplicada a 128 da `-128`, y a 255 da `-1`, tal como `int.from_bytes(b'\xff', 'big', signed=True)`. El mismo `0xff` vale 255 sin signo y -1 con signo; el patrón no decide.

Según [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md):

Un segundo fallo controlado explora el desbordamiento. Serializa en dos bytes sin signo el valor 65 535 y luego 65 536: `int.to_bytes` lanza `OverflowError: int too big to convert`, lo que convierte el error en visible. Ahora repite con la máscara `& 0xFFFF`: el valor 65 536 se transforma en 0 sin avisar. **Síntoma:** un identificador se repite tras 65 536 eventos y dos registros distintos colisionan. **Causa:** se eligió truncar en silencio en lugar de rechazar o ampliar el ancho. **Corrección:** el contrato define qué hacer fuera de rango (rechazar, ampliar a cuatro bytes con una versión de formato o usar aritmética de secuencia) y los vectores de prueba incluyen 0, 65 535, 65 536 y -1.

## Ejemplo

Caso medido en la sección «Máscaras y desplazamientos: banderas sin ambigüedad» de [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md):

Muchos formatos empaquetan varias decisiones en un campo: permisos, estados, opciones. Las operaciones bit a bit permiten leerlas y modificarlas sin tocar el resto. `&` conserva los bits presentes en ambos operandos (útil para *probar* o *borrar* con una máscara), `|` combina (*activar*), `^` invierte los bits indicados, `~` invierte todos y `<<`, `>>` desplazan. Con `0b1010` y `0b0110`: `&` da `0b0010` (2), `|` da `0b1110` (14), `^` da `0b1100` (12), `~0b1010 & 0xF` da `0b0101` (5), `1 << 3` da 8 y `0b1000 >> 2` da 2.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md)) son:

- **conversión aprendida de memoria** — causa: falta modelo posicional. Corrección: reconstruye pesos y suma.
- **overflow no aparece en Python** — causa: entero arbitrario oculta ancho. Corrección: valida rango o usa serialización fija.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Python no muestra este comportamiento porque sus enteros no tienen ancho; para simularlo se impone una máscara. ([SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Operación](../o/operacion.md), [Base](../b/base.md), [Bit](../b/bit.md), [Byte](../b/byte.md), [Endianess](../e/endianess.md), [Overflow](../o/overflow.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C002 — Bits, bytes, bases numéricas y representación](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P03-C003](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md), [SE-P02-C003](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md), [SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md), [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md), [SE-P03-C002](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md), [SE-P22-C001](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c001-hardware-firmware-y-software-embebido/README.md), [SE-P39-C001](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c001-build-reproducible-y-hermetico/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Margen de contribución](./margen-de-contribucion.md) · [Matriz →](./matriz.md)
