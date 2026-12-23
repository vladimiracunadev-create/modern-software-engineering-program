# Revisión del orden de bloques

Generado por `scripts/audit_block_order.py`. **Orden aprobado** (2026-12-23); aún no está aplicado en la navegación, que sigue el número de bloque hasta la fase 6.

- Dependencias declaradas entre bloques distintos: 304 en 136 pares.
- Dependencias hacia un bloque posterior con el orden actual: **68**; con el orden aprobado: **5**.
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

## Orden de presentación aprobado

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
| 32 | **26 · Patrones de diseño, empresariales y de resiliencia** | E | 27 |
| 33 | 36 · Calidad, rendimiento y resiliencia | F | 37 |
| 34 | **28 · Estilos arquitectónicos** | E | 29 |
| 35 | 38 · Seguridad, privacidad y cumplimiento | F | 39 |
| 36 | 39 · Build, release y cadena de suministro | F | 40 |
| 37 | **23 · Runtimes y plataformas modernas** | D | 24 |
| 38 | 40 · CI/CD, IaC y platform engineering | F | 41 |
| 39 | 41 · Observabilidad, SRE e incidentes | G | 42 |
| 40 | **37 · Sistemas críticos, tiempo real y normas de seguridad** | F | 38 |
| 41 | **34 · SaaS y plataformas de producto** | E | 35 |
| 42 | **30 · Ingeniería de datos y plataformas de datos** | E | 31 |
| 43 | 42 · Ingeniería del caos | G | 43 |
| 44 | 43 · Mantenimiento y modernización legacy | G | 44 |
| 45 | 44 · Gestión, liderazgo y práctica profesional | G | 45 |
| 46 | 46 · Desarrollo de software asistido por IA | H | 47 |
| 47 | 47 · SPEC, agentes y ciclo de vida agentic | H | 48 |
| 48 | **45 · Metodologías de desarrollo: de TDD a ODD** | H | 46 |
| 49 | 48 · Harness y agentic engineering | H | 49 |
| 50 | 49 · Patrones agénticos y sistemas con LLM | H | 50 |
| 51 | 50 · Machine learning en producción y MLOps | H | 51 |
| 52 | 51 · Arquitectura empresarial y de soluciones | E | 52 |

## Dependencias que persisten con el orden aprobado

- Bloque 26 cita al bloque 36 (1 vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita.
- Bloque 26 cita al bloque 41 (1 vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita.
- Bloque 26 cita al bloque 43 (1 vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita.
- Bloque 26 cita al bloque 45 (1 vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita.
- Bloque 28 cita al bloque 45 (1 vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita.

## Etapas

La etapa de cada bloque no cambia. Un bloque movido se presenta en otro punto del recorrido pero sigue listado en su etapa (por ejemplo Runtimes sigue en la etapa D y se lee tras la cadena de suministro). Las páginas de etapa listan sus bloques; el «siguiente bloque» sigue el orden de presentación.

## Límites

- Solo cuenta lo que las clases declaran en «Prerrequisitos» y «Antes de empezar»; una dependencia implícita no entra.
- Minimiza dependencias por búsqueda local, no por criterio pedagógico: un orden con menos violaciones puede ser peor para quien aprende (carga, motivación, etapa).
- Ningún cambio se aplica sin una decisión explícita y sin trazabilidad en el mapa de migración.
