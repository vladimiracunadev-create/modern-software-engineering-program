# Cancelación

[↑ Glosario](../../README.md) · [← Canario](./canario.md) · [Cancelación cooperativa →](./cancelacion-cooperativa.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Cancelación pierde información al restar valores cercanos.

Tomado del glosario de [SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md).

## Por qué importa

La clase donde se define, [SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md), existe con este propósito: la clase existe para evaluar precisión según representación, propagación del error y tolerancia ligada a la escala.

## Cómo funciona

Según [SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md):

La segunda es la *cancelación*: restar valores casi iguales borra los dígitos en común y deja el error de redondeo como resultado dominante. `(1 + 1e-16) - 1` es `0.0` en lugar de `1e-16`, y `0.1 + 0.2 - 0.3` es `5.551115123125783e-17` en lugar de cero. La tercera es que la suma de floats no es asociativa: `(a + b) + c` puede diferir de `a + (b + c)`. Un acumulador que suma `1e16` y luego diez veces `1.0` con un bucle simple vuelve a `1e16`; `math.fsum` devuelve `1.000000000000001e+16`, el valor correcto. Por eso los resultados de una reducción en paralelo pueden diferir según el número de hilos, y por eso las pruebas numéricas comparan con tolerancia y no con igualdad exacta.

## Ejemplo

Caso medido en la sección «Cómo se pierde información: absorción, cancelación y orden de las operaciones» de [SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md):

Entre dos `double` consecutivos hay un hueco que crece con la magnitud, medido en ULP (*unit in the last place*). Cerca de 1 el hueco es de unos 2,2 × 10⁻¹⁶ (el épsilon de máquina); cerca de 10¹⁶ es 2. La primera consecuencia es la *absorción*: `1e16 + 1` es igual a `1e16`, porque 1 es menor que la mitad del hueco; un acumulador grande ignora sumandos pequeños. Con enteros pasa algo parecido en el límite 2⁵³: `float(2**53) + 1 == float(2**53)` es verdadero, y por encima de 2⁵³ un `float` ya no representa todos los enteros.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md)) son:

- **centavos faltantes** — causa: float usado sin política decimal. Corrección: usa entero escalado o Decimal con redondeo.
- **prueba pasa en Python y falla al integrar** — causa: ancho externo omitido. Corrección: valida rango del contrato.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md)) son: No es análisis numérico completo. `SE-P01-C005` sigue las operaciones desde instrucciones y registros.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Valor](../v/valor.md), [NaN](../n/nan.md), [Precisión](../p/precision.md), [Rango](../r/rango.md), [Redondeo](../r/redondeo.md), [ULP](../u/ulp.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C004 — Enteros, coma flotante, precisión y errores numéricos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

**También se usa en** (68 clases más lo mencionan; las que más):

[SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P34-C004](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md), [SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md), [SE-P06-C007](../../../classes/part-06-paradigmas-de-programacion/se-p06-c007-programacion-orientada-a-eventos/README.md), [SE-P06-C008](../../../classes/part-06-paradigmas-de-programacion/se-p06-c008-programacion-reactiva-y-flujos/README.md), [SE-P04-C009](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md), [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P44-C008](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c008-propiedad-intelectual-contratos-y-etica/README.md).

**Aparece en los casos de estudio:** [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Canario](./canario.md) · [Cancelación cooperativa →](./cancelacion-cooperativa.md)
