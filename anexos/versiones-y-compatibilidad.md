# Anexo · Versiones, compatibilidad y ciclo de release

[← Licencias](licencias-de-software.md) · [↑ Anexos](README.md) · [Costo y precio →](costo-planificacion-y-precio.md)

## Propósito y límites

Este anexo enseña a convertir un número de versión en un **contrato verificable**: qué es esa cosa, qué la precede,
con qué es compatible, cuánto se puede confiar en ella, hasta cuándo se mantiene y cómo se demuestra de dónde salió.
No impone un esquema universal: cada ecosistema tiene reglas propias y cada producto debe publicar su política. Las
duraciones y umbrales de los ejemplos son ficticios.

## Capacidad que construye

Diseñar y operar la **política de versiones y releases** de un producto con varios artefactos (API, móvil,
firmware, datos y modelos), incluida su promoción, reversión y retiro.

**Resultados observables:** ordenar identificadores según su especificación; decidir el incremento correcto ante un
cambio; construir una matriz de compatibilidad entre versiones que conviven; definir criterios de entrada y salida
de cada estado de madurez; planificar un cambio de esquema sin interrupción; publicar un manifiesto de release
verificable.

**Prerrequisitos:** control de versiones con etiquetas, nociones de integración continua y de cliente y servidor.

## Glosario contextual

- **Artefacto:** el resultado construido que se instala o ejecuta (paquete, imagen, binario, modelo).
- **Release:** artefacto declarado apto para una audiencia, con identidad, notas y soporte.
- **Despliegue:** instalar un artefacto en un entorno.
- **Exposición:** que usuarios reales reciban el comportamiento.
- **Promoción:** pasar **el mismo** artefacto a un estado de mayor confianza.
- **Digest:** resumen criptográfico del contenido; si cambia un byte, cambia.
- **Procedencia:** registro verificable de qué fuente, proceso y entorno produjeron el artefacto.
- **Skew:** diferencia de versiones entre piezas que funcionan juntas.
- **Backport:** llevar una corrección a una línea anterior.

## Escenario conductor

**RutaViva** gestiona repartos: una API en la nube, apps móviles que los conductores actualizan cuando quieren, un
sensor de temperatura con firmware propio y un modelo que estima tiempos de llegada. Quiere publicar «prueba de
entrega con firma y foto». La app antigua seguirá activa meses, el firmware se actualiza por radio y una versión
defectuosa puede dejar camiones sin operar. ¿Qué se versiona, en qué orden se publica y cómo se vuelve atrás?

## Mapa conceptual

![Commit, etiqueta, artefacto, contrato de interfaz, migración de datos y configuración de despliegue reunidos en un manifiesto de release](figures/anexo-versiones-capas.svg)

**Cómo leer la figura.** Cada caja tiene identidad propia y todas deben poder rastrearse desde el mismo manifiesto de release. La conclusión es que «la
versión del producto» nombra un **conjunto**, que se escribe en un manifiesto.

**Dónde deja de valer.** Un programa de una sola pieza distribuido como un único archivo no necesita tantas identidades; añadirlas sería
burocracia.

## Mecanismo: qué significa versionar

Un identificador de versión puede cumplir ocho funciones distintas. Conviene saber cuál se espera de él:

- **Identidad.** Nombrar exactamente una cosa. *Contraejemplo:* una etiqueta `latest` que cambia de contenido.
- **Orden.** Saber cuál es posterior. Exige una regla de comparación: `1.10.0` es mayor que `1.9.0` aunque como
  texto parezca menor.
- **Compatibilidad.** Comunicar si se puede sustituir una por otra sin cambios.
- **Madurez.** Decir cuánta confianza merece (`rc`, `beta`).
- **Soporte.** Indicar si recibe correcciones y hasta cuándo.
- **Reproducibilidad.** Poder volver a obtener o reconstruir lo mismo.
- **Procedencia.** Rastrear fuente, dependencias y proceso de construcción.
- **Inmutabilidad.** Una versión publicada **no se modifica**; se publica otra.

Ningún número cumple las ocho solo. El número ordena y comunica; el **digest** identifica; la **procedencia**
explica; la **política** promete soporte.

## Esquemas de versionado

### Semantic Versioning (SemVer 2.0.0)

**Definición.** `MAYOR.MENOR.PARCHE[-prerelease][+metadata]`. Exige declarar una **API pública**; sin ella el número
no significa nada. **Reglas.** MAYOR ante cambios incompatibles; MENOR ante funcionalidad compatible o deprecación;
PARCHE ante correcciones compatibles. En `0.y.z` cualquier cosa puede cambiar. Lo publicado no se modifica.

**Prerelease frente a metadata.** El texto tras `-` indica una versión anterior a la final y **participa en el
orden**. El texto tras `+` es información de construcción y **se ignora al ordenar**: `1.0.0` y `1.0.0+build.45`
tienen la misma precedencia aunque sean archivos distintos.

**Cómo se compara una prerelease.** Se separa por puntos; los identificadores numéricos se comparan como números,
los alfanuméricos como texto ASCII, un numérico es menor que uno alfanumérico y, si todo lo anterior empata, la
lista más larga es mayor. De ahí:

`1.0.0-alpha < 1.0.0-alpha.1 < 1.0.0-beta.1 < 1.0.0-rc.1 < 1.0.0` y `1.0.0 = 1.0.0+build.45` en precedencia.

![Escalera de precedencia que sube desde alpha, alpha punto uno, beta punto uno y candidata hasta la versión final, con la metadata de construcción al mismo nivel](figures/anexo-versiones-precedencia.svg)

**Cómo leer la figura.** Subir significa mayor precedencia. La metadata de construcción queda al lado de la versión
final, no encima: no crea una versión más nueva.

**Dónde deja de valer.** Es el orden de SemVer; PEP 440 ordena `dev`, `a`, `b`, `rc` y `post` con otras reglas.

