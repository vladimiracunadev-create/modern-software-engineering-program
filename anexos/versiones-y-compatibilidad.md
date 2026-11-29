# Anexo · Versiones, compatibilidad y ciclo de release

[← Licencias](licencias-de-software.md) · [↑ Anexos](README.md) · [Costo, planificación y precio →](costo-planificacion-y-precio.md)

> **Propósito.** Diseñar versiones como contratos verificables. Un número solo adquiere significado cuando define
> superficie pública, compatibilidad, artefacto inmutable, soporte, migración y evidencia de release.

## Capacidad que construye

Podrás elegir un esquema de versionado según el producto, clasificar un cambio desde el consumidor, publicar un
release reproducible, declarar una matriz de compatibilidad y operar deprecación y fin de vida. No asumirás que
`2.0.0` significa lo mismo en una biblioteca, una API, una base de datos, una app móvil y un servicio desplegado.

Resultados observables:

- definir el contrato público que gobierna el incremento;
- relacionar commit, tag, paquete, digest, esquema, protocolo, despliegue y documentación;
- probar compatibilidad hacia atrás, hacia delante y entre versiones coexistentes;
- documentar prerelease, soporte, deprecación, migración, rollback y EOL.

## Escenario conductor

Un equipo corrige un cálculo, añade un campo opcional a una respuesta JSON, cambia un valor por defecto, migra una
columna y actualiza una dependencia. Publica `1.4.1` porque “es un bugfix”. Un cliente antiguo falla: dependía del
valor anterior y su deserializador rechazaba campos desconocidos. El problema no es aritmético; el equipo nunca
definió su API pública ni ejecutó la matriz productor/consumidor.

## Mecanismo

### 1. Identidad, orden y compatibilidad son problemas distintos

Una versión puede identificar una revisión, ordenar releases o prometer compatibilidad. Un hash identifica contenido
con precisión pero no expresa intención; una fecha ordena releases pero no comunica ruptura; SemVer comunica impacto
sobre una API pública, pero no prueba que la promesa sea cierta. Tags mutables destruyen reproducibilidad: el release
debe apuntar a un artefacto inmutable y verificable por digest y procedencia.

![Capas de commit, tag, artefacto, protocolo, datos y despliegue que convergen en un manifiesto de release verificable](figures/anexo-versiones-capas.svg)

**Cómo leer la figura.** Sigue cada capa hasta el manifiesto. Dos instalaciones con el mismo nombre de versión pueden
diferir por configuración o digest; dos artefactos distintos no deben reclamar la misma identidad inmutable.

**Dónde deja de valer.** El mapa no prescribe que todas las capas compartan un número. Puede ser correcto versionar
API y esquema por separado, siempre que el manifiesto declare la relación.

### 2. SemVer exige una API pública

SemVer 2.0.0 define `MAJOR.MINOR.PATCH`: incompatible, funcionalidad compatible y corrección compatible. La versión
`1.0.0` declara la API pública; `0.y.z` permite desarrollo rápido y no ofrece la misma garantía. Los identificadores
de prerelease tienen menor precedencia que la versión normal; los metadatos `+build` no cambian precedencia. Nada de
esto determina por sí solo si un cambio rompe: lo hace el contrato observable.

Ese contrato incluye más que firmas. Puede abarcar códigos de error, formatos, orden cuando está prometido, límites,
valores por defecto, efectos, rendimiento acordado, esquema de eventos y comportamiento de CLI. “Interno” significa
no observable ni dependido, no simplemente `private` en el lenguaje.

![Árbol SemVer que lleva a major, minor, patch o cambio interno según el impacto observable sobre consumidores](figures/anexo-versiones-semver.svg)

**Cómo leer la figura.** Comienza por el contrato, no por el tamaño del diff. Una línea que cambia un valor por defecto
puede ser MAJOR; una refactorización grande sin cambio observable puede no requerir un nuevo contrato.

**Dónde deja de valer.** Ecosistemas como Python/PEP 440 y Go añaden reglas propias de sintaxis, resolución y rutas.
SemVer tampoco cubre por sí solo política de soporte, despliegue ni migración de datos.

### 3. Otros esquemas y cuándo usarlos

