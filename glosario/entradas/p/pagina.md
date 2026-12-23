# Página

[↑ Glosario](../../README.md) · [← Page fault](./page-fault.md) · [Página accionable →](./pagina-accionable.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Unidad de tamaño fijo (aquí 4 096 bytes) que el almacén lee y escribe de una vez.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P41-C006 — Alertas accionables y fatiga](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md): Alerta que interrumpe de inmediato a una persona porque exige acción ahora.
- En [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md): Aviso que exige que una persona atienda de inmediato.
- En [SE-P01-C006 — Memoria, cachés, almacenamiento y jerarquías](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md): Unidad de mapeo de memoria virtual.

## Por qué importa

En [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), el tema «B-tree y B+tree» importa porque una búsqueda cuesta tantas páginas como niveles; una inserción reescribe una página entera.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Un B-tree guarda las claves ordenadas en nodos del tamaño de una página de disco. Un nodo interno contiene separadores y punteros a hijos; una hoja contiene los registros (en la variante B+tree que implementa la clase, las hojas se enlazan entre sí). Buscar una clave es bajar de la raíz a una hoja eligiendo en cada nodo el hijo cuyo rango la contiene, así que cuesta tantas páginas como niveles tiene el árbol. La altura crece con el logaritmo del número de claves en base el número de hijos: con 4 096 bytes por página y claves y punteros de 16 bytes caben 256 hijos por nodo interno y 40 registros de 100 bytes por hoja.

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

La plataforma guarda sus entregas en un almacén de páginas con índice y su registro de eventos de auditoría (alta de entregas, cambios de nota) en un archivo de solo adiciones. Para las entregas elige un B-tree porque lee por clave y por rango más de lo que escribe; para auditoría, que escribe sin parar y se lee rara vez, un registro que solo añade. La sincronización se decide por tarea: la nota de un estudiante se confirma tras sincronizar, y el contador de visitas del panel puede perder los últimos segundos y se sincroniza cada 100 eventos. La decisión queda escrita con la pérdida máxima aceptada, no con un adjetivo.

## Ejemplo

Ejemplo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sección «Ejemplo profesional»):

La plataforma guarda sus entregas en un almacén de páginas con índice y su registro de eventos de auditoría (alta de entregas, cambios de nota) en un archivo de solo adiciones. Para las entregas elige un B-tree porque lee por clave y por rango más de lo que escribe; para auditoría, que escribe sin parar y se lee rara vez, un registro que solo añade. La sincronización se decide por tarea: la nota de un estudiante se confirma tras sincronizar, y el contador de visitas del panel puede perder los últimos segundos y se sincroniza cada 100 eventos.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El disco se desgasta más de lo previsto** — causa: amplificación de escritura ignorada: una página por registro. Corrección: medir bytes escritos por byte de usuario y agrupar volcados. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))
- **Suenan muchas páginas en un incidente** — causa: una causa genera alertas en todos los servicios. Corrección: agrupar e inhibir por dependencia. ([SE-P41-C006](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md))
- **Se silencia en bloque** — causa: fatiga por páginas sin acción. Corrección: retirar o degradar las que no llevan a acción. ([SE-P41-C006](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La altura crece con el logaritmo del número de claves en base el número de hijos: con 4 096 bytes por página y claves y punteros de 16 bytes caben 256 hijos por nodo interno y 40 registros de 100 bytes por hoja. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))
- No hay un número universal: en la práctica un servicio bien mantenido tiene pocas páginas (de cinco a diez) y más tickets. ([SE-P41-C006](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Memoria virtual](../m/memoria-virtual.md), [Almacén](../a/almacen.md), [Byte](../b/byte.md), [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Ancho de banda](../a/ancho-de-banda.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C006 — Memoria, cachés, almacenamiento y jerarquías](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P41-C006 — Alertas accionables y fatiga](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.
- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (149 clases más lo mencionan; las que más):

[SE-P17-C009](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c009-busqueda-glosarios-y-arquitectura-de-conocimiento/README.md), [SE-P17-C012](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c012-proyecto-portal-documental-versionado/README.md), [SE-P17-C002](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c002-tutoriales-how-to-referencia-y-explicacion/README.md), [SE-P19-C010](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c010-seo-metadatos-y-descubribilidad/README.md), [SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md), [SE-P14-C002](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c002-arquitectura-de-informacion-y-navegacion/README.md), [SE-P17-C001](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c001-documentacion-orientada-a-tareas-y-audiencias/README.md), [SE-P19-C014](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: formato de archivo de la base de datos](https://www.sqlite.org/fileformat2.html) — árboles B de páginas de tamaño fijo; autoridad: proyecto SQLite.
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — páginas accionables y urgentes; autoridad: Google (libro técnico, no norma).
- [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) — memtabla, registro, archivos ordenados y compactación; autoridad: proyecto LevelDB.
- [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) — compactación por niveles y escalonada; autoridad: proyecto RocksDB.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos, puntos de control y modo WAL; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Page fault](./page-fault.md) · [Página accionable →](./pagina-accionable.md)