![Árbol que distingue cambio incompatible, funcionalidad compatible y corrección compatible y conduce a incremento mayor, menor o parche](figures/anexo-versiones-semver.svg)

**Cómo leer la figura.** Responde las preguntas de arriba abajo respecto de la API pública declarada. Si un release reúne varios cambios, manda el
de mayor impacto: uno incompatible exige MAYOR aunque venga acompañado de correcciones.

**Dónde deja de valer.** En `0.y.z` la especificación no promete estabilidad y fuera de SemVer el árbol no aplica.

**Límite y error.** «Compatible» es una promesa sobre la API declarada: corregir un error del que alguien dependía
puede romperlo. *Error:* publicar un cambio incompatible como parche → no hay pruebas de contrato → compararlas en
integración.

### CalVer

**Definición.** La versión codifica una fecha, con formatos como `YYYY.MM.MICRO` o `YY.0M`. **Propósito:** comunicar
antigüedad y cadencia (Ubuntu `24.04`). **Mecanismo:** el proyecto declara qué significa cada posición.
**Cuándo sí:** productos con ciclo temporal y ventanas de soporte. **Límite:** no comunica compatibilidad por sí
solo. *Contraejemplo:* una biblioteca cuyos consumidores necesitan saber si romperá su código.

### PEP 440 (Python)

**Definición.** `[N!]N(.N)*[{a|b|rc}N][.postN][.devN]`, más etiqueta local `+texto`. **Orden dentro de una misma
versión:** `1.0.dev1 < 1.0a1.dev1 < 1.0a1 < 1.0b1 < 1.0rc1 < 1.0 < 1.0.post1`. El **epoch** (`1!2.0`) permite
reiniciar la numeración. Las versiones locales no se publican en el índice público. **Diferencias con SemVer:**
sin guion obligatorio, admite *post-releases* y *developmental releases*, y no define qué cambio justifica cada
número. **Operadores:** `==`, `!=`, `>=`, `~=` (*compatible release*: `~=2.2` equivale a `>=2.2, ==2.*`). *Error:*
publicar `1.0-beta` esperando comportamiento SemVer; las herramientas lo normalizan a `1.0b0`.

### Go Modules

**Definición.** Versiones SemVer con `v` inicial. **Regla de importación:** desde `v2`, la ruta del módulo incluye el
sufijo (`ejemplo.com/lib/v2`), de modo que dos mayores pueden coexistir. **Pseudo-versiones** como
`v0.0.0-20191109021931-daa7c04131f5` nombran un *commit* sin etiqueta. La selección usa **la versión mínima** que
satisface todos los requisitos, no la más nueva. `go.sum` registra hashes. *Error:* etiquetar `v2.0.0` sin cambiar
la ruta.

### Rangos de npm

`^1.2.3` admite `>=1.2.3 <2.0.0`; `~1.2.3` admite `>=1.2.3 <1.3.0`; en `0.x`, `^0.2.3` admite solo `<0.3.0`. Las
prereleases **no** entran en un rango salvo que este mencione una prerelease de la misma tripleta. El rango expresa
intención; el **archivo de bloqueo** fija lo instalado. *Error:* creer que `package.json` reproduce una instalación.

### Build numbers

Contador del sistema de construcción. Distingue construcciones de la misma versión visible. Debe ser único y
creciente en su ámbito; **no** comunica compatibilidad. *Ejemplo:* `2.4.0 (build 5812)`.

### Hashes y digests

Identifican contenido: `sha256:…`. Una imagen OCI se referencia por etiqueta (mutable) o por **digest**
(inmutable). *Mecanismo:* quien descarga recalcula y compara. *Límite:* un hash no dice quién lo produjo; para eso
se necesita firma. *Error:* publicar el hash junto al archivo en el mismo servidor y creer que protege de un
atacante que controla ambos.

### Versiones de API

Opciones: en la ruta (`/v2`), en una cabecera o tipo de contenido, o por fecha fijada por cliente. **Decisión
principal:** evolucionar sin versión nueva mientras los cambios sean aditivos. **Cambios que rompen:** quitar o
renombrar campos, cambiar tipos o significado, hacer obligatorio algo opcional, añadir valores a una enumeración que
el cliente no tolera. *Evidencia:* pruebas de contrato con consumidores reales.

### Versiones de protocolo

Las partes **negocian** al conectar (TLS, HTTP/2). Se necesita identificar capacidades, tolerar extensiones
desconocidas y prevenir degradaciones forzadas por un atacante. *Error:* rechazar cualquier campo nuevo, lo que
impide evolucionar.

### Versiones de esquema de datos

Dos mundos: **base de datos**, con migraciones numeradas y reversibles cuando sea posible; y **mensajes**, con
Protocol Buffers o Avro. En Protobuf **no se reutilizan números de campo**; se reservan. En Avro, la resolución usa
el esquema del escritor y el del lector y los valores por defecto permiten añadir campos. *Evidencia:* registro de
esquemas con modo de compatibilidad exigido.

### Versiones de aplicaciones móviles

Dos identificadores: el visible (`versionName` en Android, `CFBundleShortVersionString` en Apple) y el interno
creciente (`versionCode`, `CFBundleVersion`). Google Play no admite reutilizar un `versionCode` y su máximo es
2.100.000.000. **Particularidad:** no controlas cuándo actualiza el usuario, de modo que el servidor debe convivir
con varias versiones y poder exigir una mínima con aviso claro. **No hay rollback** en el dispositivo: se publica
una versión nueva con número mayor.

### Versiones de firmware

Incluyen modelo de hardware, revisión de placa, cargador de arranque y firmware. Requiere particiones A/B o imagen
de recuperación, firma verificada y **protección anti-retroceso** cuando una versión antigua es vulnerable. *Riesgo:*
una actualización irreversible deja equipos inutilizados. *Evidencia:* matriz firmware × hardware probada.

### Versiones de modelos y datasets

