# SE-P38-C013 — Seguridad en la nube

[← SE-P38-C012 — Identidad federada: SAML y OIDC](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C013.html) · [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de pensar que «está en la nube, luego lo protege el proveedor» y puedas decir, para cada control de un sistema desplegado, de quién es, cómo se comprueba y qué pasa cuando una configuración se desvía. Debes poder leer una política de permisos, un almacenamiento y una regla de red como lo que son: decisiones de configuración que cualquiera con acceso puede cambiar y que la nube aplica sin preguntar si eran las que se querían.

**Por qué aparece aquí.** Las clases `SE-P38-C001` a `SE-P38-C010` trataron la autorización, los secretos y el cumplimiento sobre un sistema abstracto, y `SE-P38-C011` y `SE-P38-C012` añadieron las categorías de abuso de una aplicación y la identidad federada. Esta clase traslada esas ideas a un entorno donde la infraestructura se crea con una llamada a una interfaz y donde el perímetro ya no es una red sino una identidad con permisos. Prepara el taller `SE-P38-C015`, que pide reparar un control aparente, y el proyecto `SE-P38-C016`, que exige evidencia de seguridad verificable.

**Error conceptual que debe corregir.** Creer que el modelo de responsabilidad compartida significa que el proveedor asegura lo que tú despliegas. El proveedor asegura la infraestructura que ofrece; la configuración de tus permisos, tus datos y tus redes es tuya, y es donde se produce la mayoría de las exposiciones.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos hallazgos tiene un conjunto de cuarenta roles escritos «para que funcione»; luego mides qué elimina un recorte al uso observado y a qué costo en peticiones legítimas denegadas; después comparas tres niveles de bloqueo de acceso público de una cuenta y por último cuentas puertos sensibles abiertos al mundo. La secuencia usa predicción, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento: aquí no basta con leer la tabla de responsabilidades, hay que aplicarla a una configuración concreta.

**Evidencia de aprendizaje.** `nube-log.md` con la tabla de hallazgos antes y después del recorte, el costo en denegaciones, la exposición de almacenamiento por nivel de bloqueo y una nota que diga qué control de tu propio despliegue es del proveedor, cuál es tuyo y cómo lo verificas.

**Límite de la conclusión.** Las políticas, los cubos y los grupos de red son sintéticos, con semilla fija, y no pertenecen a ningún proveedor ni a ninguna cuenta real. Las cifras dependen de las probabilidades que eligió el autor y no estiman la frecuencia de estos errores en producción.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Modelo de responsabilidad compartida de AWS | El proveedor se hace cargo de la seguridad «de» la nube y el cliente de la seguridad «en» la nube; el reparto cambia según el servicio. | No fija qué controles concretos te tocan en un servicio que no se describe ahí. |
| Responsabilidad compartida de Microsoft Azure | Describe el reparto por tipo de servicio (local, infraestructura, plataforma y software como servicio) y que los datos y las identidades son siempre del cliente. | No sustituye la lectura de la documentación de cada servicio. |
| Buenas prácticas de IAM de AWS | Recomienda el mínimo privilegio, las credenciales temporales y evitar las claves de larga vida. | No dice qué margen de permisos es adecuado para tu carga. |
| Bloqueo de acceso público de Amazon S3 | Explica que el bloqueo de acceso público a nivel de cuenta o de cubo anula las ACL y políticas públicas. | No dice cuántos cubos reales están expuestos en una organización. |
| NIST SP 800-144 | Analiza las consideraciones de seguridad y privacidad de la computación en la nube pública y que la organización conserva la responsabilidad de sus datos. | No es una lista de controles de un proveedor. |
| Cloud Controls Matrix (Cloud Security Alliance) | Ofrece un catálogo de controles de seguridad en la nube asignado a otros marcos. | No mide la eficacia de un control instalado. |
| OWASP API Security Top 10 (2023) | Incluye la configuración incorrecta de seguridad y el consumo no seguro de recursos entre los riesgos de API. | No cubre toda la configuración de una cuenta de nube. |

## Antes de empezar

Recupera `SE-P38-C003` (mínimo privilegio) y `SE-P38-C006` (secretos y separación de ambientes). La pregunta activa es: **si alguien lee hoy la política de uno de tus roles de servicio, ¿qué puede hacer con él que tu servicio nunca ha necesitado hacer?**

## Prerrequisitos

- Haber completado `SE-P38-C003` y `SE-P38-C006`, o poder explicar el mínimo privilegio y por qué un secreto no va en el repositorio.
- Haber visto `SE-P38-C012` o saber qué es una identidad federada y una credencial temporal.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`fnmatch`, `random`, `statistics`).
- Saber leer una política de permisos como una lista de acciones sobre recursos.

