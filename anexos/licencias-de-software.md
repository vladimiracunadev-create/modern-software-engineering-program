# Anexo · Licencias de software y activos digitales

[↑ Anexos](README.md) · [Versiones y compatibilidad →](versiones-y-compatibilidad.md)

> **Propósito.** Poder usar, crear y distribuir software con una decisión trazable sobre derechos, obligaciones y
> riesgos. Este anexo enseña un método de ingeniería; no sustituye asesoría jurídica para un contrato o jurisdicción.

## Capacidad que construye

Al terminar podrás clasificar un activo, identificar titulares y acciones previstas, leer una expresión SPDX,
distinguir licencia de modelo comercial, detectar incompatibilidades tempranas y preparar un paquete de evidencia.
El límite es deliberado: no emitirás una conclusión legal universal a partir de una etiqueta como “MIT” o “GPL”.

Resultados observables:

- elaborar un inventario por activo, versión, origen, titular y licencia;
- separar **permiso** (qué puedes hacer), **condición** (qué debes hacer) y **riesgo** (qué falta comprobar);
- reconocer qué evento —uso, modificación, distribución o red— puede activar obligaciones;
- producir `LICENSE`, `NOTICE`, atribuciones, oferta o código fuente y SBOM coherentes con el artefacto entregado.

## Escenario conductor

Una consultora prepara una aplicación de escritorio que incorpora una biblioteca Apache-2.0, otra GPL-3.0-only,
una fuente OFL-1.1, documentación CC BY 4.0, un conjunto de datos ODbL y un modelo descargado bajo términos propios.
El cliente pide “poner todo bajo nuestra licencia comercial”. El error sería contestar desde el nombre del repositorio.
Hay que conocer qué se copia, cómo se combina, qué se modifica, qué se distribuye y quién posee cada derecho.

## Mecanismo

### 1. La licencia opera sobre derechos que ya existen

El copyright nace sobre una obra protegible según la ley aplicable; una licencia concede permisos bajo condiciones.
No poseer una licencia no significa “uso libre”: normalmente significa que faltan permisos. Autoría, titularidad,
patentes y marcas son capas distintas. Un empleado, contratista o colaborador puede escribir código sin que el
proyecto haya obtenido todos los derechos necesarios; por eso importan acuerdos de contribución y contratos.

“Código abierto”, “gratis”, “visible en GitHub” y “dominio público” tampoco son sinónimos. OSI evalúa si una licencia
de software cumple la Open Source Definition; SPDX normaliza identificadores y textos, pero que una licencia aparezca
en SPDX no la convierte automáticamente en aprobada por OSI ni adecuada para tu producto.

![Mapa de seis clases de activos que convergen en un paquete de distribución con licencia, avisos, SBOM, procedencia y excepciones](figures/anexo-licencias-activos.svg)

**Cómo leer la figura.** Recorre cada activo por separado: código, documentación, datos, tipografías, hardware y
modelos pueden requerir instrumentos diferentes. La convergencia inferior muestra que el release debe conservar la
evidencia de todos, no aplicar por contagio la licencia del archivo principal.

**Dónde deja de valer.** La figura no decide titularidad, obra derivada ni aplicabilidad de una patente; esas
conclusiones dependen del texto completo, la forma de integración, el contrato y la jurisdicción.

### 2. Familias que conviene reconocer

| Familia | Ejemplos | Permiso central | Obligación o límite a revisar |
| --- | --- | --- | --- |
| permisiva | MIT, BSD-2/3-Clause, ISC | usar, modificar y redistribuir ampliamente | conservar copyright y licencia; Apache-2.0 añade licencia de patentes y `NOTICE` cuando existe |
| copyleft débil | LGPL, MPL-2.0, EPL-2.0 | combinar con otros componentes bajo condiciones | publicar modificaciones en el alcance definido por archivo o biblioteca; revisar linking y reemplazabilidad |
| copyleft fuerte | GPL-2.0/3.0 | ejecutar, estudiar, modificar y distribuir | al distribuir una obra cubierta, entregar código fuente correspondiente bajo términos compatibles |
| copyleft de red | AGPL-3.0 | libertades de GPL con disparador de interacción remota | una versión modificada usada por red debe ofrecer su fuente a quienes interactúan con ella |
| propietaria/EULA | contrato del proveedor | uso acotado por usuarios, dispositivos, territorio o plazo | copia, ingeniería inversa, auditoría, transferencia, indemnidad y terminación dependen del contrato y la ley |
| dual o comercial | GPL + licencia comercial, edición comunitaria/empresa | elegir una vía válida | no mezclar beneficios de una opción con excepciones de otra; probar qué copia y versión se adquirió |
| source-available | BSL, SSPL y términos propios | leer y a veces modificar el código | puede restringir producción, competencia, usuarios o fecha; no llamarla open source sin aprobación OSI |
| dedicación o dominio público | CC0, Unlicense, avisos jurisdiccionales | renuncia o licencia de respaldo | la eficacia de renuncia, patentes y marcas varía; conservar procedencia |

