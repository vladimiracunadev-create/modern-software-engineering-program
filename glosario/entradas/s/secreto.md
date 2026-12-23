# Secreto

[↑ Glosario](../../README.md) · [← Seccionamiento](./seccionamiento.md) · [Secreto centinela →](./secreto-centinela.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Un **secreto** es un dato cuya divulgación permite o facilita una acción no autorizada ([SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md)). [SE-P18-C003](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md) lo concreta como un valor cuya divulgación da acceso o daña a alguien: contraseñas, tokens, claves; [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md), como un valor cuyo conocimiento concede una capacidad. No es lo mismo que un dato personal ni que un dato privado: lo define lo que permite hacer a quien lo posee.

## Por qué importa

Un secreto se usa para demostrar identidad y se vuelve una vulnerabilidad cuando se copia al lugar equivocado: el repositorio, un registro, una imagen, un mensaje de chat ([SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md)). La mayoría de los incidentes con secretos no son criptográficos: son de manejo. Cambia dónde se guardan, quién los ve y cuánto tiempo valen.

## Cómo funciona

[SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md), con la guía de OWASP, propone:

- **centralizarlos** en un almacén con control de acceso y auditoría;
- **rotarlos** (cambiarlos periódicamente y tras sospecha);
- **no incluirlos en el código**;
- **preferir credenciales de vida corta** emitidas a cada servicio.

La razón es la contención: un secreto en un solo lugar y con caducidad corta limita cuánto tiempo y a quién sirve si se filtra. [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md) añade una regla útil: un secreto sin dueño y sin fecha de caducidad es un incidente esperando. En configuración ([SE-P18-C003](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md)), los secretos no deben pasar por argumentos de línea de comandos (visibles en la lista de procesos) ni por registros.

Una causa frecuente de persistencia: el historial de Git conserva lo que se borró del último *commit*, de modo que quitar el secreto del archivo no lo elimina.

## Ejemplo

```bash
# mal: el secreto queda en el historial del shell y en la lista de procesos
herramienta --token abc123
# mejor: leer de un almacén o de una variable de entorno inyectada y de vida corta
herramienta --token-desde-env APP_TOKEN
```

Una vez filtrado, el procedimiento de [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md) y [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md): revocar y rotar primero, evaluar la exposición después y recién entonces limpiar.

## Errores y confusiones comunes

- **Una clave aparece en el repositorio.** Causa: secreto copiado a un script; corrección: mover al almacén, rotar la clave y activar el análisis en cada confirmación ([SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md)).
- **Se borró del último *commit* y se da por resuelto.** Causa: se ignoraron copias e historial; corrección: revocar o rotar primero y evaluar exposición ([SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md)).
- **Secreto vivo tras borrarlo del archivo.** Causa: el historial lo conserva; corrección: rotarlo y buscar en el historial ([SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md)).

## Límites y cuándo no aplica

Un almacén de secretos reduce el riesgo, no lo elimina: quien tiene acceso al almacén es otro punto de confianza. Las credenciales de vida corta dependen de que la plataforma las soporte. Y un valor público (un identificador, una clave pública) no es un secreto: tratarlo como tal añade fricción sin protección.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capacidad](../c/capacidad.md), [Token](../t/token.md), [Valor](../v/valor.md), [Configuración efectiva](../c/configuracion-efectiva.md), [Esquema](../e/esquema.md), [Herencia](../h/herencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C007 — Variables de entorno, configuración y secretos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P18-C003 — Configuración, flags, archivos y precedencia](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P33-C005 — Redes, identidad y secretos en cloud](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md) — [Parte 33](../../../classes/part-33-cloud-plataforma-e-infraestructura/README.md), Cloud, plataforma e infraestructura.
- [SE-P38-C006 — Secretos, configuración y separación de ambientes](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (116 clases más lo mencionan; las que más):

[SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P21-C010](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c010-firma-sandbox-y-seguridad-del-cliente/README.md), [SE-P39-C010](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c010-riesgos-de-ci-y-dependencias-comprometidas/README.md), [SE-P23-C009](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md), [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P46-C010](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md), [SE-P17-C007](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c007-runbooks-playbooks-y-documentacion-operacional/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Secretos».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — gestión, rotación y auditoría de secretos; autoridad: proyecto OWASP.
- [CWE-214: Invocation of Process Using Visible Sensitive Information](https://cwe.mitre.org/data/definitions/214.html) — riesgo de secretos en argumentos; autoridad: MITRE.
- [Python: `subprocess`](https://docs.python.org/3/library/subprocess.html) — procesos hijo usados en la medición del secreto.
- [Meli et al., NDSS 2019](https://www.ndss-symposium.org/ndss-paper/how-bad-can-it-git-characterizing-secret-leakage-in-public-github-repositories/) — filtración de secretos en repositorios públicos; autoridad: Network and Distributed System Security Symposium.
- [NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — principios de confianza cero; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Seccionamiento](./seccionamiento.md) · [Secreto centinela →](./secreto-centinela.md)