## Problema auténtico

Un equipo despliega la plataforma de entregas en la nube un viernes. Para que el despliegue funcione, el rol del servicio recibe `*:*` («lo ajustamos luego»), un cubo de archivos adjuntos se abre al público para probar una descarga y el puerto de la base de datos se publica para depurar desde casa. El lunes todo funciona y nadie ha tocado esas tres decisiones. Seis meses después, un informe externo encuentra un cubo legible por cualquiera. El equipo pregunta por qué el proveedor «lo permitió»: lo permitió porque era una configuración válida, aplicada tal como se pidió.

## Objetivos observables

Al terminar podrás:

1. repartir los controles de un sistema desplegado entre el proveedor y tu organización según el tipo de servicio;
2. analizar una política de permisos y contar comodines, rutas de escalada y permisos sin uso;
3. recortar permisos al uso observado y medir qué denegaciones de peticiones legítimas causa cada margen;
4. explicar qué cubre cada nivel de bloqueo de acceso público y qué rompe;
5. diseñar una comprobación continua de postura que detecte la deriva entre lo declarado y lo desplegado.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Responsabilidad compartida»; luego «Identidad y permisos», «Datos y almacenamiento» y «Redes»; luego «Analizador de configuración»; luego «Hallazgos»; luego «Corrección declarada en código»; luego «Verificación continua». Retornos: «Verificación continua» lleva a «Analizador de configuración».](../../../site/assets/figures/mermaid-c3759df13d.svg)

El mapa se lee de izquierda a derecha: el reparto de responsabilidades dice qué configuraciones son tuyas; un analizador las convierte en hallazgos; se corrigen en código y se verifican de forma continua porque la configuración cambia. No es una jerarquía: la identidad, los datos y la red se revisan con el mismo ciclo.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Responsabilidad compartida | Evita dejar un control sin dueño porque «era del proveedor». | Tabla de controles con responsable |
| Identidad como perímetro | Un permiso excesivo vale más para el atacante que un puerto abierto. | Hallazgos de permisos por categoría |
| Mínimo privilegio y su costo | Recortar demasiado rompe servicios; recortar poco no protege. | Denegaciones por margen de recorte |
| Almacenamiento público | Es la exposición de datos más repetida y la más evitable. | Cubos expuestos por nivel de bloqueo |
| Redes | Un puerto de administración abierto al mundo se ataca en minutos. | Puertos sensibles abiertos al mundo |
| Cifrado y claves | Cifrar sin separar quién usa la clave no limita a quien ya tiene acceso. | Cubos sin cifrado y sin registro |
| Registro y auditoría | Sin registro de la actividad no se reconstruye un incidente. | Cubos sin registro de acceso |
| Postura continua | La configuración deriva; una auditoría anual la ve tarde. | Comprobación en cada cambio |

## Conceptos y decisiones

### 1. Responsabilidad compartida: quién es dueño de cada control

El proveedor opera la infraestructura física, el hipervisor y los servicios gestionados; el cliente configura lo que despliega encima. La frontera se mueve según el servicio: en una máquina virtual (infraestructura como servicio) tuyo es el sistema operativo y sus parches; en una plataforma gestionada lo es la aplicación y su configuración; en un servicio de software el cliente conserva sobre todo los datos, las identidades y la configuración de acceso. La documentación de Azure lo expresa como una tabla de responsabilidades por tipo de servicio y señala que los datos y las identidades son siempre del cliente; la de AWS distingue seguridad «de» la nube y «en» la nube. La causa de los errores no es que el reparto sea oscuro, sino que se asume la mitad que conviene. El límite: el reparto exacto depende del servicio y se lee en su documentación, no se deduce de una regla general.

