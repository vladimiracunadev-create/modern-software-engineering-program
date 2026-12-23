# Servidor MCP

[↑ Glosario](../../README.md) · [← Servidor de autorización](./servidor-de-autorizacion.md) · [Sesgo de automatización →](./sesgo-de-automatizacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md)

## Definición

Programa que expone herramientas, recursos o plantillas de petición a un agente mediante el protocolo.

Definición de trabajo de [SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P49-C007 — Interoperabilidad entre agentes: MCP y A2A](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c007-interoperabilidad-entre-agentes-mcp-y-a2a/README.md): Proceso que expone herramientas, recursos o prompts a un cliente.

## Por qué importa

La clase donde se define, [SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md), existe con este propósito: la clase existe para que dejes de tratar a un servidor de herramientas como una extensión inofensiva del agente.

## Cómo funciona

[SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para el servicio *Avisos*. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md):

Escenario hipotético, construido para la clase y sin datos reales. El equipo de *Avisos* revisa sus tres servidores. Clasifica las piezas: de las doce herramientas, cinco tienen efecto fuera del sistema (enviar, borrar, escribir) y quedan bajo aprobación humana; los recursos del calendario se incorporan solo por selección explícita; las plantillas del servidor propio se publican con una revisión de contenido.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md)) son:

- **Se ejecuta una herramienta no autorizada** — causa: cabecera y cuerpo no coinciden y nadie lo comprueba. Corrección: verificar la coherencia en el servidor y rechazar.
- **El agente actúa según instrucciones de una descripción** — causa: se trata el texto del servidor como de confianza. Corrección: huellas, revisión de cambios y aislamiento.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md)) son: Las definiciones son operativas para el servicio *Avisos*. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos en Windows y Ubuntu (WSL2) con resultados idénticos: la validación de mensajes y las huellas son código real sobre datos sintéticos y la caché es una simulación en tiempo virtual con semilla fija.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Plantilla de petición](../p/plantilla-de-peticion.md), [Agente](../a/agente.md), [Herramientas](../h/herramientas.md), [Proceso](../p/proceso.md), [A2A](../a/a2a.md), [Error de herramienta](../e/error-de-herramienta.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P47-C007 — MCP, recursos, prompts, tools y confianza](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.
- [SE-P49-C007 — Interoperabilidad entre agentes: MCP y A2A](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c007-interoperabilidad-entre-agentes-mcp-y-a2a/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Anuncio de la especificación MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — núcleo sin estado, cabeceras de enrutamiento, rondas múltiples, caché de listados, refuerzo de la autorización y obsolescencias; autoridad: mantenedores de MCP.
- [Especificación MCP: buenas prácticas de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) — delegado confundido, paso de tokens, minimización de alcances, SSRF y servidores locales; autoridad: mantenedores de MCP.
- [JSON-RPC 2.0](https://www.jsonrpc.org/specification) — forma de las peticiones; autoridad: especificación del grupo JSON-RPC.

---

[↑ Glosario](../../README.md) · [← Servidor de autorización](./servidor-de-autorizacion.md) · [Sesgo de automatización →](./sesgo-de-automatizacion.md)
