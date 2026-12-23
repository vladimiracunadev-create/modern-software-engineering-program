# Control de acceso roto

[↑ Glosario](../../README.md) · [← Control aparente](./control-aparente.md) · [Controlador →](./controlador.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Fallo por el que una persona autenticada hace algo para lo que no tiene permiso, normalmente sobre un objeto, una propiedad o una función.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

## Por qué importa

En [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), el tema «Control de acceso roto (A01)» importa porque es la categoría más frecuente de la edición y no la detecta ninguna herramienta que no conozca tu modelo de dueños.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La edición 2021 de la lista agrupa diez categorías que, según su propia descripción, se ordenan con datos de prevalencia aportados por organizaciones y con una encuesta a profesionales. Una categoría no es un defecto: agrupa muchos defectos con una causa común. **Control de acceso roto** agrupa leer el objeto de otra persona, ejecutar una función de administración sin serlo y modificar un campo que no debía ser editable; **configuración insegura** agrupa un valor por defecto, un puerto abierto y un mensaje de error con demasiado detalle. Convertir una categoría en casos obliga a decidir qué debe impedir el control y a quién.

## Ejemplo

Caso medido en la sección «Control de acceso roto (A01): autenticar no es autorizar» de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La aplicación del experimento tiene cuatro personas, doce documentos con dueño y tres rutas de administración. La **versión vulnerable** comprueba que hay una sesión y nada más: cualquier persona autenticada puede leer, editar o borrar el documento de otra, entrar en una ruta de administración cuya dirección «no está enlazada» y enviar en su perfil un campo `rol` que el servidor copia sin mirar (asignación masiva). La causa es que la decisión de acceso se tomó en la identidad (¿quién eres?) y no en el par persona-recurso (¿esto es tuyo?).

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md)) son:

- **El informe dice «cumple» y el abuso funciona** — causa: se marca la categoría, no los casos. Corrección: una casilla por recuento de casos aceptados.
- **El documento de otra persona se lee con solo cambiar el número** — causa: se comprueba la sesión, no el dueño. Corrección: autorizar en el servidor por par persona-recurso.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Control de acceso roto** agrupa leer el objeto de otra persona, ejecutar una función de administración sin serlo y modificar un campo que no debía ser editable; ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md), [SE-P38-C004](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Función](../f/funcion.md), [Objeto](../o/objeto.md), [Permiso](../p/permiso.md), [Propiedad](../p/propiedad.md), [Alcanzabilidad](../a/alcanzabilidad.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.
- [A06:2021 Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/) — componentes vulnerables o desactualizados; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Control aparente](./control-aparente.md) · [Controlador →](./controlador.md)
