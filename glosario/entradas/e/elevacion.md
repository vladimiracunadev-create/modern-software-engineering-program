# Elevación

[↑ Glosario](../../README.md) · [← Elemento semántico](./elemento-semantico.md) · [Elicitación →](./elicitacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Cambio a un contexto con más autoridad.

Definición de trabajo de [SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md).

## Por qué importa

En [SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md), el tema «Elevación» importa porque crea un contexto más poderoso

## Cómo funciona

Según [SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md):

UAC separa el uso cotidiano de un token elevado; aceptar una elevación amplía la autoridad del proceso completo. La documentación de Access Control detalla el modelo. El kit de diagnóstico multiplataforma evita “traducir” ACL de Windows a permisos POSIX como si fueran equivalentes.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md):

Un servicio fue instalado por una cuenta administrativa y su configuración quedó inaccesible a la identidad de servicio. En vez de ejecutar el servicio como administrador, se asigna lectura al sujeto específico sobre el objeto específico y se valida que no obtuvo escritura ni acceso a otros secretos.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md)) son:

- **“Funciona como administrador” se declara solución** — causa: se ocultó la regla que denegó acceso. Corrección: reproducir sin elevar e identificar capacidad mínima.
- **Se aplica acceso universal** — causa: se confunde disponibilidad con autorización. Corrección: definir quién necesita qué acción y limitar alcance.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- UAC separa el uso cotidiano de un token elevado; aceptar una elevación amplía la autoridad del proceso completo. ([SE-P02-C003](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C002](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c002-sistemas-de-archivos-rutas-enlaces-y-metadatos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contextos](../c/contextos.md), [ACL](../a/acl.md), [Autenticación](../a/autenticacion.md), [Autorización](../a/autorizacion.md), [Mínimo privilegio](../m/minimo-privilegio.md), [Objeto](../o/objeto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C003 — Usuarios, grupos, permisos y elevación de privilegios](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P38-C001](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md), [SE-P02-C001](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c001-windows-linux-macos-y-sus-modelos-operativos/README.md), [SE-P02-C002](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c002-sistemas-de-archivos-rutas-enlaces-y-metadatos/README.md), [SE-P12-C008](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-P01-C011](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md), [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), [SE-P02-C008](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) — delimita el contrato técnico que debe cumplirse al explicar autorización como evaluación de identidad, pertenencia, ACL y elevación.
- [The Open Group — File Access Permissions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap04.html#tag_04_05) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Microsoft Learn — Access Control](https://learn.microsoft.com/windows/win32/secauthz/access-control) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [Microsoft Learn — How User Account Control works](https://learn.microsoft.com/windows/security/application-security/application-control/user-account-control/how-it-works) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.

---

[↑ Glosario](../../README.md) · [← Elemento semántico](./elemento-semantico.md) · [Elicitación →](./elicitacion.md)