| Esquema | Sirve para | Riesgo que debe controlarse |
| --- | --- | --- |
| SemVer | bibliotecas y APIs con contrato definible | prometer compatibilidad sin contract tests; abusar de `0.x` |
| CalVer (`YYYY.MM`, `YY.MINOR`) | productos con cadencia temporal y ventanas de soporte | confundir fecha con compatibilidad; zona horaria y orden |
| secuencial/build number | apps y artefactos de CI | carece de significado para consumidores si no se acompaña de notas |
| hash/digest | identidad inmutable y supply chain | no es legible ni orden semántico; debe vincularse al release |
| versión de protocolo/esquema | negociación entre componentes y datos | acoplarla ciegamente a la versión del producto |

PEP 440 define versiones y especificadores para distribución Python; no es idéntico a SemVer. Go usa versiones
semánticas y, desde `v2`, incorpora la major en la ruta del módulo para que versiones incompatibles tengan identidades
distintas. npm recomienda SemVer, pero rangos como caret y tilde expresan conjuntos que el resolvedor concretará; el
lockfile registra la resolución efectiva. Nunca copies una regla de rango entre ecosistemas sin verificar su semántica.

### 4. Compatibilidad es direccional

Backward data compatibility pregunta si un lector nuevo entiende datos antiguos; forward, si un lector antiguo tolera
datos nuevos. En API hay que probar cliente antiguo/servidor nuevo y cliente nuevo/servidor antiguo. En despliegue
rolling coexisten versiones; en eventos, productores y consumidores avanzan a distinta velocidad. “Funciona con N-1”
debe nombrar componente, dirección, operación y duración.

![Cuatro recorridos direccionales entre lectores, datos, clientes y servidores que requieren pruebas diferentes](figures/anexo-versiones-compatibilidad.svg)

**Cómo leer la figura.** Cada flecha es un contrato distinto. La matriz de soporte se forma con combinaciones
ejecutadas, no con una celda genérica “compatible”. Los fixtures antiguos deben conservarse como evidencia.

**Dónde deja de valer.** Una prueba feliz no cubre semántica, rendimiento ni autorización. La compatibilidad puede
fallar solo con un campo desconocido, un enum nuevo, un timezone o una secuencia de despliegue.

Patrones útiles: cambios aditivos; tolerar campos desconocidos; no reutilizar significados; expand/migrate/contract
para datos; negociación explícita de protocolo; feature detection antes que sniffing; consumer-driven contract tests
cuando representan consumidores reales; y adaptadores con fecha de retiro.

### 5. Release, despliegue y exposición no son sinónimos

Release hace disponible una capacidad o artefacto; deployment lo instala; exposición la habilita a usuarios. Separar
los tres permite canary, rollback y flags, pero una bandera permanente crea múltiples versiones lógicas difíciles de
probar. Una reversión de binario no basta si la migración de datos fue destructiva.

![Línea de vida desde desarrollo y prerelease hasta disponibilidad general, mantenimiento, deprecación y fin de vida](figures/anexo-versiones-ciclo.svg)

**Cómo leer la figura.** La versión general no termina el trabajo: empieza la ventana de mantenimiento. La flecha de
rollback exige que datos y protocolos sigan siendo comprensibles por la versión anterior.

**Dónde deja de valer.** Algunas plataformas actualizan de forma continua o no permiten downgrade. En esos casos se
necesita roll-forward y compatibilidad operacional, no una flecha de retorno ficticia.

### 6. Política de soporte y deprecación

La política declara versiones soportadas, fecha de inicio y fin, severidades que reciben backport, canales, frecuencia,
version skew y proceso de excepción. Kubernetes, por ejemplo, publica reglas distintas para `kube-apiserver`, `kubelet`
y `kubectl`; “tres minor” no es una regla transferible a cualquier sistema.

Deprecar significa avisar, ofrecer sustituto, instrumentar uso, dar ventana razonable y retirar con criterio. Un
changelog narra cambios; una migration guide explica acciones; ambos deben vincularse a artefactos y contratos. Una
vulnerabilidad puede exigir retirar una versión antes de lo previsto: la política debe incluir emergencia.

## Práctica guiada

1. Define en `PUBLIC-CONTRACT.md` qué es observable: API, CLI, datos, eventos, configuración y SLO contractual.
2. Toma cinco cambios reales. Para cada uno registra consumidor afectado, compatibilidad, incremento propuesto,
   migración, rollback y prueba que podría refutar la clasificación.