| Control | Infraestructura (máquina virtual) | Plataforma gestionada | Software como servicio |
|---|---|---|---|
| Centro de datos y hardware | Proveedor | Proveedor | Proveedor |
| Sistema operativo y parches | Cliente | Proveedor | Proveedor |
| Aplicación y su configuración | Cliente | Cliente | Compartido |
| Identidades y permisos | Cliente | Cliente | Cliente |
| Datos y su clasificación | Cliente | Cliente | Cliente |

La tabla es una simplificación didáctica de lo que describen las dos fuentes de responsabilidad compartida; en un servicio concreto algunas filas se parten.

### 2. La identidad como perímetro y el análisis de permisos

En la nube casi toda acción es una llamada autenticada a una interfaz, así que lo que separa a una persona o un servicio de la infraestructura es el conjunto de permisos de su identidad. El mecanismo de evaluación es siempre el mismo: una política lista acciones, recursos y condiciones, y una acción con comodín (`s3:*`, `*:*`) concede todas las que existan hoy y las que el proveedor añada mañana. La causa de los comodines es práctica: escribir una lista exacta exige saber qué usa el servicio. Algunas combinaciones son rutas de escalada: poder pasar un rol a un servicio (`iam:PassRole`) y crear una función o una máquina (`lambda:CreateFunction`, `ec2:RunInstances`) permite ejecutar código con un rol más potente que el propio. El límite del análisis estático es que ve lo concedido, no lo que una condición o una política de la organización pueda restringir después.

En el experimento, un analizador revisó 40 roles sintéticos de un catálogo de 47 acciones. Los roles concedían de media 14,3 acciones y usaban 4,8; encontró **65 hallazgos**: 6 roles con administrador total, 11 con comodín de servicio, 18 con recurso comodín, 8 con ruta de escalada, 15 con más de la mitad de sus permisos sin uso y 7 con una clave de larga vida. 31 de los 40 roles podían ejecutar alguna acción de las que el autor clasificó como peligrosas.

### 3. Mínimo privilegio y su costo

El recorte consiste en reemplazar la política por la lista de acciones que el rol usó durante una ventana de observación. El mecanismo es sencillo y su costo también: una acción legítima pero rara que no ocurrió en la ventana queda denegada la primera vez que se necesita. En el experimento, 8 de los 40 roles tenían una acción rara legítima fuera de la ventana de 90 días. Se comparan tres márgenes sobre una ventana siguiente:

- **solo lo usado:** 4,8 acciones concedidas de media; 8 roles ven denegada una petición legítima; quedan 7 hallazgos (las claves de larga vida);
- **uso más lectura del servicio:** 6,1 acciones; 6 roles con una denegación; 11 hallazgos;
- **servicio completo:** 9,2 acciones; 1 rol con una denegación; 26 hallazgos y 29 roles con alguna acción peligrosa.

![Barras agrupadas con los hallazgos por categoría en 40 roles: antes de recortar hay 6 administradores totales, 11 comodines de servicio, 18 recursos comodín, 8 rutas de escalada, 15 roles con más de la mitad de permisos sin uso y 7 claves de larga vida, 65 en total; tras recortar al uso de 90 días más lectura del servicio quedan 0, 0, 0, 0, 4 y 7, 11 en total.](../../../content/part-38/figures/se-p38-c013-hallazgos-antes-y-despues-de-recortar.svg)

**Cómo leer la figura.** Cada grupo es una categoría de hallazgo; la barra roja es el número de roles de 40 antes de recortar y la verde, después. Los seis administradores, los 11 comodines de servicio y las ocho rutas de escalada desaparecen; las 7 claves de larga vida no cambian porque ese hallazgo se corrige rotando credenciales, no editando políticas. **Dónde deja de valer:** las políticas son inventadas y las reglas del analizador las eligió el autor; un proveedor real tiene cientos de acciones, condiciones y políticas de la organización que aquí no existen.

![Barras agrupadas con tres márgenes de recorte en 40 roles: solo lo usado concede de media 4,8 acciones y deniega una petición legítima nueva a 8 roles; el uso más la lectura del servicio concede 6,1 y deniega a 6 roles; el servicio completo concede 9,2 y deniega a 1, pero deja 29 roles con acciones peligrosas frente a 22. Las políticas iniciales concedían 14,3 acciones de media.](../../../content/part-38/figures/se-p38-c013-costo-de-recortar-permisos.svg)

