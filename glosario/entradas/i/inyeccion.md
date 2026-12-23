# Inyección

[↑ Glosario](../../README.md) · [← Invitado](./invitado.md) · [Inyección de comandos →](./inyeccion-de-comandos.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

La **inyección** es una vulnerabilidad en la que datos controlados por quien ataca se interpretan como instrucciones por un intérprete que los recibe junto con ellas ([SE-P38-C004](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md)). Los ejemplos clásicos son SQL, órdenes del sistema y plantillas.

## Por qué importa

Es una de las clases de vulnerabilidad más repetidas y su causa es de diseño, no de descuido: mezclar datos e instrucciones en el mismo canal. La defensa efectiva no depende de recordar escapar cada caso.

## Cómo funciona

Si una consulta se construye concatenando texto del usuario, el intérprete no sabe dónde terminan las instrucciones del programador y dónde empiezan los datos. La carga `' OR 1=1 --` cierra el literal y añade lógica propia. La defensa correcta **separa los canales**: parámetros enlazados, de modo que el valor viaja aparte y nunca se interpreta como sintaxis. Una lista blanca se reserva para identificadores (nombres de columnas) que no pueden parametrizarse.

## Ejemplo

```python
# vulnerable
cur.execute("SELECT * FROM notas WHERE id = " + entrada)
# seguro
cur.execute("SELECT * FROM notas WHERE id = ?", (entrada,))
```

## Errores y confusiones comunes

- **Se escapan comillas y una consulta numérica sigue vulnerable.** La defensa de literal no sirve para un número; usar parámetros enlazados para todos los valores ([SE-P38-C004](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md)).
- **Una lista de palabras no detiene `' OR 1=1 --`.** La carga no contiene ninguna palabra de la lista; separar canales.

## Límites y cuándo no aplica

Los parámetros enlazados protegen los *valores*, no los identificadores ni las estructuras de la consulta. El mismo principio se extiende a otros intérpretes (órdenes, plantillas, instrucciones a modelos), donde separar datos de instrucciones es más difícil.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Instrucción](./instruccion.md), [Vulnerabilidad](../v/vulnerabilidad.md), [Alcanzabilidad](../a/alcanzabilidad.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [Asignación masiva](../a/asignacion-masiva.md), [Canonicalización](../c/canonicalizacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C004 — Validación, codificación y clases de inyección](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (63 clases más lo mencionan; las que más):

[SE-P47-C010](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c010-seguridad-agentic-prompt-injection-y-auditoria/README.md), [SE-P40-C011](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c011-taller-endurecer-un-pipeline-vulnerable/README.md), [SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-taller-reparar-una-api-insegura-e-inconsistente/README.md), [SE-P37-C003](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c003-automocion-iso-26262-y-niveles-asil/README.md), [SE-P18-C011](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c011-taller-endurecer-una-automatizacion-fragil/README.md), [SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-proyecto-servicio-contractual-operable/README.md), [SE-P22-C011](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c011-taller-modelar-fallos-fisicos-y-digitales/README.md), [SE-P17-C010](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c010-documentacion-para-humanos-maquinas-y-llm/README.md).

**Aparece en los casos de estudio:** [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «A03».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html) — inyección SQL; autoridad: MITRE.
- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Invitado](./invitado.md) · [Inyección de comandos →](./inyeccion-de-comandos.md)
