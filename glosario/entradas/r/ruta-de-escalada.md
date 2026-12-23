# Ruta de escalada

[↑ Glosario](../../README.md) · [← Ruta crítica](./ruta-critica.md) · [Ruta vertical →](./ruta-vertical.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Combinación de permisos que permite obtener otros más potentes que los propios.

Definición de trabajo de [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md).

## Por qué importa

La clase donde se define, [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md), existe con este propósito: la clase existe para que dejes de pensar que «está en la nube, luego lo protege el proveedor» y puedas decir, para cada control de un sistema desplegado, de quién es, cómo se comprueba y qué pasa cuando una configuración se desvía.

## Cómo funciona

Según [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md):

En la nube casi toda acción es una llamada autenticada a una interfaz, así que lo que separa a una persona o un servicio de la infraestructura es el conjunto de permisos de su identidad. El mecanismo de evaluación es siempre el mismo: una política lista acciones, recursos y condiciones, y una acción con comodín (`s3:*`, `*:*`) concede todas las que existan hoy y las que el proveedor añada mañana. La causa de los comodines es práctica: escribir una lista exacta exige saber qué usa el servicio. Algunas combinaciones son rutas de escalada: poder pasar un rol a un servicio (`iam:PassRole`) y crear una función o una máquina (`lambda:CreateFunction`, `ec2:RunInstances`) permite ejecutar código con un rol más potente que el propio.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md):

La plataforma declara su infraestructura en código y revisa cada cambio con un analizador: ningún rol con `*:*`, ningún recurso comodín sin justificación escrita y ningún cubo con ACL pública. Cada rol parte de la lista de acciones del despliegue, con un margen de lectura, y se recorta cada trimestre con el registro de uso; las denegaciones de ese trimestre se revisan una a una antes de ampliar. La cuenta tiene el bloqueo de acceso público activado y los archivos adjuntos se sirven por una red de distribución.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md)) son:

- **Un cubo legible por cualquiera** — causa: ACL o política pública sin bloqueo de cuenta. Corrección: activar el bloqueo y servir lo público por una ruta explícita.
- **Un rol con `*:*` «temporal»** — causa: se escribió para que funcione y no se revisó. Corrección: analizador en cada cambio y recorte trimestral.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Los seis administradores, los 11 comodines de servicio y las ocho rutas de escalada desaparecen; las 7 claves de larga vida no cambian porque ese hallazgo se corrige rotando credenciales, no editando políticas. ([SE-P38-C013](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md), [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md), [SE-P38-C012](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Combinación](../c/combinacion.md), [Permiso](../p/permiso.md), [Bloqueo de acceso público](../b/bloqueo-de-acceso-publico.md), [Comodín](../c/comodin.md), [Credencial temporal](../c/credencial-temporal.md), [Deriva de configuración](../d/deriva-de-configuracion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [AWS: modelo de responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/) — reparto entre seguridad «de» la nube y «en» la nube; autoridad: proveedor (documentación oficial).
- [Microsoft Azure: responsabilidad compartida en la nube](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) — reparto por tipo de servicio; autoridad: proveedor (documentación oficial).
- [AWS IAM: buenas prácticas de seguridad](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) — mínimo privilegio y credenciales temporales; autoridad: proveedor (documentación oficial).
- [Amazon S3: bloqueo de acceso público](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) — control que anula las ACL y políticas públicas; autoridad: proveedor (documentación oficial).
- [NIST SP 800-144: Guidelines on Security and Privacy in Public Cloud Computing](https://csrc.nist.gov/pubs/sp/800/144/final) — consideraciones de seguridad y privacidad en la nube pública; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Ruta crítica](./ruta-critica.md) · [Ruta vertical →](./ruta-vertical.md)