**Cómo leer la figura.** Cada grupo es un margen de recorte y tiene tres barras: acciones concedidas de media, roles con una denegación legítima y roles con una acción peligrosa. A más margen, menos denegaciones y más permisos. **Dónde deja de valer:** el 20 % de roles con una acción rara (8 de 40) y la ventana de 90 días son supuestos del autor; 22 roles usan de verdad una acción peligrosa y ningún recorte la quita, porque la usan.

### 4. Credenciales: claves de larga vida frente a temporales

Una clave de acceso de larga vida es un secreto que no caduca: si se filtra (`SE-P38-C006`), sirve hasta que alguien la revoque. Una credencial temporal, obtenida asumiendo un rol por una identidad federada (`SE-P38-C012`), caduca sola y limita la ventana de uso de lo robado. La causa de que sigan existiendo claves de larga vida es la comodidad de las integraciones antiguas. El límite: una credencial temporal robada sirve mientras dure, de modo que reduce el daño sin eliminar la necesidad de registro y de revocación. En el experimento, 7 de los 40 roles conservaban una clave de larga vida y esa cifra no se movió con ningún recorte.

### 5. Almacenamiento público y bloqueo de cuenta

Un cubo es legible públicamente si una ACL o una política del cubo lo concede. El **bloqueo de acceso público** a nivel de cuenta es un control preventivo que anula esas concesiones aunque alguien las escriba; la documentación de S3 describe que puede bloquear las ACL públicas y las políticas públicas por separado. Se compararon tres niveles sobre 50 cubos, 6 de ellos sitios públicos a propósito:

- sin bloqueo: **24 cubos expuestos**, 5 con datos sensibles (6 665 objetos);
- bloqueo solo de ACL: 16 expuestos, 2 sensibles (3 299 objetos);
- bloqueo de ACL y políticas: 0 expuestos, 0 sensibles, pero **6 sitios legítimos dejan de funcionar**.

![Barras agrupadas en 50 cubos, 6 de ellos sitios públicos a propósito: sin bloqueo hay 24 cubos expuestos y 5 con datos sensibles (6 665 objetos); bloqueando solo las ACL, 16 expuestos y 2 sensibles (3 299 objetos); bloqueando todo el acceso público, 0 expuestos y 0 sensibles, pero 6 sitios legítimos dejan de funcionar.](../../../content/part-38/figures/se-p38-c013-almacenamiento-expuesto-y-bloqueo.svg)

**Cómo leer la figura.** Cada grupo es un nivel de bloqueo y tiene tres barras: cubos expuestos, expuestos con datos sensibles y sitios legítimos rotos. El bloqueo total deja las dos primeras en cero y sube la tercera a 6. **Dónde deja de valer:** las probabilidades de exposición (0,18 para ACL y 0,2 para política) son inventadas; el bloqueo de un proveedor real tiene más modos y excepciones. La corrección de los seis sitios es servirlos mediante una red de distribución con acceso restringido al origen, no relajar el bloqueo de toda la cuenta.

### 6. Redes, cifrado, claves y registro

Un grupo de seguridad es una lista de reglas de entrada; una regla abierta a `0.0.0.0/0` en un puerto de administración o de base de datos (22, 3389, 5432, 3306, 6379) lo expone a un escaneo de todo internet. En los 40 grupos de red sintéticos hubo **16 reglas** sensibles abiertas al mundo repartidas en **14 grupos**. El cifrado en reposo protege contra el acceso al medio de almacenamiento, no contra quien tiene permiso de leer a través de la interfaz: por eso la política de la clave importa tanto como el cifrado. 27 de los 50 cubos no estaban cifrados y 35 no tenían registro de acceso; sin registro, `SE-P38-C014` no tendría con qué reconstruir el incidente. Estas cifras muestran el mecanismo de un recuento, no la frecuencia real de esos defectos.

### 7. Postura continua, infraestructura como código y metadatos

La configuración de una cuenta cambia varias veces al día. Declarar la infraestructura como código permite analizarla antes de desplegar (los mismos hallazgos de este análisis) y detectar la deriva comparando lo declarado con lo existente; las herramientas de gestión de postura hacen esta comparación de forma continua. La causa de la deriva son los cambios manuales de emergencia que nadie traslada al código. Un último mecanismo ata esta clase a `SE-P38-C011`: el servicio de metadatos de una máquina entrega credenciales temporales a quien pueda hacer una solicitud desde ella; una función que descarga una URL sin validar (SSRF) puede pedirlas, así que el rol de esa máquina debe tener el mínimo posible. El límite: el análisis de código declarado no ve lo que se creó fuera de él.

