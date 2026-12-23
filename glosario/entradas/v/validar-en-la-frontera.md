# Validar en la frontera

[↑ Glosario](../../README.md) · [← Validador de subida](./validador-de-subida.md) · [Valla →](./valla.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

El esquema y las reglas se aplican donde el dato entra al sistema, con un motivo de rechazo que diga qué campo y qué regla falló, sin repetir el dato recibido si es sensible. Validar en el interior es redundante si la frontera lo hizo, y validar solo en el interior significa que los datos incorrectos ya circularon. La política habitual es validar en la frontera, comprobar los invariantes internos con contratos (`SE-P13-C003`) y registrar los rechazos como señal de calidad de las integraciones.

Explicación de la sección «Validar en la frontera» de [SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md).

## Por qué importa

En [SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md), el tema «Validar en la frontera» importa porque la validación pertenece donde entra el dato, con un motivo de rechazo útil.

En [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), el tema «Validar en la frontera» importa porque un dato roto se descubre donde nace.

## Cómo funciona

Según [SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md), en la sección «Validar en la frontera»:

El esquema y las reglas se aplican donde el dato entra al sistema, con un motivo de rechazo que diga qué campo y qué regla falló, sin repetir el dato recibido si es sensible. Validar en el interior es redundante si la frontera lo hizo, y validar solo en el interior significa que los datos incorrectos ya circularon. La política habitual es validar en la frontera, comprobar los invariantes internos con contratos (`SE-P13-C003`) y registrar los rechazos como señal de calidad de las integraciones.

Según [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), en la sección «Validar en la frontera»:

Una **frontera** es el lugar donde los datos entran al programa: lectura de archivos, argumentos de la línea de órdenes, respuestas de red, entradas de otro módulo que no controlas. Dentro del núcleo se asume que los datos ya cumplen el contrato; en la frontera se comprueba. La razón es de costo del diagnóstico: cada etapa que atraviesa un dato roto añade código bajo sospecha. Hay tres políticas para un dato inválido. **Rechazar** (lanzar o devolver un error con mensaje y identificador del registro): el defecto se ve donde nació. **Aislar** (apartar el registro a una lista de rechazados y seguir con los demás): útil cuando el servicio debe continuar, con la condición de contar y mostrar lo apartado.

El experimento usó 2 000 registros sintéticos con una probabilidad por registro; 602 tenían un valor `None` o fuera del rango de 0 a 1 (y algunos más venían como texto numérico, que ambas tuberías convertían bien). La tubería silenciosa convirtió `None` en 0 y recortó al rango; la estricta aceptó el texto numérico y rechazó lo inválido.

**Cómo leer la figura.** La primera barra es la cantidad de registros inválidos (602); la segunda, los resultados erróneos que la tubería silenciosa dejó salir sin ningún aviso (601); la tercera, los registros que la estricta rechazó con mensaje (602); la cuarta, sus resultados erróneos (0). La diferencia 602 frente a 601 es un registro cuyo valor roto coincidió por azar con el correcto: la corrección silenciosa a veces acierta, y por eso nadie lo nota. **Dónde deja de valer:** rechazar todo lo dudoso es inadmisible si el servicio debe seguir con datos parciales; entonces se aísla y se mide la proporción de rechazados. Los registros y las reglas son del autor, no una medida de un sistema real.

## Ejemplo

Caso medido en la sección «Validar en la frontera» de [SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md):

El esquema y las reglas se aplican donde el dato entra al sistema, con un motivo de rechazo que diga qué campo y qué regla falló, sin repetir el dato recibido si es sensible. Validar en el interior es redundante si la frontera lo hizo, y validar solo en el interior significa que los datos incorrectos ya circularon. La política habitual es validar en la frontera, comprobar los invariantes internos con contratos (`SE-P13-C003`) y registrar los rechazos como señal de calidad de las integraciones.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El informe es plausible y falso** — causa: una etapa corrige en silencio un dato roto. Corrección: validar en la frontera y rechazar o aislar. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2): conteos idénticos y tiempos distintos. No se usó una biblioteca de validación completa, las fechas se sortearon de forma independiente y no se midió ninguna integración real. La siguiente clase coloca este esquema dentro de contratos de interfaz y de eventos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Bisección](../b/biseccion.md), [Bitácora de depuración](../b/bitacora-de-depuracion.md), [Defecto](../d/defecto.md), [Esquema abierto](../e/esquema-abierto.md), [Esquema cerrado](../e/esquema-cerrado.md), [Esquema de datos](../e/esquema-de-datos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P13-C006 — Esquemas de datos y validación](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), [SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), [SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP: Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) — validar en la frontera, listas permitidas y límites; autoridad: OWASP.
- [JSON Schema 2020-12: Validation](https://json-schema.org/draft/2020-12/json-schema-validation) — palabras clave de validación y su semántica; autoridad: proyecto JSON Schema.
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/) — guía oficial de uso, incluido `additionalProperties`; autoridad: proyecto JSON Schema.
- [RFC 8259: The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259) — sintaxis y tipos de JSON; autoridad: IETF.
- [OWASP: Regular expression Denial of Service](https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS) — retroceso exponencial como vector de ataque; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Validador de subida](./validador-de-subida.md) · [Valla →](./valla.md)