Un modelo es código, pesos, datos de entrenamiento, preprocesamiento y configuración. Se versionan todos con hashes
y se registra la evaluación. Un dataset publica versión, procedencia, cambios, particiones y licencia. *Límite:*
igual código y datos pueden producir pesos distintos; se registra la semilla y el entorno, y aun así se conserva el
artefacto. *Contraejemplo:* `modelo_final_v2_bueno.pkl`.

## Estados de madurez

Los nombres no son universales. Cada ficha describe una **convención recomendada** que tu política debe fijar.

![Recorrido de un release desde desarrollo y prerelease hasta disponibilidad general, mantenimiento, deprecación y fin de vida con rollback](figures/anexo-versiones-ciclo.svg)

**Cómo leer la figura.** Avanzar exige superar un criterio; el retorno desde el despliegue al artefacto anterior muestra que retroceder es un
resultado legítimo.

**Dónde deja de valer.** No todos los productos usan todos los estados. En entrega continua los criterios siguen siendo necesarios aunque las
etapas no tengan nombre.

### Estado: Snapshot

- **Objetivo.** Fijar el estado del código en un instante para probar o compartir.
- **Audiencia.** El equipo y su integración.
- **Estabilidad esperada.** Ninguna.
- **Compatibilidad prometida.** Ninguna; el siguiente puede romper todo.
- **Calidad y pruebas.** Compila y pasa pruebas rápidas.
- **Datos y migraciones.** Solo datos sintéticos y desechables.
- **Soporte.** Ninguno.
- **Telemetría.** Resultado de la construcción.
- **Criterio de entrada.** Un commit identificado.
- **Criterio de salida.** Deja de interesar o entra en una construcción verificada.
- **Promoción.** No se promueve por nombre: se construye una candidata desde su commit.
- **Retroceso o retiro.** Se elimina según retención.
- **Riesgo en producción.** Contenido que cambia bajo la misma etiqueta, como un SNAPSHOT de Maven.

### Estado: Nightly

- **Objetivo.** Detectar pronto fallos de integración con una construcción programada.
- **Audiencia.** Desarrollo y probadores voluntarios.
- **Estabilidad esperada.** Baja.
- **Compatibilidad prometida.** Ninguna entre noches.
- **Calidad y pruebas.** Suite completa que quizá no cabe en cada cambio.
- **Datos y migraciones.** Datos desechables; migraciones sin garantía.
- **Soporte.** Mejor esfuerzo.
- **Telemetría.** Fallos, tiempos de construcción, cierres inesperados.
- **Criterio de entrada.** Rama principal en un horario.
- **Criterio de salida.** La noche siguiente.
- **Promoción.** El commit de una nightly sana puede iniciar la candidata.
- **Retroceso o retiro.** Se retira si corrompe datos o expone secretos.
- **Riesgo en producción.** Usarla como versión estable porque «trae el arreglo».

### Estado: Development build

- **Objetivo.** Depurar con símbolos, registros ampliados y funciones activables.
- **Audiencia.** Desarrolladores.
- **Estabilidad esperada.** Variable.
- **Compatibilidad prometida.** Ninguna.
- **Calidad y pruebas.** Lo que el autor ejecute localmente.
- **Datos y migraciones.** Entornos locales.
- **Soporte.** Ninguno.
- **Telemetría.** Registros detallados, sin datos reales.
- **Criterio de entrada.** Cualquier cambio local o de rama.
- **Criterio de salida.** Se integra o descarta.
- **Promoción.** Nunca: se reconstruye en la canalización limpia.
- **Retroceso o retiro.** Se borra.
- **Riesgo en producción.** Credenciales de prueba y consolas de depuración abiertas.

### Estado: Experimental

- **Objetivo.** Aprender si una idea vale la pena.
- **Audiencia.** Quien la activa a sabiendas.
- **Estabilidad esperada.** Baja.
- **Compatibilidad prometida.** Puede desaparecer.
- **Calidad y pruebas.** Pruebas del camino principal y de que apagada no afecta.
- **Datos y migraciones.** Datos separables y borrables.
- **Soporte.** Sin compromiso.
- **Telemetría.** Uso, abandono y errores de la función.
- **Criterio de entrada.** Hipótesis y criterio de éxito escritos.
- **Criterio de salida.** Fecha límite alcanzada.
- **Promoción.** A alpha si la hipótesis se sostiene.
- **Retroceso o retiro.** Se elimina el código y la bandera.
- **Riesgo en producción.** Experimentos permanentes que nadie se atreve a quitar.

### Estado: Canary

- **Objetivo.** Descubrir con poco tráfico real un defecto antes de extenderlo.
- **Audiencia.** Porción pequeña y representativa.
- **Estabilidad esperada.** Se espera la de producción, aún sin probar.
- **Compatibilidad prometida.** La misma que la versión actual.
- **Calidad y pruebas.** Todos los gates previos superados.
- **Datos y migraciones.** Solo migraciones compatibles en ambos sentidos.
- **Soporte.** Completo, con guardia atenta.
- **Telemetría.** Comparación contra grupo de control: errores, latencia, negocio.
- **Criterio de entrada.** Artefacto candidato y reversión ensayada.
- **Criterio de salida.** Ventana mínima cumplida sin degradación.
- **Promoción.** Ampliar porcentaje del mismo artefacto.
- **Retroceso o retiro.** Umbral superado: se vuelve al anterior automáticamente.
- **Riesgo en producción.** Muestra no representativa o efectos que tardan días.

### Estado: Preview

- **Objetivo.** Mostrar una capacidad futura para recibir opinión.
- **Audiencia.** Clientes invitados o autoservicio informado.
- **Estabilidad esperada.** Razonable, sin garantías.
- **Compatibilidad prometida.** Interfaz sujeta a cambios.
- **Calidad y pruebas.** Seguridad y privacidad ya evaluadas.
- **Datos y migraciones.** Datos exportables; puede exigirse recrear.
- **Soporte.** Limitado y sin acuerdo de nivel de servicio.
- **Telemetría.** Adopción y comentarios.
- **Criterio de entrada.** Documentación y aviso de condiciones.
- **Criterio de salida.** Preguntas de diseño respondidas.
- **Promoción.** A beta o GA según madurez.
- **Retroceso o retiro.** Se cancela avisando y permitiendo exportar.
- **Riesgo en producción.** Clientes que construyen dependencias críticas.

