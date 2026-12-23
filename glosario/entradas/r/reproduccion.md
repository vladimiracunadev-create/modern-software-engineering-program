# Reproducción

[↑ Glosario](../../README.md) · [← Representación](./representacion.md) · [Reproducción determinista →](./reproduccion-determinista.md)

> **Tipo:** práctica o técnica · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

**Reproducción** es una palabra con dos familias de sentidos que no deben mezclarse:

- **Volver a producir un resultado o un síntoma** ([SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md), [SE-P04-C010](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md), [SE-P01-C011](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md), [SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md)): que otra persona, con el mismo código y los mismos datos, obtenga un resultado equivalente dentro de una tolerancia declarada ([SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md)); o el procedimiento que vuelve a mostrar el comportamiento bajo condiciones declaradas ([SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P04-C010](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md)).
- **Ataque de reproducción** (*replay*, [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md)): el reenvío de un mensaje legítimo capturado para que el receptor lo acepte de nuevo.

## Por qué importa

En el primer sentido, sin reproducción no hay diagnóstico ni ciencia: un fallo que no se puede provocar no se puede arreglar con confianza ni comprobar. En el segundo, un mensaje válido y firmado sigue siendo válido cuando lo reenvía un atacante, así que la firma no basta.

## Cómo funciona

**Reproducir un resultado o un fallo:** se declaran las condiciones (versiones, entrada fija, estado inicial), un comando documentado y una verificación de invariantes antes de comparar ([SE-P01-C011](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md)). [SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md) distingue promesas hermanas: la **repetición** falla por estado oculto (una variable de entorno, un archivo sin versionar), la **reproducción** por diferencias numéricas o de dependencias y la **replicación** porque el efecto no existía o dependía de la muestra.

**Ataque de reproducción** ([SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md)): dos mecanismos lo evitan. Una **ventana de tiempo** acepta mensajes con marca reciente: exige relojes razonablemente sincronizados y deja una ventana en que la reproducción es posible. Un **contador monótono** exige que cada mensaje tenga un número mayor que el anterior: no depende del reloj, pero necesita memoria persistente; si el contador se reinicia con el dispositivo, un mensaje capturado vuelve a ser válido. La elección se documenta con el desfase que tolera y la memoria que exige.

## Ejemplo

```python
def aceptar(msg, ultimo_contador):
    return msg.contador > ultimo_contador and verifica_firma(msg)   # reenviar el mismo mensaje falla
```

En el modelo de [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md), un contador que se reinicia sin memoria persistente acepta una reproducción en el 50,8 % de los casos.

## Errores y confusiones comunes

- **Un mensaje capturado se acepta días después.** Causa: sin anti-reproducción o contador reiniciado; corrección: contador persistente y ventana acotada ([SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md)).
- **Confundir repetición, reproducción y replicación** ([SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md)).
- **«Se reproduce en mi máquina» sin condiciones declaradas.** No es una reproducción verificable.

## Límites y cuándo no aplica

Las cifras de [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md) son de un modelo con parámetros del autor. Una reproducción exacta puede ser imposible en sistemas no deterministas; entonces se declara la tolerancia. Y la ventana de tiempo requiere relojes sincronizados: con relojes desviados, rechaza mensajes legítimos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md), [SE-P01-C010](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Aserción](../a/asercion.md), [Condición](../c/condicion.md), [Método](../m/metodo.md), [Receptor](./receptor.md), [Cambio mínimo](../c/cambio-minimo.md), [Estado inicial](../e/estado-inicial.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C011 — Taller: observar un programa desde el código hasta la máquina](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P02-C011 — Taller: preparar y reparar un entorno reproducible](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P04-C010 — Resolución sistemática y registro de hipótesis](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P22-C008 — Identidad de dispositivo y gestión de claves](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P24-C001 — Software científico y reproducibilidad](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md) — [Parte 24](../../../classes/part-24-software-especializado-y-dominios/README.md), Software especializado y dominios.
- [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (63 clases más lo mencionan; las que más):

[SE-P47-C004](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md), [SE-P08-C011](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c011-taller-diagnosticar-un-fallo-desconocido/README.md), [SE-P08-C009](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c009-reproduccion-de-errores-y-reduccion-de-casos/README.md), [SE-P08-C008](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c008-dev-containers-y-entornos-desechables/README.md), [SE-P08-C010](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c010-ergonomia-accesibilidad-y-productividad-del-entorno/README.md), [SE-P01-C012](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c012-proyecto-informe-reproducible-de-comportamiento-y-recursos/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), [SE-P06-C008](../../../classes/part-06-paradigmas-de-programacion/se-p06-c008-programacion-reactiva-y-flujos/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Uber](../../../casos/exito/uber.md), [Spotify](../../../casos/exito/spotify.md), [Therac-25](../../../casos/fallo/therac-25.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «replay».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OASIS: Security and Privacy Considerations for SAML V2.0](https://docs.oasis-open.org/security/saml/v2.0/saml-sec-consider-2.0-os.pdf) — reproducción de mensajes y comprobación de destinatario y audiencia; autoridad: OASIS.
- [Krawczyk, Bellare y Canetti, RFC 2104: HMAC](https://www.rfc-editor.org/rfc/rfc2104) — autenticación de mensajes con hash y clave; autoridad: IETF.
- [Krawczyk y Eronen, RFC 5869: HKDF](https://www.rfc-editor.org/rfc/rfc5869) — derivación de claves; autoridad: IETF.
- [NIST SP 800-57 Parte 1 rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) — gestión de claves; autoridad: NIST.
- [Heninger et al., «Mining your Ps and Qs» (USENIX Security, 2012)](https://www.usenix.org/conference/usenixsecurity12/technical-sessions/presentation/heninger) — claves débiles por entropía insuficiente; autoridad: USENIX Security.

---

[↑ Glosario](../../README.md) · [← Representación](./representacion.md) · [Reproducción determinista →](./reproduccion-determinista.md)