3. Crea `release-manifest.json` con versión, commit, digest, SBOM, versión de esquema/protocolo, configuración mínima,
   fecha, canal y firma/procedencia. Verifica que reconstruir produce el digest esperado o declara la diferencia.
4. Ejecuta una matriz con al menos cliente N-1/N y servidor N-1/N; añade un fixture de datos antiguo y otro con campos
   nuevos. Conserva resultados y entorno.
5. Redacta una política de deprecación: aviso, métrica de uso, migración, soporte, fecha EOL y excepción.

Criterio de éxito: una persona que solo recibe el manifiesto, la política y los fixtures puede saber qué se publicó,
qué combinaciones se probaron y cómo volver o avanzar. Limpieza: revoca credenciales y elimina artefactos de prueba,
pero conserva hashes y resultados no sensibles.

## Ejercicios graduados

1. **Básico.** Ordena `1.2.3-alpha.2`, `1.2.3-alpha.10`, `1.2.3`, `1.2.3+build.7` según SemVer y explica por qué
   metadata no crea una versión de mayor precedencia.
2. **Intermedio.** Clasifica: campo opcional, enum nuevo, error más específico, cambio de default y mejora de latencia.
   Construye un contraejemplo para cada decisión.
3. **Avanzado.** Diseña una migración expand/contract con dos versiones coexistentes, doble lectura temporal,
   observabilidad, criterio de corte y recuperación ante despliegue parcial.

## Errores frecuentes

- **Síntoma:** todo bugfix es PATCH. **Causa:** clasificar intención, no efecto. **Solución:** prueba con consumidor.
- **Síntoma:** tag rehecho. **Causa:** tratar la versión como etiqueta mutable. **Solución:** nuevo release y digest.
- **Síntoma:** rollback falla tras migración. **Causa:** versionar binario sin datos. **Solución:** compatibilidad expand/contract.
- **Síntoma:** changelog enorme e inútil. **Causa:** listar commits. **Solución:** impacto, migración, seguridad y deprecación.
- **Síntoma:** `^1.2.3` se interpreta igual en todo gestor. **Causa:** extrapolar reglas. **Solución:** documentación oficial y lockfile.

## Criterio de aceptación

La política es aceptable cuando define contrato público, esquema y precedencia; cada release vincula contenido
inmutable; los incrementos se justifican desde consumidores; la matriz especifica combinaciones probadas; datos y
protocolos permiten rollout/rollback declarado; y deprecación tiene telemetría, alternativa y EOL.

## Fuentes verificadas

Verificadas el **2026-11-29**.

- [Semantic Versioning 2.0.0](https://semver.org/) — sintaxis, precedencia y significado de major/minor/patch.
- [Python Packaging: Version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) — especificación basada en PEP 440.
- [Go Modules Reference](https://go.dev/ref/mod#versions) — versiones canónicas, pseudoversiones y sufijos major.
- [Go module version numbering](https://go.dev/doc/modules/version-numbers) — estabilidad y compatibilidad comunicadas por la versión.
- [npm: About semantic versioning](https://docs.npmjs.com/about-semantic-versioning/) — uso de SemVer en paquetes npm.
- [Kubernetes Version Skew Policy](https://kubernetes.io/releases/version-skew-policy/) — ejemplo de matriz por componente.
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — semántica y versionado de protocolo HTTP.
- [RFC 9457, Problem Details](https://www.rfc-editor.org/rfc/rfc9457) — formato extensible de errores HTTP.
- [OCI Image Specification](https://github.com/opencontainers/image-spec/blob/main/descriptor.md) — descriptores y digest de contenido.
- [SLSA Provenance](https://slsa.dev/spec/v1.2/provenance) — relación verificable entre artefacto y proceso de build.
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) — estructura de changelog orientada a personas.

## Límites

SemVer no garantiza compatibilidad, seguridad ni calidad; CalVer no garantiza soporte; un digest no explica intención.
La política debe adaptarse a canales de distribución, ecosistema, regulación y capacidad operativa. Las fuentes se
actualizan: antes de copiar ventanas o reglas, comprueba la versión vigente. Este anexo no fija una única estrategia;
exige que la elegida tenga contrato, pruebas, migración y evidencia.

[← Licencias](licencias-de-software.md) · [↑ Anexos](README.md) · [Costo, planificación y precio →](costo-planificacion-y-precio.md)