### Estado: Early access

- **Objetivo.** Entregar antes a cambio de colaboración, a veces de pago.
- **Audiencia.** Grupo seleccionado con acuerdo.
- **Estabilidad esperada.** Variable.
- **Compatibilidad prometida.** La que fije el acuerdo.
- **Calidad y pruebas.** Como preview o superior.
- **Datos y migraciones.** Plan de migración hacia la versión final.
- **Soporte.** Canal directo.
- **Telemetría.** Uso y problemas por cliente.
- **Criterio de entrada.** Acuerdo firmado y criterios de salida.
- **Criterio de salida.** Fin del programa.
- **Promoción.** A GA con migración.
- **Retroceso o retiro.** Rescisión con exportación.
- **Riesgo en producción.** Excepciones por cliente que se vuelven permanentes.

### Estado: Alpha

- **Objetivo.** Validar que la solución funciona de extremo a extremo con funciones incompletas.
- **Audiencia.** Equipo y pocos externos tolerantes.
- **Estabilidad esperada.** Inestable.
- **Compatibilidad prometida.** Ninguna.
- **Calidad y pruebas.** Pruebas del flujo principal; defectos conocidos listados.
- **Datos y migraciones.** Datos de prueba; se pueden perder.
- **Soporte.** Sin compromiso.
- **Telemetría.** Fallos y rutas recorridas.
- **Criterio de entrada.** Flujo principal ejecutable.
- **Criterio de salida.** Alcance completo definido.
- **Promoción.** A beta cuando no faltan funciones.
- **Retroceso o retiro.** Volver a diseño si la arquitectura no responde.
- **Riesgo en producción.** Pérdida de datos.

### Estado: Beta

- **Objetivo.** Encontrar defectos con uso realista y funciones casi completas.
- **Audiencia.** Usuarios voluntarios más amplios.
- **Estabilidad esperada.** Media.
- **Compatibilidad prometida.** Intención de no romper, sin garantía.
- **Calidad y pruebas.** Pruebas funcionales, de seguridad, carga inicial y accesibilidad.
- **Datos y migraciones.** Migraciones ensayadas; los datos deberían conservarse.
- **Soporte.** Acotado.
- **Telemetría.** Tasa de fallos, rendimiento y embudos.
- **Criterio de entrada.** Alcance completo y documentación.
- **Criterio de salida.** Sin defectos críticos abiertos durante una ventana.
- **Promoción.** A release candidate con congelación de funciones.
- **Retroceso o retiro.** Nuevo ciclo beta si aparecen cambios grandes.
- **Riesgo en producción.** Betas eternas que se usan como producto.

### Estado: Release candidate

- **Objetivo.** Comprobar que este artefacto exacto puede ser la versión final.
- **Audiencia.** Quienes validan integración y operación.
- **Estabilidad esperada.** Alta.
- **Compatibilidad prometida.** La de la versión final.
- **Calidad y pruebas.** Regresión completa, actualización desde versiones soportadas, reversión.
- **Datos y migraciones.** Migración definitiva ensayada con volumen real.
- **Soporte.** El previsto para GA.
- **Telemetría.** El conjunto completo de producción.
- **Criterio de entrada.** Congelación de funciones y notas redactadas.
- **Criterio de salida.** Ventana sin bloqueantes.
- **Promoción.** Se publica como GA **sin reconstruir** (solo cambia la etiqueta o el canal).
- **Retroceso o retiro.** Un bloqueante genera rc siguiente.
- **Riesgo en producción.** Cambios «pequeños» entre la última rc y GA.

### Estado: GA

- **Objetivo.** Disponibilidad general: se ofrece a todos con compromiso.
- **Audiencia.** Todo el público previsto.
- **Estabilidad esperada.** La declarada en objetivos de servicio.
- **Compatibilidad prometida.** Según la política publicada.
- **Calidad y pruebas.** Gates superados con evidencia.
- **Datos y migraciones.** Migraciones documentadas y reversibles o con plan.
- **Soporte.** El comprometido.
- **Telemetría.** Objetivos de servicio y adopción.
- **Criterio de entrada.** Artefacto firmado, notas, soporte listo.
- **Criterio de salida.** Sustituida o deprecada.
- **Promoción.** A maintenance o LTS.
- **Retroceso o retiro.** Withdrawn si el daño supera al beneficio.
- **Riesgo en producción.** Confundir disponible con probado en todos los contextos.

### Estado: Stable

- **Objetivo.** Canal recomendado para uso normal.
- **Audiencia.** Mayoría de usuarios.
- **Estabilidad esperada.** Alta.
- **Compatibilidad prometida.** La del producto.
- **Calidad y pruebas.** Superó canales previos.
- **Datos y migraciones.** Actualizaciones automáticas seguras.
- **Soporte.** Completo.
- **Telemetría.** Salud tras cada actualización.
- **Criterio de entrada.** Promoción desde beta o candidata.
- **Criterio de salida.** Reemplazada por la siguiente estable.
- **Promoción.** Se actualiza.
- **Retroceso o retiro.** Reversión de canal o versión correctiva.
- **Riesgo en producción.** «Estable» no significa «sin cambios» ni «LTS».

### Estado: Maintenance

- **Objetivo.** Corregir defectos y seguridad sin añadir funciones.
- **Audiencia.** Quienes aún no migran.
- **Estabilidad esperada.** Alta.
- **Compatibilidad prometida.** Estricta.
- **Calidad y pruebas.** Regresión dirigida más suite de la línea.
- **Datos y migraciones.** Sin cambios de esquema salvo imprescindibles.
- **Soporte.** Correcciones según severidad.
- **Telemetría.** Incidentes y adopción de parches.
- **Criterio de entrada.** Existe una línea más nueva.
- **Criterio de salida.** Fecha de fin de soporte.
- **Promoción.** A end of support.
- **Retroceso o retiro.** Fin anticipado anunciado si no se puede mantener.
- **Riesgo en producción.** Dependencias propias que ya no reciben parches.