## Definiciones de trabajo

- **[responsabilidad compartida](../../../glosario/entradas/r/responsabilidad-compartida.md):** reparto de los controles de seguridad entre el proveedor de nube y el cliente, que cambia según el tipo de servicio.
- **[bloqueo de acceso público](../../../glosario/entradas/b/bloqueo-de-acceso-publico.md):** control de cuenta o de cubo que anula las concesiones públicas de ACL y políticas.
- **[ruta de escalada](../../../glosario/entradas/r/ruta-de-escalada.md):** combinación de permisos que permite obtener otros más potentes que los propios.
- **[credencial temporal](../../../glosario/entradas/c/credencial-temporal.md):** credencial que caduca sola, obtenida asumiendo un rol.
- **[deriva de configuración](../../../glosario/entradas/d/deriva-de-configuracion.md):** diferencia entre la configuración declarada y la desplegada.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

Tres políticas para un rol que solo usa `s3:GetObject` y `ec2:DescribeInstances`. Antes de ejecutar, predice cuántas acciones sin uso concede cada una.

```python
import fnmatch
catalogo = ["s3:GetObject", "s3:PutBucketPolicy", "iam:PassRole", "iam:CreateUser", "ec2:RunInstances", "ec2:DescribeInstances"]
def expande(pol): return {c for c in catalogo if any(fnmatch.fnmatchcase(c, a) for a in pol)}
usadas = {"s3:GetObject", "ec2:DescribeInstances"}
for nombre, pol in (("comodin", ["*:*"]), ("por_servicio", ["s3:*", "ec2:*"]), ("por_uso", sorted(usadas))):
    e = expande(pol); print(nombre, len(e), len(e - usadas), "iam:PassRole" in e)
```

Resultado, ejecutado: `comodin 6 4 True`, `por_servicio 4 2 False` y `por_uso 2 0 False`. El comodín concede seis acciones, cuatro sin uso, e incluye `iam:PassRole`; el comodín por servicio concede dos sin uso y deja fuera `iam:PassRole`; la política por uso no concede nada que no se use. Es el problema auténtico del rol de despliegue, reducido a seis acciones.

## Ejemplo profesional

La plataforma declara su infraestructura en código y revisa cada cambio con un analizador: ningún rol con `*:*`, ningún recurso comodín sin justificación escrita y ningún cubo con ACL pública. Cada rol parte de la lista de acciones del despliegue, con un margen de lectura, y se recorta cada trimestre con el registro de uso; las denegaciones de ese trimestre se revisan una a una antes de ampliar. La cuenta tiene el bloqueo de acceso público activado y los archivos adjuntos se sirven por una red de distribución. Compara esta organización con el viernes del problema auténtico en tres puntos: quién puede cambiar un permiso, cómo se descubre una exposición y cuánto tarda en corregirse.

## Práctica guiada

1. Escribe tu predicción de hallazgos para 40 roles y ejecuta `python scripts/experiments_part38_amp.py nube`.
2. Reproduce el ejemplo mínimo y añade una cuarta política con `iam:*` para ver qué ruta de escalada abre.
3. Cambia el margen de recorte y anota acciones concedidas y denegaciones para cada uno.
4. Cuenta, en los 50 cubos, cuántos quedan expuestos en cada nivel de bloqueo y por qué los 6 sitios se rompen.
5. Diseña la regla de red que haría que una apertura al mundo de un puerto de base de datos falle en revisión.
6. Redacta `nube-log.md` y pide a otra persona que reproduzca las cifras desde un checkout limpio.

## Ejercicios

1. **Responsabilidad:** completa la tabla de controles para un servicio concreto de tu proveedor leyendo su documentación y marca las filas partidas.
2. **Permisos:** escribe la política mínima de un servicio que lee archivos adjuntos y escribe un registro, con sus recursos.
3. **Escalada:** explica por qué `iam:PassRole` más `lambda:CreateFunction` es una ruta de escalada y cómo la limita una condición.
4. **Recorte:** decide qué margen aplicarías a un rol de despliegue que se usa una vez al mes y justifícalo con el costo de una denegación.