La tabla es un mapa, no una matriz automática de compatibilidad. Dos licencias permisivas pueden exigir avisos
distintos; GPL-2.0-only y Apache-2.0 plantean una combinación diferente de GPL-3.0 con Apache-2.0. “O posterior” no
equivale a “solo esta versión”. Una expresión como `GPL-2.0-only WITH Classpath-exception-2.0` incluye una excepción
que no debe eliminarse al copiar solo el identificador.

### 3. El disparador importa más que el eslogan

Usar internamente, modificar, ofrecer como servicio, entregar un contenedor, publicar una app móvil y enviar un SDK
son acciones distintas. La FAQ de GNU explica que el uso interno de copias dentro de una organización no es lo mismo
que distribuirlas a otra entidad, y que AGPL trata específicamente la interacción por red. Apache-2.0 exige, al
redistribuir, copia de la licencia, avisos de cambios y conservación de avisos pertinentes; si existe `NOTICE`, regula
cómo reproducir sus atribuciones.

![Árbol de decisión donde uso privado, modificación, distribución y servicio en red llevan a evidencias y revisiones diferentes](figures/anexo-licencias-disparadores.svg)

**Cómo leer la figura.** Empieza por la acción real. Cada rama termina en una evidencia mínima; ninguna rama autoriza
a ignorar el inventario. Distribución y acceso por red están separados porque no todas las licencias activan las
mismas condiciones.

**Dónde deja de valer.** El árbol no resuelve si una combinación constituye una obra derivada ni si una transferencia
entre empresas relacionadas es distribución; ante esa frontera se escala con hechos y asesoría competente.

### 4. Reciprocidad, compatibilidad y superficie

Copyleft no significa “no comercial”: GPL permite cobrar por distribuir software. Permisiva no significa “sin
obligaciones”: los avisos sobreviven. Una licencia comercial no significa que el código sea técnicamente cerrado:
describe permisos contractuales. La decisión correcta registra alcance —archivo, biblioteca, programa combinado,
servicio— y evento activador.

![Continuo con permisos, copyleft débil, copyleft fuerte, copyleft de red y licencia propietaria, cada uno asociado a un disparador distinto](figures/anexo-licencias-reciprocidad.svg)

**Cómo leer la figura.** Los cinco puntos no son una escala moral. Señalan superficies de obligación: avisos,
archivo/biblioteca, obra combinada, red o autorización contractual. Patentes, marcas y excepciones cruzan el eje.

**Dónde deja de valer.** Un punto no representa todas las cláusulas de una familia. MPL y LGPL, por ejemplo, no
definen el mismo límite; hay que leer el texto de la versión concreta.

### 5. Más allá del código

Creative Commons recomienda no usar sus licencias para software porque no tratan código fuente ni patentes como las
licencias especializadas; sí son frecuentes en documentación y material educativo. ODbL se diseñó para bases de
datos. OFL regula tipografías y nombres reservados. CERN OHL ofrece variantes permisiva, débil y fuertemente
recíproca para hardware. En IA hay que separar código de inferencia, arquitectura, pesos, información de datos,
dataset y resultados: la Open Source AI Definition 1.0 exige libertades y forma preferida de modificación para el
sistema, no permite inferir “open source” solo porque se descarguen pesos.

### 6. La cadena de evidencia

Un proceso robusto identifica componentes directos y transitivos, normaliza expresiones SPDX, registra excepciones,
aplica una política contextual, prepara avisos y compara el SBOM con el artefacto final. Un escáner encuentra texto o
metadatos; no determina por sí solo titularidad, compatibilidad ni obligaciones del modo de distribución.

![Cadena de cinco pasos desde inventario hasta verificación del release, con retorno cuando aparece un componente nuevo](figures/anexo-licencias-cadena-evidencia.svg)

**Cómo leer la figura.** La flecha de retorno es esencial: cada cambio de dependencia reabre el análisis. El gate no
exige “cero licencias”, sino cero obligaciones sin evidencia correspondiente.

**Dónde deja de valer.** Una cadena documental correcta no prueba que el texto de una licencia sea exigible en todas
las jurisdicciones ni detecta código copiado sin metadatos.

## Práctica guiada

1. Elige un release real y crea `licensing-inventory.csv` con: componente/activo, versión o digest, origen, titular,
   expresión SPDX o términos, acción prevista, modificación, distribución, obligación, evidencia y responsable.