### Estado: LTS

- **Objetivo.** Ofrecer una línea soportada durante un período largo.
- **Audiencia.** Organizaciones que priorizan estabilidad.
- **Estabilidad esperada.** Muy alta.
- **Compatibilidad prometida.** Sin cambios incompatibles en la línea.
- **Calidad y pruebas.** Matriz de plataformas y actualización desde la LTS anterior.
- **Datos y migraciones.** Camino documentado LTS a LTS.
- **Soporte.** Plazo publicado con fecha final.
- **Telemetría.** Versiones desplegadas por cliente.
- **Criterio de entrada.** Versión madura designada con calendario.
- **Criterio de salida.** Fin de la ventana.
- **Promoción.** A end of life tras avisos.
- **Retroceso o retiro.** Rara vez; se comunica y se ofrece migración.
- **Riesgo en producción.** Acumular salto enorme al terminar el plazo.

### Estado: Deprecated

- **Objetivo.** Avisar que algo dejará de existir y cuál es la alternativa.
- **Audiencia.** Consumidores actuales.
- **Estabilidad esperada.** La misma.
- **Compatibilidad prometida.** Sigue funcionando durante el plazo.
- **Calidad y pruebas.** Pruebas que aseguren el comportamiento hasta la retirada.
- **Datos y migraciones.** Herramientas de migración.
- **Soporte.** Mantiene correcciones acordadas.
- **Telemetría.** Uso restante por consumidor.
- **Criterio de entrada.** Alternativa disponible y guía publicada.
- **Criterio de salida.** Plazo cumplido y uso residual tratado.
- **Promoción.** A retiro.
- **Retroceso o retiro.** Se puede extender si la alternativa no está lista.
- **Riesgo en producción.** Avisos que nadie lee; use también cabeceras y registros.

### Estado: End of support

- **Objetivo.** Terminar la atención y las correcciones.
- **Audiencia.** Quienes siguen en la versión.
- **Estabilidad esperada.** La que tuviera, sin mejoras.
- **Compatibilidad prometida.** Sin nuevas garantías.
- **Calidad y pruebas.** No aplica salvo la última verificación.
- **Datos y migraciones.** Exportación disponible.
- **Soporte.** Ninguno o contrato extendido de pago.
- **Telemetría.** Instalaciones pendientes.
- **Criterio de entrada.** Fecha anunciada alcanzada.
- **Criterio de salida.** Permanece hasta el fin de vida.
- **Promoción.** A end of life.
- **Retroceso o retiro.** Soporte extendido excepcional.
- **Riesgo en producción.** Vulnerabilidades sin parche.

### Estado: End of life

- **Objetivo.** Retirar el producto o línea: no se distribuye ni, si es servicio, opera.
- **Audiencia.** Todos los afectados.
- **Estabilidad esperada.** No aplica.
- **Compatibilidad prometida.** Ninguna.
- **Calidad y pruebas.** Verificar el apagado y la eliminación segura.
- **Datos y migraciones.** Entrega, archivo o borrado según obligaciones.
- **Soporte.** Cerrado.
- **Telemetría.** Tráfico residual hasta cero.
- **Criterio de entrada.** Migraciones realizadas y comunicadas.
- **Criterio de salida.** Recursos eliminados.
- **Promoción.** Final del ciclo.
- **Retroceso o retiro.** No hay vuelta salvo decisión nueva.
- **Riesgo en producción.** Dominios, claves y paquetes abandonados que otros toman.

### Estado: Withdrawn

- **Objetivo.** Retirar una versión publicada por defecto grave, legal o de seguridad.
- **Audiencia.** Quien la tenga o pueda obtenerla.
- **Estabilidad esperada.** Considerada no segura.
- **Compatibilidad prometida.** Se recomienda otra.
- **Calidad y pruebas.** Confirmar el defecto y la versión alternativa.
- **Datos y migraciones.** Reparar datos afectados.
- **Soporte.** Asistencia para salir.
- **Telemetría.** Cuántos siguen expuestos.
- **Criterio de entrada.** Riesgo confirmado.
- **Criterio de salida.** Alternativa adoptada.
- **Promoción.** No se promueve.
- **Retroceso o retiro.** Es el retiro; en índices como PyPI se marca *yanked*.
- **Riesgo en producción.** Borrar el artefacto puede romper construcciones reproducibles.

### Estado: Hotfix

- **Objetivo.** Corregir con urgencia un fallo en producción.
- **Audiencia.** Afectados.
- **Estabilidad esperada.** Debe igualar a la base.
- **Compatibilidad prometida.** Compatibilidad de parche.
- **Calidad y pruebas.** Prueba que reproduce el fallo más regresión mínima obligatoria.
- **Datos y migraciones.** Evitar migraciones; si las hay, con respaldo.
- **Soporte.** Guardia activa.
- **Telemetría.** Señal del fallo antes y después.
- **Criterio de entrada.** Severidad que no admite esperar.
- **Criterio de salida.** Fallo resuelto y revisado.
- **Promoción.** Se integra a las líneas principal y soportadas.
- **Retroceso o retiro.** Reversión si empeora.
- **Riesgo en producción.** Corrección que no vuelve a la rama principal y reaparece.

### Estado: Post-release

- **Objetivo.** Publicar una corrección que no cambia el software esencial, como metadatos.
- **Audiencia.** Quienes instalan después.
- **Estabilidad esperada.** Igual.
- **Compatibilidad prometida.** Idéntica.
- **Calidad y pruebas.** Verificar que el código no cambió.
- **Datos y migraciones.** Ninguna.
- **Soporte.** El de la versión base.
- **Telemetría.** Descargas correctas.
- **Criterio de entrada.** Defecto de empaquetado o notas.
- **Criterio de salida.** Publicada.
- **Promoción.** Sustituye a la base en resoluciones.
- **Retroceso o retiro.** Retirar si alteró comportamiento.
- **Riesgo en producción.** Usar `.post1` de PEP 440 para esconder cambios funcionales.