## Reto verificable

Entrega `nube-log.md` con la tabla de 65 hallazgos y de los 11 posteriores al recorte, la comparación de márgenes, los tres niveles de bloqueo y el recuento de puertos abiertos. Se aprueba si otra persona obtiene las mismas cifras con la misma semilla y puede explicar por qué el hallazgo de claves de larga vida no se corrige recortando. No se aprueba por reducir hallazgos sin declarar las denegaciones que causa.

## Caso conductor

La plataforma de entregas guarda archivos adjuntos y una base de datos, y tiene una función que descarga imágenes de una URL (`SE-P38-C011`). Revisa tres cosas: el rol de esa función, el almacenamiento de los adjuntos y la regla de red de la base de datos. Cambia después una sola decisión, publicar un sitio de documentación desde un cubo, y decide qué parte del bloqueo de cuenta se mantiene y cómo se sirve el sitio.

## Preguntas frecuentes

### ¿El proveedor garantiza que mis datos no se expongan?

No. Protege la infraestructura que ofrece; la decisión de hacer público un cubo o abrir un puerto es una configuración del cliente y se aplica tal como se pide.

### ¿Recortar permisos al uso siempre es lo mejor?

No siempre. En el experimento, ajustar a lo usado dejó 8 roles de 40 con una petición legítima denegada; el margen es una decisión de riesgo, no un valor óptimo universal.

### ¿Por qué no bloquear todo el acceso público de la cuenta y ya?

Porque rompe los sitios que deben ser públicos: 6 en el experimento. Se bloquea la cuenta y se sirven esos sitios por un camino explícito.

### ¿Un analizador de configuración sustituye una auditoría?

No. Encuentra patrones conocidos en lo declarado; no ve lo que se creó fuera del código ni los defectos de lógica de la aplicación.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un rol recortado deja de funcionar**. Aplica el margen «solo lo usado» a un rol con una acción rara legítima. **Síntoma:** una operación mensual falla con denegación. **Hipótesis rivales:** (a) el rol perdió un permiso por el recorte; (b) el recurso cambió de nombre. **Prueba:** busca la acción denegada en el registro y compárala con la política recortada. **Causa:** la acción no ocurrió en la ventana de 90 días. **Corrección:** añadir esa acción con su recurso y documentar por qué. **Regresión:** una prueba que ejecute la operación mensual con el rol recortado.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un cubo legible por cualquiera | ACL o política pública sin bloqueo de cuenta | Activar el bloqueo y servir lo público por una ruta explícita |
| Un rol con `*:*` «temporal» | Se escribió para que funcione y no se revisó | Analizador en cada cambio y recorte trimestral |
| El recorte rompe una operación rara | Ventana de observación corta | Revisar denegaciones y ampliar con justificación |
| Una clave de larga vida filtrada sigue sirviendo | No caduca ni se rota | Credenciales temporales y rotación |
| El puerto de la base de datos abierto al mundo | Regla de depuración que se quedó | Regla denegada en revisión y acceso por un salto controlado |

## Entorno y archivos clave

```text
work/SE-P38-C013/
├── README.md
├── politicas/
│   └── roles.json
├── analizador/
│   └── reglas.py
└── evidence/nube-log.md
```

El `README` declara plataforma, versión de Python, semillas (3813 y 3814) y comandos. El experimento es `python scripts/experiments_part38_amp.py nube` y usa `fnmatch`, `random` y `statistics`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). No hay ninguna cuenta ni proveedor real: todo está inventado.

## Seguridad, ética y accesibilidad

- usa solo una cuenta de laboratorio propia con presupuesto limitado si pruebas contra un proveedor real, y nunca la de producción;
- no pongas credenciales reales en el repositorio ni en las políticas de ejemplo;
- no escanees redes ni cuentas ajenas: este análisis solo se aplica a configuración que administras;
- registra las excepciones (un sitio público a propósito) con su responsable y su fecha de revisión;
- describe los informes con texto y tablas, no solo con colores, para que se lean con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «haz que el despliegue funcione» tiende a ampliar permisos hasta que deja de fallar y a abrir lo que bloquea. Pídele que declare cada permiso con el uso que lo justifica, que no use comodines sin explicarlo, que ejecute el analizador antes de proponer el cambio y que enumere las denegaciones que un recorte puede causar. Revisa especialmente cualquier acción que cree identidades o pase roles: es la ruta de escalada del experimento.

