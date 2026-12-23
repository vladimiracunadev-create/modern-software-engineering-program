# Aserción

[↑ Glosario](../../README.md) · [← AS-IS](./as-is.md) · [Aserción semántica →](./asercion-semantica.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md)

## Definición

Una **aserción** es la comprobación en ejecución de un supuesto del programa ([SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md)): una condición que el código declara cierta en un punto y que se verifica al llegar a él.

## Por qué importa

Convierte un supuesto silencioso en un fallo inmediato y localizado. En sistemas críticos, [SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md) recoge las reglas de Holzmann, diez reglas que caben en una página, escritas para que una herramienta las compruebe; una de ellas pide un mínimo de aserciones por función.

## Cómo funciona

La aserción documenta una precondición, una postcondición o un invariante y falla de forma ruidosa cuando se viola, en lugar de dejar que el dato corrupto se propague. Funciona junto con otras reglas del estándar: flujo de control simple (sin saltos arbitrarios ni recursión), bucles con una cota fija comprobable, funciones que caben en una página y comprobación del valor de retorno de lo que puede fallar. La causa de su utilidad es que acorta la distancia entre el defecto y su síntoma.

## Ejemplo

```python
def promedio(notas):
    assert len(notas) > 0, "promedio requiere al menos una nota"
    resultado = sum(notas) / len(notas)
    assert 0 <= resultado <= 7
    return resultado
```

## Errores y confusiones comunes

Usar aserciones para validar entradas externas (esas se validan con errores normales: las aserciones pueden desactivarse); poner efectos secundarios dentro de la condición.

## Límites y cuándo no aplica

[SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md) aclara que las ideas (cotas, comprobación de retornos, aserciones, sin excepciones vacías) se trasladan a otros lenguajes, mientras que las reglas de C sobre punteros o preprocesador no. En Python, ejecutar con optimización elimina las sentencias `assert`, así que no deben ser la única defensa.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P36-C002](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md), [SE-P37-C001](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md), [SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Proveedor de identidad](../p/proveedor-de-identidad.md), [Autenticación](./autenticacion.md), [Condición](../c/condicion.md), [Documento](../d/documento.md), [Audiencia](./audiencia.md), [Confusión de algoritmo](../c/confusion-de-algoritmo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P37-C008 — Codificación segura: MISRA y CERT](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md) — [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md), Sistemas críticos, tiempo real y normas de seguridad.
- [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (32 clases más lo mencionan; las que más):

[SE-P35-C011](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md), [SE-P35-C004](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md), [SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md), [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P47-C001](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c001-de-la-intencion-a-la-especificacion-durable/README.md), [SE-P48-C007](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md), [SE-P04-C004](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md), [SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

**Aparece en los casos de estudio:** [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OASIS: Assertions and Protocols for SAML V2.0 (Core)](https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf) — aserción, condiciones, destinatario e `InResponseTo`; autoridad: OASIS.
- [OASIS: Security and Privacy Considerations for SAML V2.0](https://docs.oasis-open.org/security/saml/v2.0/saml-sec-consider-2.0-os.pdf) — reproducción de mensajes y comprobación de destinatario y audiencia; autoridad: OASIS.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — ID token, reclamaciones y validación por el cliente; autoridad: OpenID Foundation.
- [RFC 8725: JSON Web Token Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725) — algoritmos permitidos, `none` y validación de emisor y audiencia; autoridad: IETF.
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700) — comparación exacta de `redirect_uri`, PKCE y códigos de un solo uso; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← AS-IS](./as-is.md) · [Aserción semántica →](./asercion-semantica.md)