### Contraste de convenciones

| Sistema | Cómo nombra la madurez | Qué promete |
|---|---|---|
| SemVer | Texto libre tras `-` | Solo orden; nada sobre calidad |
| PEP 440 | `dev`, `a`, `b`, `rc`, final, `post` | Orden y normalización definidos |
| Kubernetes (APIs) | `v1alpha1`, `v1beta1`, `v1` | Reglas de deprecación por nivel |
| Canales Canary, Dev, Beta, Stable (como Chrome) | Flujo de distribución | Riesgo y cadencia, no número |

En Kubernetes la política dice que una API GA puede deprecarse pero no retirarse dentro de la misma versión mayor
de Kubernetes; una beta se depreca a más tardar 9 meses o 3 versiones menores tras introducirse (lo que sea más
largo) y deja de servirse tras un plazo igual; una alpha puede desaparecer en cualquier versión sin aviso. Es un
ejemplo de que **la promesa la crea la política**, no la palabra.

## Release, despliegue y exposición

Son tres decisiones separables:

- **Release:** «este artefacto es apto para esta audiencia».
- **Despliegue:** «está instalado en este entorno».
- **Exposición:** «estos usuarios reciben este comportamiento».

![Tres líneas paralelas que muestran el mismo artefacto liberado, luego desplegado y finalmente expuesto de forma gradual mediante una bandera de función](figures/anexo-versiones-exposicion.svg)

**Cómo leer la figura.** El tiempo avanza hacia la derecha. El código puede estar desplegado y apagado; la
exposición crece sin volver a desplegar y puede volver a cero sin revertir binarios.

**Dónde deja de valer.** En aplicaciones instaladas y firmware, el usuario controla el despliegue y apagar una
función exige que la bandera ya exista en la versión instalada.

### Estrategias de entrega

- **Feature flags.** Interruptores de comportamiento. Tipos: de release, de experimento, operativos y de permiso.
  Cada una necesita dueño, valor por defecto seguro y fecha de retirada. *Error:* combinaciones nunca probadas.
- **Canary deployment.** Nueva versión para una fracción; se compara y se amplía o revierte. Requiere métricas
  comparables y tráfico suficiente.
- **Blue/green.** Dos entornos completos; se conmuta el tráfico. Reversión rápida; costo doble temporal; los datos
  compartidos siguen siendo el problema.
- **Rolling upgrade.** Se reemplazan instancias por tandas: **conviven dos versiones**, de modo que deben ser
  compatibles entre sí.
- **Rollback.** Volver al artefacto anterior. Solo es seguro si los datos escritos por la nueva versión son legibles
  por la anterior.
- **Roll-forward.** Publicar una corrección. Es la única salida cuando el cambio es irreversible o en móviles.

## Compatibilidad

- **Backward (hacia atrás):** lo nuevo entiende lo antiguo. Un servidor nuevo atiende clientes viejos; un lector
  nuevo lee datos viejos.
- **Forward (hacia delante):** lo antiguo tolera lo nuevo. Un lector viejo ignora campos que no conoce.
- **De lectura y de escritura:** poder leer un formato no implica escribirlo sin perder información. Un cliente
  viejo que lee y vuelve a guardar puede **borrar** campos nuevos.

![Cuatro recorridos de compatibilidad entre lector nuevo y datos antiguos, lector antiguo y datos nuevos, y clientes y servidores de distinta edad](figures/anexo-versiones-compatibilidad.svg)

**Cómo leer la figura.** Cada recorrido tiene dirección y necesita su propia prueba. Durante un despliegue gradual los cuatro ocurren a la vez,
de modo que probar solo la pareja nueva con nueva no demuestra nada.

**Dónde deja de valer.** No fija cuántas versiones atrás se admiten: eso lo decide la política N-k y los datos de adopción.

### N, N-1, N+1 y version skew

Si N es la versión actual, N-1 es la anterior y N+1 la siguiente. Una política dice, por ejemplo, «el servidor N
admite clientes N-2 a N». El orden de actualización sale de ella: normalmente **primero el servidor** y después los
clientes. Kubernetes publica una política concreta: las instancias del servidor de API de un clúster en alta
disponibilidad pueden diferir como máximo en una versión menor y el agente de nodo (*kubelet*) no puede ser más
nuevo que el servidor y puede estar hasta tres menores por detrás.

### Expand, migrate, contract

Para cambiar un esquema sin detener el servicio:

1. **Expand:** añadir lo nuevo sin quitar lo viejo (columna opcional).
2. **Escribir en ambos** y desplegar lectores que toleren los dos.
3. **Migrate:** rellenar datos históricos por tandas reanudables y verificar.
4. **Cambiar las lecturas** a lo nuevo.
5. **Contract:** retirar lo viejo cuando ninguna versión en uso lo necesite.

Cada paso es reversible hasta el último. *Error:* renombrar una columna en un solo despliegue → las instancias
viejas fallan durante la actualización.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE entrega (id INTEGER PRIMARY KEY, receptor TEXT NOT NULL)")
db.execute("INSERT INTO entrega VALUES (1, 'Ana Soto')")
# 1. expand: columna nueva y opcional
db.execute("ALTER TABLE entrega ADD COLUMN receptor_nombre TEXT")
# 2. un escritor antiguo sigue funcionando
db.execute("INSERT INTO entrega (id, receptor) VALUES (2, 'Luis Paz')")
# 3. migrate: relleno repetible
for _ in range(2):
    db.execute("UPDATE entrega SET receptor_nombre = receptor WHERE receptor_nombre IS NULL")
