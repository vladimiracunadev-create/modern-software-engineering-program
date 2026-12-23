# Reasignación de DNS

[↑ Glosario](../../README.md) · [← Realización](./realizacion.md) · [Rebanada →](./rebanada.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Técnica por la que un nombre devuelve una dirección pública al comprobarlo y una privada al conectarse.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

## Por qué importa

La clase donde se define, [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), existe con este propósito: la clase existe para que dejes de usar la lista OWASP Top 10 como un cartel de diez nombres y la uses como un instrumento: para cada categoría debes poder escribir los casos de abuso concretos, ejecutarlos contra la versión vulnerable y contra la corregida, y contar cuántos acepta cada una.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

Una función que descarga una URL que le da una persona puede ser usada para que el servidor, con su acceso a la red interna, pida recursos que la persona no puede alcanzar (un servicio interno, el servicio de metadatos del proveedor). El experimento define 23 casos (más uno aparte): nombres internos, la dirección de bucle local escrita en decimal, hexadecimal, octal y abreviada (la biblioteca de red las interpreta como `127.0.0.1`), IPv6, un nombre público que resuelve a una dirección privada, `usuario@host`, un sufijo y un prefijo que imitan al host permitido, una reasignación de DNS entre la comprobación y la conexión, una redirección y esquemas que no son web. Se prueban cinco validaciones: ninguna; una **lista negra de cadenas** (`localhost`, `127.0.0.1`…); una **lista blanca por sufijo**;

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md)) son:

- **El informe dice «cumple» y el abuso funciona** — causa: se marca la categoría, no los casos. Corrección: una casilla por recuento de casos aceptados.
- **El documento de otra persona se lee con solo cambiar el número** — causa: se comprueba la sesión, no el dueño. Corrección: autorizar en el servidor por par persona-recurso.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se probó ninguna aplicación ni servicio reales, los casos de abuso los escribió el autor y cinco de las diez categorías no se miden. La clase siguiente, `SE-P38-C012`, aplica el mismo método a la identidad federada, donde el abuso es una aserción manipulada;

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md), [SE-P38-C004](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alcanzabilidad](../a/alcanzabilidad.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [Asignación masiva](../a/asignacion-masiva.md), [Caso de abuso](../c/caso-de-abuso.md), [Consulta parametrizada](../c/consulta-parametrizada.md), [Control de acceso roto](../c/control-de-acceso-roto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.
- [A06:2021 Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/) — componentes vulnerables o desactualizados; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Realización](./realizacion.md) · [Rebanada →](./rebanada.md)