## Transferencia

Traslada el análisis a otro dominio persistente (por ejemplo, un servicio de reservas ficticio): cambia el catálogo de acciones y los roles y conserva el procedimiento de contar hallazgos, recortar con distintos márgenes y medir denegaciones. La transferencia está lograda cuando explicas qué dependía de los 40 roles inventados y qué es un principio general de la seguridad en la nube.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación del reparto de responsabilidades con una tabla propia |
| corrección | hallazgos, denegaciones y exposición reproducibles |
| diseño | margen de recorte justificado por su costo en denegaciones |
| diagnóstico | reproducción de una denegación con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: cuentas reales, condiciones y políticas de la organización |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [AWS: modelo de responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/) — reparto entre seguridad «de» la nube y «en» la nube; autoridad: proveedor (documentación oficial).
- [Microsoft Azure: responsabilidad compartida en la nube](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) — reparto por tipo de servicio; autoridad: proveedor (documentación oficial).
- [AWS IAM: buenas prácticas de seguridad](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) — mínimo privilegio y credenciales temporales; autoridad: proveedor (documentación oficial).
- [Amazon S3: bloqueo de acceso público](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) — control que anula las ACL y políticas públicas; autoridad: proveedor (documentación oficial).
- [NIST SP 800-144: Guidelines on Security and Privacy in Public Cloud Computing](https://csrc.nist.gov/pubs/sp/800/144/final) — consideraciones de seguridad y privacidad en la nube pública; autoridad: NIST.
- [Cloud Controls Matrix](https://cloudsecurityalliance.org/research/cloud-controls-matrix) — catálogo de controles de seguridad en la nube; autoridad: Cloud Security Alliance.
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — riesgos de API, incluida la configuración incorrecta; autoridad: OWASP.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real, y el experimento no usa ningún proveedor. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron con código 200; no se verificó el contenido de cada página más allá de su disponibilidad y de la lectura de su propósito.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se analizó ninguna cuenta real, las probabilidades de los errores las eligió el autor y las reglas del analizador son un subconjunto didáctico. La clase siguiente, `SE-P38-C014`, toma el otro lado: cuando una de estas configuraciones falla y hay un incidente, qué se registra, cómo se reconstruye y cómo se preserva la evidencia.

## Glosario

- **[mínimo privilegio](../../../glosario/entradas/m/minimo-privilegio.md):** conceder solo los permisos que una identidad necesita para su tarea.
- **[comodín](../../../glosario/entradas/c/comodin.md):** patrón (`*`) que concede todas las acciones o recursos que coincidan, también los futuros.
- **[gestión de postura](../../../glosario/entradas/g/gestion-de-postura.md):** comprobación continua de que la configuración desplegada cumple la deseada.
- **[infraestructura como código](../../../glosario/entradas/i/infraestructura-como-codigo.md):** declaración de la infraestructura en archivos revisables y desplegables.
- **[servicio de metadatos](../../../glosario/entradas/s/servicio-de-metadatos.md):** interfaz local de una máquina que entrega datos y credenciales temporales a quien la consulte.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Bloqueo de acceso público](../../../glosario/entradas/b/bloqueo-de-acceso-publico.md) · [Comodín](../../../glosario/entradas/c/comodin.md) · [Credencial temporal](../../../glosario/entradas/c/credencial-temporal.md) · [Deriva de configuración](../../../glosario/entradas/d/deriva-de-configuracion.md) · [Gestión de postura](../../../glosario/entradas/g/gestion-de-postura.md) · [Infraestructura como código](../../../glosario/entradas/i/infraestructura-como-codigo.md) · [Mínimo privilegio](../../../glosario/entradas/m/minimo-privilegio.md) · [Responsabilidad compartida](../../../glosario/entradas/r/responsabilidad-compartida.md) · [Ruta de escalada](../../../glosario/entradas/r/ruta-de-escalada.md) · [Servicio de metadatos](../../../glosario/entradas/s/servicio-de-metadatos.md).

---

[← SE-P38-C012 — Identidad federada: SAML y OIDC](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C013.html) · [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)