faltan = db.execute("SELECT COUNT(*) FROM entrega WHERE receptor_nombre IS NULL").fetchone()[0]
print("pendientes:", faltan)  # pendientes: 0
```

## Deprecación, soporte y mantenimiento

- **Deprecación:** anuncio con alternativa, fecha y medición de uso. En HTTP existen las cabeceras `Deprecation`
  (RFC 9745) y `Sunset` (RFC 8594) para comunicarlo a las máquinas.
- **Política de soporte:** qué versiones reciben qué (funciones, defectos, solo seguridad), durante cuánto, en qué
  plataformas y con qué tiempos de respuesta.
- **Ramas de mantenimiento:** una por línea soportada; las correcciones nacen en la principal y se llevan atrás.
- **Backports:** se seleccionan cambios mínimos, se prueban en cada línea y se registra cuáles los incluyen.
- **Security releases:** coordinación privada, corrección para todas las líneas soportadas, aviso con severidad,
  versiones afectadas, corregidas y mitigación. No se mezclan con funciones.

## Comunicación y procedencia

- **Changelog:** historia legible por versión: añadido, cambiado, deprecado, retirado, corregido y seguridad.
- **Migration guide:** quién se ve afectado, pasos, comprobación, reversión y plazo.
- **Release manifest:** la lista exacta de artefactos, versiones y digests que forman el release.
- **SBOM:** componentes incluidos en cada artefacto.
- **Firmas:** permiten verificar quién publicó.
- **Hashes:** permiten verificar integridad.
- **Procedencia:** atestación de fuente, constructor y parámetros. SLSA define niveles crecientes de garantía sobre
  la construcción.

```json
{
  "release": "rutaviva-2026.2.0",
  "estado": "rc.2",
  "artefactos": [
    {"nombre": "api", "version": "4.8.0", "digest": "sha256:EJEMPLO_API"},
    {"nombre": "app-android", "version": "3.2.0", "versionCode": 30200},
    {"nombre": "firmware-frio", "version": "1.6.1", "hardware": ["revB", "revC"]},
    {"nombre": "modelo-eta", "version": "2026.11.1", "dataset": "viajes-2026.10"}
  ],
  "compatibilidad": {"api_admite_app_desde": "3.0.0"},
  "reversion": {"api": "4.7.3", "firmware-frio": "particion A"}
}
```

Los valores `EJEMPLO_` son marcadores didácticos: un manifiesto real lleva el digest calculado.

## Caso completo: de nightly a GA, LTS y fin de vida

**Capacidad:** prueba de entrega con firma y foto.

| Etapa | Qué se hace | Gate para avanzar |
|---|---|---|
| Nightly | Función detrás de bandera apagada; expand de la tabla | Suite completa y app N-1 sin cambios de conducta |
| Alpha | Conductores internos, datos ficticios | Flujo completo sin conexión y con reintento idempotente |
| Beta | Treinta conductores voluntarios | Fallos por sesión < 0,5 %, subida de foto p95 < 20 s |
| RC | Artefactos congelados; ensayo de actualización y reversión | Cero bloqueantes durante siete días |
| Canary | 5 % de rutas contra grupo de control | Errores y tiempo por entrega sin empeorar |
| GA | Exposición gradual 5 → 25 → 100 % | Objetivos de servicio sostenidos dos semanas |
| LTS | Línea 2026.2 para clientes regulados | Calendario de soporte publicado |
| EOL | Retiro tras migración | Uso cero y evidencia exportada o archivada |

**Qué salió mal en el ejemplo.** En canary, la tasa de error sube en teléfonos con poca memoria: la foto sin
comprimir cierra la app. **Decisión:** se apaga la bandera (reversión de exposición, no de despliegue), se mantiene la
API porque solo añadió campos opcionales, se publica `3.2.1` (en móvil solo cabe avanzar) y se repite el canary.
El firmware no se toca. La columna antigua no se elimina hasta que la app mínima soportada sea 3.2.1.

**Evidencia conservada:** manifiesto, resultados de gates, gráfica comparativa, decisión y hora, versiones
expuestas.

**Fin de vida.** Se anuncia con doce meses (plazo del ejemplo), se entrega guía a la línea siguiente, se mide quién
sigue, se cierran endpoints con respuestas explicativas, se conservan o borran datos según las obligaciones y se
retiran claves de firma con un procedimiento.

![Relación de decisiones de promoción, apagado de bandera, versión correctiva y retiro a lo largo de la vida de una capacidad, con la columna antigua retirada al final](figures/anexo-versiones-caso.svg)

**Cómo leer la figura.** Observa que la reversión no desandó todo: apagó exposición, publicó hacia delante y pospuso
la contracción del esquema.

**Dónde deja de valer.** Si la nueva versión hubiese escrito datos que la anterior no entiende, apagar la bandera no
bastaría y habría que reparar datos.

## Ejemplos y contraejemplos

- **Correcto:** desplegar por digest y publicar la etiqueta legible junto a él.
- **Contraejemplo:** reemplazar el archivo de `1.4.0` para «arreglar una errata».
- **Correcto:** `2.0.0` cuando se elimina un campo público.
- **Contraejemplo:** saltar a `5.0.0` solo por marketing en una biblioteca que promete SemVer.
- **Correcto:** exigir versión mínima de app con aviso previo.
- **Contraejemplo:** romper la API y descubrir por los reclamos que había clientes viejos.

## Decisiones y trade-offs

| Decisión | Ventaja | Costo |
|---|---|---|
| Soportar muchas líneas | Clientes actualizan a su ritmo | Backports y matriz de pruebas |
| Ventana de compatibilidad amplia | Despliegues sin coordinación | Código antiguo vivo |
| Entrega continua sin versiones visibles | Menos ceremonia | Exige telemetría y banderas disciplinadas |
| CalVer | Antigüedad evidente | No informa compatibilidad |
| LTS | Previsibilidad | Divergencia de la rama principal |

## Práctica guiada

1. **Inventaría** los artefactos de RutaViva y su identificador.
2. **Ordena** versiones con este programa y contrástalo con la especificación:

```python
import re