2. Extrae dependencias directas y transitivas desde lockfiles y compara con el contenido del artefacto, no solo con el
   repositorio. Incluye fuentes, imágenes, datasets, firmware y modelos.
3. Clasifica cada hallazgo: **permitido con evidencia**, **requiere condición**, **requiere decisión jurídica** o
   **bloqueado por política**. No uses “compatible/incompatible” sin nombrar la combinación y la acción.
4. Construye un directorio `legal/` con textos completos, `NOTICE`, atribuciones, oferta o fuente correspondiente y
   registro de excepciones. Conserva URL y fecha de verificación.
5. Simula dos cambios: reemplazar una biblioteca y pasar de uso interno a entrega a cliente. Documenta qué filas y
   evidencias cambian.

Entorno: editor, gestor de paquetes y una herramienta SBOM compatible con el ecosistema. Criterio de éxito: otra
persona puede trazar cada archivo distribuido hasta una decisión. Limpieza: no publiques código o contratos del
cliente; conserva un fixture sintético si la evidencia es confidencial.

## Ejercicios graduados

1. **Básico.** Explica por qué `MIT OR Apache-2.0` ofrece elección y `MIT AND Apache-2.0` expresa requisitos
   simultáneos. Incluye un caso en que `WITH` cambia la decisión.
2. **Intermedio.** Compara integrar por copia, linking, proceso separado y llamada remota. Identifica qué hechos
   faltan antes de opinar sobre compatibilidad.
3. **Avanzado.** Diseña una política para un producto que distribuye cliente móvil, opera backend y entrena un modelo.
   Incluye excepciones, responsable, SLA de revisión y gate de release.

## Errores frecuentes

- **Síntoma:** “está en internet, se puede usar”. **Causa:** confundir acceso con permiso. **Solución:** obtener licencia
  y procedencia de la copia concreta.
- **Síntoma:** se añade `LICENSE` al final. **Causa:** analizar solo el proyecto propio. **Solución:** inventario por
  artefacto y dependencias transitivas desde discovery.
- **Síntoma:** “GPL prohíbe vender”. **Causa:** confundir reciprocidad con precio. **Solución:** separar cobro de
  obligaciones al distribuir.
- **Síntoma:** el SBOM declara cumplimiento. **Causa:** confundir detección con interpretación. **Solución:** revisión de
  expresiones, excepciones, acción y evidencia.

## Criterio de aceptación

El anexo se domina cuando el expediente cubre todos los activos del release; cada conclusión cita texto y versión;
las acciones previstas están explícitas; las obligaciones tienen evidencia; los casos inciertos se escalan; y un
cambio de dependencia vuelve a ejecutar el control. No se acepta una lista de nombres de licencias sin mecanismo.

## Fuentes verificadas

Verificadas el **2026-11-29**. Cada fuente respalda el uso indicado; las traducciones del anexo son explicación, no
texto legal autorizado.

- [SPDX License List](https://spdx.org/licenses/) — identificadores, textos, excepciones y URL canónica.
- [SPDX License Expressions](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/) — operadores `AND`, `OR` y `WITH`.
- [OSI License Review Process](https://opensource.org/licenses/review-process) — qué significa aprobación OSI.
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0.html) — concesiones de copyright/patentes y redistribución.
- [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html) — distribución, combinación, AGPL y uso interno desde la perspectiva de GNU.
- [Creative Commons FAQ](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software) — por qué CC desaconseja sus licencias para software.
- [Open Data Commons ODbL](https://opendatacommons.org/licenses/odbl/) — licencia específica para bases de datos.
- [SIL Open Font License](https://openfontlicense.org/) — licencia y guía oficial para tipografías.
- [CERN Open Hardware Licence v2](https://ohwr.org/cern_ohl_w_v2.txt) — variante débil; el portal enlaza las tres variantes.
- [Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition) — libertades y forma preferida de modificación en IA.
- [U.S. Copyright Office, Circular 61](https://www.copyright.gov/circs/circ61.pdf) — registro de programas en EE. UU.; no se extrapola a otras jurisdicciones.

## Límites

No existe una tabla universal de compatibilidad ni una enumeración finita de “todas” las licencias. SPDX incorpora
nuevos textos y excepciones; contratos propietarios pueden variar por cliente; copyright, patentes y distribución
dependen de jurisdicción y hechos. Este anexo ofrece una taxonomía amplia y un proceso reproducible. Una decisión con
alto impacto —copyleft en producto propietario, transferencia de IP, indemnidad, modelo o datos sensibles— requiere
revisión jurídica con el material completo.

[↑ Anexos](README.md) · [Versiones y compatibilidad →](versiones-y-compatibilidad.md)
