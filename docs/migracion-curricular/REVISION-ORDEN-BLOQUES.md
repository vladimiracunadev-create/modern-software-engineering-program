# Revisión del orden de bloques

Generado por `scripts/audit_block_order.py`. **Propuesta pendiente de aprobación**; no se aplica ningún cambio.

- Dependencias declaradas entre bloques distintos: 304 en 136 pares.
- Dependencias hacia un bloque posterior con el orden actual: **68**; con el orden propuesto: **2**.
- Adelantos revisados y descartados (4): SE-012 («la Parte 01 podrá aportar…»: anuncia lo que sigue, no lo exige); SE-024 («se convertirá en insumo de la Parte 02»: anuncia lo que sigue, no lo exige); SE-416 («se desarrolla en SE-417»: adelanto dentro del mismo bloque); SE-505 («SE-507 los somete a fallas»: adelanto dentro del mismo bloque).

## Bloques con dependencias hacia bloques posteriores (orden actual)

| Bloque | Etapa | Depende de (bloque: n.º de citas) |
|---|---|---|
| 23 · Runtimes y plataformas modernas | D | 33: 4, 36: 4, 38: 9, 39: 5 |
| 26 · Patrones de diseño, empresariales y de resiliencia | E | 29: 1, 31: 1, 32: 2, 35: 3, 36: 1, 41: 1, 43: 1, 45: 1 |
| 28 · Estilos arquitectónicos | E | 35: 1, 36: 6, 45: 1 |
| 30 · Ingeniería de datos y plataformas de datos | E | 31: 5, 36: 2, 38: 2, 41: 4 |
| 34 · SaaS y plataformas de producto | E | 35: 1, 36: 1, 38: 1, 39: 1, 40: 1, 41: 4 |
| 37 · Sistemas críticos, tiempo real y normas de seguridad | F | 41: 1 |
| 45 · Metodologías de desarrollo: de TDD a ODD | H | 46: 1, 47: 3 |

## Orden de presentación propuesto

Cada bloque conserva su identidad (UID, ruta y contenido); solo cambia el lugar en que se presenta.

En negrita, los bloques que cambian de lugar; el resto conserva su orden relativo.

| Posición | Bloque | Etapa | Antes |
|---:|---|---|---:|
| 1 | 00 · Ingeniería de software como profesión | A | 1 |
| 2 | 01 · Computadores y representación de información | A | 2 |
| 3 | 02 · Sistemas operativos, terminal y automatización base | A | 3 |
| 4 | 03 · Redes, Internet y protocolos | A | 4 |
| 5 | 04 · Pensamiento computacional y resolución de problemas | A | 5 |
| 6 | 05 · Fundamentos de programación | B | 6 |
| 7 | 06 · Paradigmas de programación | B | 7 |
| 8 | 07 · Estructuras de datos y algoritmos | B | 8 |
| 9 | 08 · Entornos, herramientas y depuración | B | 9 |
| 10 | 09 · Bibliotecas, paquetes, SDK y automatización | B | 10 |
| 11 | 10 · Descubrimiento y estrategia de producto | C | 11 |
| 12 | 11 · Economía, métricas y decisiones de producto | C | 12 |
| 13 | 12 · Ingeniería de requisitos | C | 13 |
| 14 | 13 · Especificaciones, contratos y modelos | C | 14 |
| 15 | 14 · Experiencia, accesibilidad e internacionalización | C | 15 |
| 16 | 15 · Procesos, planificación y estimación | C | 16 |
| 17 | 16 · Git, colaboración y código abierto | C | 17 |
| 18 | 17 · Documentación y conocimiento técnico | C | 18 |
| 19 | 18 · CLI, TUI, servicios y automatización | D | 19 |
| 20 | 19 · Web, frontend y aplicaciones progresivas | D | 20 |
| 21 | 20 · Backend, APIs y procesamiento asíncrono | D | 21 |
| 22 | 21 · Software móvil, escritorio y multiplataforma | D | 22 |
| 23 | 22 · Embedded, IoT y tiempo real | D | 23 |
| 24 | 24 · Software especializado y dominios | D | 25 |
| 25 | 25 · Diseño, patrones y refactorización | E | 26 |
| 26 | 27 · Arquitectura de software y dominio | E | 28 |
| 27 | 29 · Datos, persistencia y recuperación | E | 30 |
| 28 | 31 · Integración, eventos y mensajería | E | 32 |
| 29 | 32 · Concurrencia y sistemas distribuidos | E | 33 |
| 30 | 33 · Cloud, plataforma e infraestructura | E | 34 |
| 31 | 35 · Estrategia y técnicas de prueba | F | 36 |
| 32 | 36 · Calidad, rendimiento y resiliencia | F | 37 |
| 33 | 38 · Seguridad, privacidad y cumplimiento | F | 39 |
| 34 | 39 · Build, release y cadena de suministro | F | 40 |
| 35 | **23 · Runtimes y plataformas modernas** | D | 24 |
| 36 | 40 · CI/CD, IaC y platform engineering | F | 41 |
| 37 | 41 · Observabilidad, SRE e incidentes | G | 42 |
| 38 | **37 · Sistemas críticos, tiempo real y normas de seguridad** | F | 38 |
| 39 | **30 · Ingeniería de datos y plataformas de datos** | E | 31 |
| 40 | 42 · Ingeniería del caos | G | 43 |
| 41 | 43 · Mantenimiento y modernización legacy | G | 44 |
| 42 | 44 · Gestión, liderazgo y práctica profesional | G | 45 |
| 43 | **26 · Patrones de diseño, empresariales y de resiliencia** | E | 27 |
| 44 | **28 · Estilos arquitectónicos** | E | 29 |
| 45 | **34 · SaaS y plataformas de producto** | E | 35 |
| 46 | 46 · Desarrollo de software asistido por IA | H | 47 |
| 47 | 47 · SPEC, agentes y ciclo de vida agentic | H | 48 |
| 48 | **45 · Metodologías de desarrollo: de TDD a ODD** | H | 46 |
| 49 | 48 · Harness y agentic engineering | H | 49 |
| 50 | 49 · Patrones agénticos y sistemas con LLM | H | 50 |
| 51 | 50 · Machine learning en producción y MLOps | H | 51 |
| 52 | 51 · Arquitectura empresarial y de soluciones | E | 52 |

## Dependencias que persisten con el orden propuesto

- Bloque 26 cita al bloque 45 (1 vez/veces): requiere decidir si la clase pasa a prerrequisito externo o se mueve.
- Bloque 28 cita al bloque 45 (1 vez/veces): requiere decidir si la clase pasa a prerrequisito externo o se mueve.

## Alternativas

1. **Reordenar bloques** (esta propuesta): las dependencias quedan hacia atrás. Mueve bloques entre etapas (p. ej. Runtimes, de la etapa D, pasaría tras la seguridad de la etapa F), así que exige reasignar la etapa de esos bloques.
2. **Conservar el orden y declarar prerrequisitos externos**: cada clase afectada dice que depende de un bloque posterior y lo marca como lectura previa. No mueve nada, pero el estudiante lineal se topa con la dependencia.
3. **Mixta**: reordenar solo los bloques con más dependencias y resolver el resto con prerrequisitos externos.

## Límites

- Solo cuenta lo que las clases declaran en «Prerrequisitos» y «Antes de empezar»; una dependencia implícita no entra.
- Minimiza dependencias por búsqueda local, no por criterio pedagógico: un orden con menos violaciones puede ser peor para quien aprende (carga, motivación, etapa).
- Ningún cambio se aplica sin una decisión explícita y sin trazabilidad en el mapa de migración.