def clave(version: str):
    base = version.split("+", 1)[0]                       # la metadata no ordena
    nucleo, _, pre = base.partition("-")
    numeros = tuple(int(n) for n in nucleo.split("."))
    if not pre:
        return numeros, 1, ()                              # la final va después
    partes = tuple((0, int(p)) if re.fullmatch(r"\d+", p) else (1, p) for p in pre.split("."))
    return numeros, 0, partes

v = ["1.0.0", "1.0.0-rc.1", "1.0.0-alpha.1", "1.0.0-beta.1", "1.0.0-alpha"]
print(sorted(v, key=clave))
print(clave("1.0.0") == clave("1.0.0+build.45"))          # True
```

3. **Escribe la política** de compatibilidad y soporte.
4. **Planifica** el cambio de esquema con expand/migrate/contract.
5. **Define gates** con umbral, ventana y responsable.
6. **Ensaya la reversión** en un entorno de prueba y cronométrala.
7. **Genera el manifiesto** con digests reales (`certutil -hashfile archivo SHA256` en Windows, `sha256sum` en
   Linux).

## Artefactos que debes producir

Política de versiones, matriz de compatibilidad, tabla de estados con criterios, plan de migración, manifiesto,
changelog, guía de migración, procedimiento de reversión y calendario de soporte.

## Ejercicios graduados

**Básicos**

1. Ordena `2.0.0`, `2.0.0-rc.2`, `2.0.0-rc.10`, `1.10.0`, `1.9.9`.
2. ¿Qué admite `^0.4.2`?
3. Distingue release, despliegue y exposición con un ejemplo propio.

**Intermedios**

4. Clasifica cinco cambios de API como mayor, menor o parche y justifica el dudoso.
5. Diseña la matriz N-1 a N+1 de la app y la API.
6. Redacta la deprecación de un endpoint con fechas y medición.

**Avanzados**

7. Planifica la actualización de firmware de diez mil equipos con dos revisiones de placa.
8. Versiona un modelo y su dataset y define cuándo retirarlo.
9. Diseña una política LTS y estima su costo de mantenimiento.

## Reto integrador

Publica un release ficticio de RutaViva desde nightly hasta GA con manifiesto, gates, un fallo en canary, decisión de
reversión y comunicación al cliente. Otra persona debe poder auditar cada decisión.

## Preguntas frecuentes

**¿Cuándo pasar a 1.0.0?** Cuando hay usuarios que dependen de la API y estás dispuesto a prometer compatibilidad.

**¿Una corrección de seguridad puede romper compatibilidad?** A veces debe; se declara claramente y se ofrece
migración.

**¿La RC se reconstruye para GA?** Conviene que no: lo probado es el artefacto, no el commit.

**¿Basta una etiqueta de Git?** Identifica fuente, no el binario ni sus dependencias.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| No se sabe qué corre | Etiquetas mutables | Desplegar y registrar digest |
| La reversión rompe datos | Migración destructiva | Expand/migrate/contract |
| App antigua falla | Cambio incompatible sin ventana | Pruebas con clientes N-k |
| El arreglo reaparece | Hotfix no integrado | Exigir integración a la principal |
| Instalaciones distintas | Sin archivo de bloqueo | Bloquear y verificar hashes |
| Beta en producción por años | Sin criterio de salida | Fecha y condiciones |

## Criterio de aceptación

(1) Cada artefacto tiene identificador, orden y regla de compatibilidad; (2) cada estado usado tiene entrada, salida
y soporte; (3) la matriz de versiones concurrentes está probada; (4) la reversión se ensayó; (5) el manifiesto
permite verificar los artefactos; (6) hay fechas de soporte y retiro o una razón explícita para no fijarlas.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad:** firma, protección de claves, anti-retroceso y correcciones para líneas soportadas.
- **Ética:** no forzar actualizaciones que degraden funciones pagadas sin informar.
- **Accesibilidad:** las notas y avisos de actualización deben ser claros y compatibles con lectores de pantalla; una
  actualización obligatoria no debe romper tecnologías de apoyo.
- **Legal:** contratos, consumo y regulación sectorial pueden exigir plazos de soporte o notificación de
  vulnerabilidades.

## Límites

No cubre todos los gestores de paquetes. Las políticas de proveedores cambian: verifica la fuente antes de
depender de un número. Los umbrales y plazos de RutaViva son ejemplos didácticos.

## Fuentes verificadas

Verificadas el 2026-12-03.

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html): reglas, precedencia y metadata.
- [CalVer](https://calver.org/): formatos basados en fecha.
- [PyPA, Version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/): PEP 440.
- [Go Modules Reference](https://go.dev/ref/mod): sufijo mayor, pseudo-versiones y selección mínima.
- [node-semver](https://github.com/npm/node-semver): rangos `^`, `~` y prereleases.
- [Kubernetes Version Skew Policy](https://kubernetes.io/releases/version-skew-policy/): desfase permitido.
- [Kubernetes Deprecation Policy](https://kubernetes.io/docs/reference/using-api/deprecation-policy/): alpha, beta
  y GA.
- [Android, versionado](https://developer.android.com/studio/publish/versioning): `versionCode` y `versionName`.
- [Protocol Buffers](https://protobuf.dev/programming-guides/proto3/): números de campo y compatibilidad.
- [Apache Avro](https://avro.apache.org/docs/1.12.0/specification/): resolución de esquemas.
- [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html) y [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html):
  cabeceras Deprecation y Sunset.
- [OCI descriptor](https://github.com/opencontainers/image-spec/blob/main/descriptor.md): digest de contenido.
- [SLSA](https://slsa.dev/spec/v1.1/levels): niveles de procedencia.
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final): prácticas de release seguro.
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): categorías de cambios.

[← Licencias](licencias-de-software.md) · [↑ Anexos](README.md) · [Costo y precio →](costo-planificacion-y-precio.md)
