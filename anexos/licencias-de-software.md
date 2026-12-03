# Anexo · Licencias de software y activos digitales

[↑ Anexos](README.md) · [Versiones →](versiones-y-compatibilidad.md)

## Propósito y límites

Este anexo enseña un **método de ingeniería** para saber qué se puede hacer con cada cosa que entra en un producto,
qué hay que entregar a cambio y cómo demostrarlo en cada release. **No es asesoría jurídica.** Las licencias se
interpretan según contratos, hechos y jurisdicción; ante una duda de compatibilidad, un producto distribuido con
riesgo relevante o un contrato negociado, la decisión corresponde a una persona abogada con el expediente que aquí
aprendes a preparar. Los resúmenes no sustituyen el texto legal: cada ficha enlaza el oficial.

## Capacidad que construye

Producir, para un release concreto, un **expediente de licencias verificable**: inventario, expresión de licencia de
cada activo, acción que se realiza, obligación activada, entregable que la satisface y comprobación sobre el
artefacto publicado.

**Resultados observables:**

1. Clasificar un activo antes de elegir o aceptar su licencia.
2. Leer una expresión SPDX con `AND`, `OR`, `WITH`, `only` y `or-later`.
3. Identificar los disparadores: usar, modificar, distribuir, ofrecer por red, subcontratar.
4. Decidir sobre compatibilidad con una justificación y un criterio de escalamiento.
5. Generar LICENSE, NOTICE, oferta o paquete de fuente y SBOM coherentes con el binario.
6. Distinguir open source, source-available y propietario sin eufemismos.

**Prerrequisitos:** saber qué es una dependencia, una biblioteca y un paquete, y la diferencia entre código fuente y
binario. No se requiere formación legal.

## Glosario contextual

- **Titular:** quien tiene los derechos de autor; puede ser la persona autora o quien se los encargó o adquirió.
- **Licencia:** permiso que el titular concede bajo condiciones; no transfiere la propiedad.
- **Obra derivada:** obra basada en otra; su alcance exacto depende de la ley aplicable.
- **Distribución:** entregar copias a terceros. En GPL-3.0 se habla de *convey*.
- **Copyleft:** condición de que las versiones que se distribuyan conserven las mismas libertades.
- **Concesión de patente:** permiso para practicar patentes del contribuyente necesarias para usar su aporte.
- **Código fuente correspondiente:** lo necesario para generar, instalar y modificar el binario distribuido.
- **SBOM:** inventario de componentes de un artefacto con versiones, orígenes y licencias.
- **SPDX:** estándar que da identificadores cortos y una sintaxis de expresiones para licencias.
- **OSI:** *Open Source Initiative*, que mantiene la definición de open source y aprueba licencias.

## Escenario conductor

**Andes Lab** vende una aplicación de escritorio y una API en la nube para gestionar muestras de laboratorio. El
producto incluye: una biblioteca MIT, un cliente HTTP Apache-2.0, un motor de informes LGPL-3.0 enlazado
dinámicamente, un utilitario GPL-3.0 que se ejecuta como proceso aparte, un componente AGPL-3.0 modificado dentro
del servicio web, una tipografía OFL, iconos CC BY 4.0, un conjunto de datos ODbL y un SDK propietario de un
fabricante de balanzas. Un cliente grande pide el SBOM y garantías de cumplimiento antes de firmar.

Antes de seguir, escribe qué crees que debes entregar con el instalador y qué debes ofrecer a quien usa la API.

## Mapa conceptual

![Mapa que separa código, documentación, datos, tipografías, hardware y modelos antes de elegir licencia y los hace converger en un paquete de distribución trazable](figures/anexo-licencias-activos.svg)

**Cómo leer la figura.** Cada caja es una clase de activo con instrumentos distintos. Las flechas convergen porque
el usuario recibe **un** producto: el expediente debe cubrir todos a la vez. La conclusión es que una licencia en la
raíz del repositorio no cubre automáticamente lo que el repositorio contiene.

**Dónde deja de valer.** Marcas, secretos comerciales, datos personales y derechos de imagen no se resuelven con
estas licencias y requieren análisis aparte.

## Mecanismo: cómo funciona una licencia

Por defecto, una obra protegida tiene **todos los derechos reservados**: que un archivo sea público no autoriza a
copiarlo, modificarlo ni distribuirlo. La licencia concede permisos y fija condiciones. El análisis siempre recorre
cinco preguntas:

1. **¿Qué es el activo?** Código, documentación, datos, tipografía, diseño de hardware, modelo.
2. **¿Quién puede licenciarlo?** Titular, empleador, contratista, múltiples contribuyentes.
3. **¿Qué licencia exacta tiene esta versión?** Con su expresión SPDX y excepciones.
4. **¿Qué acción voy a realizar?** Uso interno, modificación, distribución en fuente o binario, servicio en red.
5. **¿Qué evidencia entrego?** Archivos, textos, fuente, avisos, registros.

![Árbol que parte de uso privado, modificación, distribución y servicio en red para identificar qué obligaciones se revisan en cada acción](figures/anexo-licencias-disparadores.svg)

**Cómo leer la figura.** Entra por la acción que realmente vas a ejecutar; varias pueden darse a la vez. La misma
dependencia puede no exigir nada en un prototipo interno y exigir fuente correspondiente cuando se distribuye.

**Dónde deja de valer.** El árbol simplifica: algunas licencias imponen condiciones incluso al uso (comercial,
source-available) y los contratos pueden redefinir qué cuenta como distribución.

### Taxonomía antes de las fichas

- **Permisivas:** permiten casi cualquier uso conservando avisos.
- **Copyleft débil:** la reciprocidad alcanza al archivo, módulo o biblioteca, no a todo lo que la usa.
- **Copyleft fuerte:** alcanza a la obra basada en el programa que se distribuye.
- **Copyleft de red:** además se activa cuando usuarios interactúan por red con una versión modificada.
- **Dedicaciones:** intentan renunciar a derechos, con licencia de respaldo.
- **Contenido, datos, fuentes y hardware:** instrumentos adaptados a esos activos.
- **Source-available:** se puede leer el código, pero hay restricciones incompatibles con open source.
- **Propietarias:** contrato que concede un uso limitado.

![Continuo desde licencias permisivas hasta propietarias con disparadores distintos: avisos, archivo o biblioteca, obra combinada, interacción remota y permiso contractual](figures/anexo-licencias-reciprocidad.svg)

**Cómo leer la figura.** La posición indica qué evento activa la reciprocidad, no calidad ni conveniencia. Dos
licencias en el mismo punto pueden diferir en patentes, terminación o compatibilidad.

**Dónde deja de valer.** No es un orden total: EUPL, CERN OHL o las source-available no caben limpiamente en una
sola línea.

### Open source, software libre y source-available

La **definición de open source de OSI** exige, entre otros criterios, redistribución libre, acceso al código,
permiso para obras derivadas y **no discriminar** personas, grupos ni campos de actividad. La FSF define software
libre mediante cuatro libertades. Casi siempre coinciden, pero no siempre: SPDX registra por separado la aprobación
de OSI y la consideración de la FSF. **Source-available** significa solo que el código se puede ver: una licencia
que prohíbe el uso comercial, competir u ofrecer el software como servicio **no es open source**, aunque esté en un
repositorio público.

### Expresiones SPDX: `only`, `or-later`, `AND`, `OR`, `WITH`

- `GPL-2.0-only`: exclusivamente la versión 2.
- `GPL-2.0-or-later`: la versión 2 **o cualquier posterior**, a elección de quien recibe. No es lo mismo que «sin
  versión»: la elección la declara el titular, normalmente en los encabezados.
- `MIT OR Apache-2.0`: **disyuntiva**; eliges una y cumples esa. Registra cuál elegiste.
- `MIT AND CC-BY-4.0`: **conjuntiva**; cumples todas, porque hay partes bajo cada una.
- `GPL-2.0-only WITH Classpath-exception-2.0`: la licencia más una **excepción** que añade permiso. La excepción
  solo aplica donde el titular la concedió.
- `LicenseRef-...`: texto propio no incluido en la lista; debe adjuntarse.
- Los paréntesis agrupan: `(MIT OR Apache-2.0) AND Unicode-3.0`. `WITH` liga más fuerte que `AND`, y `AND` más que
  `OR`.

Los identificadores antiguos `GPL-2.0` o `GPL-3.0+` están **obsoletos** porque no dicen con claridad si admiten
versiones posteriores. Otras excepciones frecuentes: `LLVM-exception` (junto a Apache-2.0) y
`GCC-exception-3.1`.

## Licencias permisivas

Rasgo común: permiten uso comercial, modificación, distribución en fuente o binario e integración en software
propietario; **no exigen publicar tu código**; se entregan sin garantía. Usarlas internamente o dentro de un SaaS no
activa obligaciones de distribución. Se diferencian en los avisos y, sobre todo, en patentes.

### MIT

- **Identidad y origen.** SPDX `MIT`. Nacida en el MIT; hoy es la licencia breve más extendida. OSI y FSF la
  aceptan.
- **Derechos.** Usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y vender copias.
- **Obligaciones.** Incluir el aviso de copyright y el texto de permiso en todas las copias o partes sustanciales.
  Modificar no obliga a señalar cambios.
- **Fuente y binario.** No hay deber de entregar fuente; el aviso debe acompañar **también** al binario.
- **Interno y SaaS.** Sin obligaciones adicionales mientras no se distribuyan copias; el JavaScript enviado al
  navegador sí es distribución.
- **Alcance.** No hay copyleft: linking, plugins, procesos o llamadas remotas no cambian nada.
- **Patentes, terminación y marcas.** No menciona patentes; si existe licencia implícita es discutible y depende
  de la jurisdicción. No concede marcas. No regula terminación.
- **Compatibilidad.** Compatible con GPL y con software propietario.
- **Conviene** para bibliotecas que buscan máxima adopción. **No conviene** si necesitas concesión expresa de
  patentes o que las mejoras vuelvan.
- **Error frecuente.** El instalador omite los avisos → se creyó que «MIT no pide nada» → generar un archivo de
  terceros desde el SBOM e incluirlo en el artefacto.
- **Evidencia y texto.** Copyright y texto presentes en el paquete. [Texto](https://spdx.org/licenses/MIT.html).

### BSD-2-Clause

- **Identidad y origen.** `BSD-2-Clause`, versión simplificada de la licencia de Berkeley Software Distribution.
- **Derechos.** Redistribuir y usar en fuente y binario, con o sin modificaciones.
- **Obligaciones.** La fuente conserva aviso, condiciones y descargo; el binario los **reproduce en la
  documentación u otros materiales**.
- **Fuente y binario.** Dos cláusulas, una para cada forma; ningún deber de publicar fuente.
- **Interno y SaaS.** Sin disparador.
- **Alcance.** Sin copyleft.
- **Patentes, terminación y marcas.** Sin concesión expresa ni cláusula de terminación; no concede marcas.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** donde se quiere brevedad equivalente a MIT. **No conviene** si importan las patentes.
- **Error frecuente.** Aviso solo en el repositorio → el cliente recibe el binario sin él → incluirlo en el paquete.
- **Evidencia y texto.** Bloque completo en avisos de terceros. [Texto](https://spdx.org/licenses/BSD-2-Clause.html).

### BSD-3-Clause

- **Identidad y origen.** `BSD-3-Clause`, la forma «nueva» o «modificada».
- **Derechos.** Los de BSD-2.
- **Obligaciones.** Las dos anteriores y una tercera: **no usar el nombre** del titular o contribuyentes para
  respaldar o promocionar derivados sin permiso previo escrito.
- **Fuente y binario.** Igual que BSD-2. **Interno y SaaS.** Sin disparador. **Alcance.** Sin copyleft.
- **Patentes, terminación y marcas.** Sin patentes expresas. La cláusula de no respaldo no es una licencia de marca.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** a universidades e instituciones que no quieren aparecer como avalistas. **No conviene** si buscas
  patentes expresas.
- **Error frecuente.** Un folleto dice «avalado por X» → se usó el nombre → eliminarlo o pedir permiso.
- **Evidencia y texto.** Aviso reproducido y revisión de materiales comerciales.
  [Texto](https://spdx.org/licenses/BSD-3-Clause.html).

### BSD-4-Clause (histórica)

- **Identidad y origen.** `BSD-4-Clause`, la original. La Universidad de California retiró su cláusula de
  publicidad en 1999, pero otros titulares aún la usan.
- **Derechos.** Redistribuir y usar con o sin cambios.
- **Obligaciones.** Las de BSD-3 y además **toda publicidad** que mencione el software debe incluir un
  reconocimiento específico.
- **Fuente y binario.** Avisos en ambas formas; el deber publicitario es independiente de la forma.
- **Interno y SaaS.** El material publicitario que mencione la función puede activarlo aun sin distribuir.
- **Alcance.** Sin copyleft. **Patentes y marcas.** Sin concesión.
- **Compatibilidad.** La FSF la considera libre pero **incompatible con la GPL** por el requisito añadido; OSI no la
  aprueba.
- **Conviene** casi nunca para código nuevo. **No conviene** en productos con muchas dependencias o GPL.
- **Error frecuente.** Se trata como BSD-3 por llamarse «BSD» → leer el número exacto de cláusulas.
- **Evidencia y texto.** Registro de los reconocimientos exigidos. [Texto](https://spdx.org/licenses/BSD-4-Clause.html).

### ISC

- **Identidad y origen.** `ISC`, del Internet Systems Consortium; redacción mínima, común en OpenBSD y npm.
- **Derechos.** Usar, copiar, modificar y distribuir para cualquier fin, con o sin cobro.
- **Obligaciones.** Conservar copyright y aviso de permiso en todas las copias.
- **Fuente y binario.** Aviso en ambas; sin fuente obligatoria. **Interno y SaaS.** Sin disparador.
- **Alcance.** Sin copyleft. **Patentes, terminación y marcas.** Nada expreso.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** como alternativa breve a MIT. **No conviene** si preocupan patentes.
- **Error frecuente.** El generador de paquetes deja `ISC` por defecto → se publica sin decidirlo → elegir y añadir
  archivo LICENSE con titular.
- **Evidencia y texto.** Campo `license` y archivo coincidentes. [Texto](https://spdx.org/licenses/ISC.html).

### Apache-2.0

- **Identidad y origen.** `Apache-2.0`, de la Apache Software Foundation (2004); pensada para proyectos con muchos
  contribuyentes y riesgo de patentes.
- **Derechos.** Reproducir, preparar derivados, exhibir, sublicenciar y distribuir en fuente u objeto, de forma
  perpetua, mundial, sin regalías.
- **Obligaciones.** Al redistribuir: entregar copia de la licencia; marcar los archivos modificados; conservar en la
  fuente avisos de copyright, patentes, marcas y atribución; y **propagar el contenido del archivo `NOTICE`** si
  existe.
- **Fuente y binario.** No obliga a publicar fuente; licencia y NOTICE acompañan también al binario. Puedes poner
  términos propios a tus modificaciones si cumples las condiciones.
- **Interno y SaaS.** Sin disparador por ofrecer servicio.
- **Alcance.** Sin copyleft; las obras separadas o que solo enlazan no son «obras derivadas» según su definición.
- **Patentes y terminación.** Concesión **expresa** de patentes de cada contribuyente. Si demandas alegando que la
  obra infringe tu patente, **terminan** las licencias de patente que recibiste.
- **Marcas.** No concede uso de nombres ni marcas salvo para describir el origen.
- **Compatibilidad.** Compatible con GPL-3.0; **no** con GPL-2.0-only, según FSF y Apache. Compatible con
  propietario.
- **Conviene** en plataformas y bibliotecas corporativas. **No conviene** si debe combinarse con código GPL-2.0-only.
- **Error frecuente.** Se pierde el NOTICE al empaquetar → el proceso solo copia LICENSE → verificar NOTICE en el
  artefacto.
- **Evidencia y texto.** LICENSE, NOTICE y registro de cambios. [Texto](https://www.apache.org/licenses/LICENSE-2.0).

### Zlib

- **Identidad y origen.** `Zlib`, de la biblioteca de compresión del mismo nombre.
- **Derechos.** Usar para cualquier fin, incluso comercial, alterar y redistribuir.
- **Obligaciones.** No falsear el origen; marcar claramente las versiones alteradas; no quitar el aviso **de las
  distribuciones en fuente**. El agradecimiento en productos se aprecia pero no se exige.
- **Fuente y binario.** El texto no exige incluir el aviso con binarios; conservarlo es buena práctica.
- **Interno y SaaS.** Sin disparador. **Alcance.** Sin copyleft. **Patentes y marcas.** Nada expreso.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** en bibliotecas embebidas y juegos. **No conviene** si necesitas patentes.
- **Error frecuente.** Publicar un derivado con el mismo nombre sin decir que cambió → marcar la versión.
- **Evidencia y texto.** Aviso en fuente y nota de alteración. [Texto](https://spdx.org/licenses/Zlib.html).

### Boost Software License 1.0

- **Identidad y origen.** `BSL-1.0` (atención: **no** es la Business Source License, que es `BUSL-1.1`). Creada
  para las bibliotecas Boost de C++.
- **Derechos.** Usar, reproducir, exhibir, distribuir, ejecutar, transmitir y preparar derivados.
- **Obligaciones.** Incluir copyright y licencia en las copias del software y derivados, **salvo** cuando se
  distribuyen únicamente como código objeto generado por un procesador de lenguaje.
- **Fuente y binario.** Es su rasgo distintivo: el binario puro no necesita aviso.
- **Interno y SaaS.** Sin disparador. **Alcance.** Sin copyleft. **Patentes y marcas.** Sin concesión expresa.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** en bibliotecas de cabeceras que terminan compiladas dentro de productos. **No conviene** si quieres
  atribución visible.
- **Error frecuente.** Confundir `BSL-1.0` con «BSL» comercial → usar siempre el identificador completo.
- **Evidencia y texto.** Aviso en fuentes redistribuidas. [Texto](https://www.boost.org/LICENSE_1_0.txt).

### PostgreSQL License

- **Identidad y origen.** `PostgreSQL`, de la base de datos homónima; muy próxima a MIT y BSD, aprobada por OSI.
- **Derechos.** Usar, copiar, modificar y distribuir para cualquier propósito, sin tarifa ni acuerdo escrito.
- **Obligaciones.** Que el aviso de copyright, el párrafo de permiso y los descargos aparezcan en todas las copias.
- **Fuente y binario.** Aviso en ambas. **Interno y SaaS.** Sin disparador. **Alcance.** Sin copyleft.
- **Patentes y marcas.** Sin concesión expresa; el nombre PostgreSQL tiene política de marca propia.
- **Compatibilidad.** GPL y propietario: sí.
- **Conviene** en extensiones del ecosistema para mantener coherencia. **No conviene** si necesitas patentes.
- **Error frecuente.** Nombrar un derivado comercial como si fuera oficial → revisar la política de marca.
- **Evidencia y texto.** Aviso incluido. [Texto](https://www.postgresql.org/about/licence/).

### Python Software Foundation License

- **Identidad y origen.** `PSF-2.0`; cubre CPython junto a licencias históricas anteriores (CNRI, BeOpen, CWI). La
  pila completa se identifica como `Python-2.0`, que es la aprobada por OSI.
- **Derechos.** Reproducir, analizar, probar, exhibir, derivar y distribuir.
- **Obligaciones.** Conservar el acuerdo y el copyright de la PSF; al distribuir un derivado de Python, incluir un
  **resumen de los cambios**.
- **Fuente y binario.** Avisos en ambas; sin deber de fuente. **Interno y SaaS.** Sin disparador.
- **Alcance.** Sin copyleft: tus programas en Python no quedan bajo esta licencia.
- **Patentes, terminación y marcas.** Sin concesión expresa; termina ante incumplimiento material; no concede
  marcas de la PSF.
- **Compatibilidad.** Compatible con GPL y propietario.
- **Conviene** para derivados del propio Python. **No conviene** como licencia de un proyecto nuevo: está redactada
  para Python.
- **Error frecuente.** Empaquetar un intérprete sin las licencias de sus componentes → revisar el archivo completo
  de licencias de la distribución.
- **Evidencia y texto.** Licencias de CPython y de bibliotecas incluidas.
  [Texto](https://docs.python.org/3/license.html).

## Copyleft débil

Rasgo común: si distribuyes la parte cubierta, sus modificaciones siguen bajo la misma licencia y su fuente debe
estar disponible, pero el programa que solo la usa puede tener otros términos **si respeta la frontera** que cada
licencia define: biblioteca (LGPL), archivo (MPL, CDDL) o módulo (EPL).

### LGPL-2.1

- **Identidad y origen.** `LGPL-2.1-only` o `LGPL-2.1-or-later`; GNU Lesser GPL de 1999 para bibliotecas que la FSF
  aceptaba que usaran programas no libres.
- **Derechos.** Usar, copiar, modificar y distribuir, también comercialmente.
- **Obligaciones.** Distribuir la biblioteca modificada bajo LGPL con su fuente; conservar avisos y texto; señalar
  cambios con fecha. Una aplicación que la usa puede tener términos propios si **permiten modificarla para uso
  propio e ingeniería inversa** para depurar esos cambios.
- **Fuente y binario.** Con binario hay que acompañar o ofrecer la fuente de la biblioteca. El usuario debe poder
  **sustituirla**: biblioteca compartida adecuada, u objetos de la aplicación para volver a enlazar.
- **Interno y SaaS.** Sin distribución no hay entrega obligatoria.
- **Alcance, linking y plugins.** El enlace dinámico es la vía sencilla; el estático es posible entregando lo
  necesario para reenlazar. Procesos separados y llamadas remotas normalmente no crean obra combinada.
- **Patentes, terminación y marcas.** No tiene concesión detallada como las modernas; si no puedes cumplir por una
  patente, no puedes distribuir. El incumplimiento **termina automáticamente** los derechos.
- **Avisos.** Aviso visible de que se usa la biblioteca y su licencia.
- **Compatibilidad.** Permite convertir una copia a GPL-2.0 o posterior. Apache-2.0 presenta el mismo conflicto que
  con GPL-2.0 cuando se aplica la versión 2.
- **Conviene** para bibliotecas que deben usar productos propietarios devolviendo mejoras de la propia biblioteca.
  **No conviene** donde no se puede permitir sustitución, como firmware bloqueado o ciertas tiendas.
- **Error frecuente.** Enlace estático sin objetos → no se puede reenlazar → enlazar dinámicamente o entregarlos.
- **Evidencia y texto.** Fuente exacta, instrucciones y prueba de sustitución.
  [Texto](https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html).

### LGPL-3.0

- **Identidad y origen.** `LGPL-3.0-only` / `-or-later`; se redacta como **GPL-3.0 más permisos adicionales**.
- **Derechos.** Los anteriores.
- **Obligaciones.** Para una obra combinada: avisos, copias de GPL y LGPL y, a elección, entregar el código mínimo
  correspondiente más la forma de recombinar, o usar un mecanismo de biblioteca compartida que acepte una versión
  modificada compatible.
- **Fuente y binario.** En productos de consumo se suma la **información de instalación** necesaria para ejecutar
  la versión modificada.
- **Interno y SaaS.** Sin disparador.
- **Alcance.** Igual lógica que 2.1; cabeceras con material trivial tienen reglas propias.
- **Patentes y terminación.** Hereda de GPL-3.0 la concesión expresa y la posibilidad de **rehabilitación** si se
  corrige a tiempo.
- **Marcas.** No concede.
- **Compatibilidad.** Compatible con Apache-2.0; incompatible con GPL-2.0-only.
- **Conviene** en bibliotecas que deben impedir bloqueo del dispositivo. **No conviene** en hardware que por
  regulación no admite software modificado.
- **Error frecuente.** Incluir solo el texto LGPL → falta el texto GPL que incorpora → incluir ambos.
- **Evidencia y texto.** Ambos textos, fuente y procedimiento de reemplazo probado.
  [Texto](https://www.gnu.org/licenses/lgpl-3.0.html).

### MPL-2.0

- **Identidad y origen.** `MPL-2.0`, Mozilla Public License (2012); copyleft **por archivo**.
- **Derechos.** Usar, reproducir, modificar, distribuir y sublicenciar, con uso comercial.
- **Obligaciones.** Los archivos cubiertos y sus modificaciones permanecen bajo MPL y deben estar disponibles en
  fuente; informar a quien recibe el binario cómo obtenerla.
- **Fuente y binario.** El ejecutable puede tener otra licencia si no restringe los derechos sobre la fuente
  cubierta.
- **Interno y SaaS.** Sin distribución no hay obligación de publicar.
- **Alcance.** Archivos nuevos propios, aunque llamen a los cubiertos, pueden ser propietarios (*Larger Work*).
  Copiar código MPL dentro de un archivo propio convierte ese archivo en cubierto.
- **Patentes y terminación.** Concesión expresa; termina si no se cumple, con posibilidad de restablecimiento al
  corregir (incluido un plazo de 30 días tras aviso); las reclamaciones de patente contra el software terminan
  derechos.
- **Marcas.** Excluidas.
- **Compatibilidad.** Permite distribuir la obra combinada bajo GPL-2.0+, LGPL-2.1+ o AGPL-3.0+ (*Secondary
  Licenses*), salvo que el archivo declare lo contrario (anexo B). Compatible con propietario por separación de
  archivos.
- **Conviene** cuando quieres que vuelvan las mejoras sin imponer condiciones a la aplicación. **No conviene** si
  esperas reciprocidad sobre extensiones en archivos separados.
- **Error frecuente.** Publicar el repositorio actual en vez de la fuente de la versión distribuida → etiquetar y
  conservar la fuente de cada release.
- **Evidencia y texto.** Lista de archivos cubiertos, enlace estable a fuente.
  [Texto](https://www.mozilla.org/en-US/MPL/2.0/) y [preguntas frecuentes](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).

### EPL-2.0

- **Identidad y origen.** `EPL-2.0`, Eclipse Foundation (2017); copyleft débil orientado a módulos.
- **Derechos.** Reproducir, derivar, distribuir y sublicenciar.
- **Obligaciones.** Distribuir las contribuciones y sus modificaciones bajo EPL con fuente disponible; conservar
  avisos.
- **Fuente y binario.** El binario puede llevar otra licencia compatible que informe cómo obtener la fuente y
  proteja a los contribuyentes.
- **Interno y SaaS.** Sin disparador.
- **Alcance.** Módulos separados que solo enlazan o usan interfaces no son obras derivadas según su definición.
- **Patentes y terminación.** Concesión expresa; las demandas de patente terminan derechos. Un distribuidor
  comercial asume **obligaciones de defensa e indemnidad** respecto de los contribuyentes.
- **Marcas.** No concede.
- **Compatibilidad.** Con GPL solo si el proyecto **designa expresamente** licencia secundaria (GPL-2.0-or-later,
  habitualmente con excepción Classpath).
- **Conviene** en plataformas y herramientas Java con ecosistema de complementos. **No conviene** si se integrará
  con GPL sin licencia secundaria.
- **Error frecuente.** Suponer compatibilidad GPL porque existe el mecanismo → comprobar el aviso del proyecto.
- **Evidencia y texto.** Encabezados, anexo de licencia secundaria y avisos.
  [Texto](https://www.eclipse.org/legal/epl-2.0/).

### CDDL-1.0

- **Identidad y origen.** `CDDL-1.0`, publicada por Sun a partir de MPL 1.1; presente en componentes derivados de
  OpenSolaris como ZFS.
- **Derechos.** Usar, modificar y distribuir.
- **Obligaciones.** Fuente de los archivos cubiertos y modificaciones bajo CDDL; identificar al modificador;
  conservar avisos.
- **Fuente y binario.** Binario con licencia propia posible, informando dónde está la fuente.
- **Interno y SaaS.** Sin disparador. **Alcance.** Por archivo.
- **Patentes, terminación y marcas.** Concesión expresa y terminación por demandas de patente o incumplimiento; sin
  marcas.
- **Compatibilidad.** La FSF la considera **incompatible con la GPL**; la distribución conjunta de ZFS con Linux es
  materia debatida y requiere criterio jurídico.
- **Conviene** casi solo al mantener proyectos que ya la usan. **No conviene** en ecosistemas GPL.
- **Error frecuente.** Compilar un módulo CDDL dentro de un binario GPL → mantener separación y escalar.
- **Evidencia y texto.** Fuente y registro de modificaciones. [Texto](https://spdx.org/licenses/CDDL-1.0.html).

## Copyleft fuerte y de red

Rasgo común: puedes usar y modificar libremente; al **distribuir** una obra basada en el programa debes licenciar
el conjunto cubierto bajo la misma licencia y entregar la fuente correspondiente. Se puede cobrar. La mera
agregación de programas independientes en un mismo medio no los convierte en una sola obra. Dónde termina «el
programa» en casos de linking o complementos es una cuestión de hechos y derecho: la FSF sostiene que enlazar
crea una obra combinada; los procesos separados que se comunican a distancia suelen considerarse distintos, salvo
que intercambien estructuras tan íntimas que formen un solo programa.

### GPL-2.0-only

- **Identidad y origen.** `GPL-2.0-only`, 1991; la usa el núcleo Linux (con una nota que excluye a los programas de
  usuario que usan llamadas al sistema).
- **Derechos.** Usar, copiar, modificar y distribuir, también con cobro.
- **Obligaciones.** Avisos de cambio, licencia de la obra derivada bajo GPL-2.0 y entrega de copia de la licencia;
  no añadir restricciones.
- **Fuente y binario.** El binario exige fuente completa, oferta escrita válida al menos tres años o, en
  distribución no comercial, transmitir la oferta recibida. Incluye guiones de compilación e instalación.
- **Interno y SaaS.** Uso interno y servicio en red sin entregar copias no activan la fuente.
- **Alcance.** Obra basada en el programa; ver rasgo común.
- **Patentes y terminación.** Sin concesión expresa detallada; la cláusula «libertad o muerte» impide distribuir si
  una obligación externa impide cumplir. Terminación **automática**, sin período de cura en el texto.
- **Marcas y avisos.** No concede marcas; programas interactivos muestran aviso apropiado.
- **Compatibilidad.** Incompatible con Apache-2.0, GPL-3.0-only y CDDL.
- **Conviene** para mantener coherencia con proyectos GPLv2. **No conviene** si necesitas combinar con Apache-2.0 o
  GPLv3.
- **Error frecuente.** Enlazar «la fuente del upstream» → no corresponde al binario → publicar la fuente exacta con
  parches y guiones.
- **Evidencia y texto.** Archivo de fuente por release y oferta registrada.
  [Texto](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html).

### GPL-2.0-or-later

- **Identidad.** `GPL-2.0-or-later`: mismo texto que la anterior más la autorización, declarada en los avisos, de
  usar **cualquier versión posterior**.
- **Derechos y obligaciones.** Quien recibe elige 2.0, 3.0 u otra posterior publicada por la FSF y cumple la
  elegida; las obligaciones de fuente, avisos y no añadir restricciones son las de esa versión.
- **Fuente, binario, interno y SaaS.** Según la versión elegida; en ninguna el servicio en red por sí solo activa la
  entrega.
- **Alcance y patentes.** Elegir 3.0 incorpora su concesión expresa de patentes y sus reglas de instalación.
- **Terminación y marcas.** Las de la versión ejercida.
- **Compatibilidad.** Flexible: puede combinarse con Apache-2.0 **ejerciendo la versión 3**; el resultado queda
  entonces en 3.0.
- **Conviene** a titulares que quieren adaptabilidad. **No conviene** a quien no acepta términos futuros.
- **Error frecuente.** Tratarla como `only` y descartar una dependencia válida, o lo contrario → verificar el texto
  de los encabezados, no solo el archivo COPYING.
- **Evidencia y texto.** Cita del aviso «o posterior» y versión elegida.
  [Guía de la FSF](https://www.gnu.org/licenses/identify-licenses-clearly.html).

### GPL-3.0-only

- **Identidad y origen.** `GPL-3.0-only`, 2007; responde a bloqueo de dispositivos, patentes y diferencias
  internacionales.
- **Derechos.** Usar, modificar, propagar y *conveyar*, con cobro posible.
- **Obligaciones.** Marcar modificaciones con fecha, licenciar la obra completa bajo GPL-3.0, conservar avisos y
  mostrar avisos legales en interfaces interactivas.
- **Fuente y binario.** Fuente correspondiente por las vías de la sección 6: en el medio, oferta escrita, acceso en
  red equivalente o intercambio entre pares. Para **productos de consumo**, además información de instalación.
- **Interno y SaaS.** Sin obligación de entregar por ejecutar un servicio.
- **Alcance.** Obra basada en el programa; los componentes del sistema tienen excepción definida.
- **Patentes y terminación.** Concesión expresa de patentes esenciales; reglas sobre acuerdos de patentes. Al
  incumplir se pierden derechos, que **se restablecen** si se corrige, de forma definitiva si el titular no notifica
  en 60 días, o tras corregir dentro de 30 días de la primera notificación.
- **Marcas.** Puede añadirse un término que niegue el uso de marcas.
- **Compatibilidad.** Admite Apache-2.0 y permisivas; incompatible con GPL-2.0-only. Se combina con AGPL-3.0.
- **Conviene** para aplicaciones cuya libertad debe llegar al usuario final. **No conviene** si el dispositivo debe
  impedir software modificado.
- **Error frecuente.** Distribuir en una tienda con términos que añaden restricciones → revisar condiciones antes.
- **Evidencia y texto.** Paquete de fuente, guiones, licencia y, si aplica, instrucciones de instalación.
  [Texto](https://www.gnu.org/licenses/gpl-3.0.html) y [FAQ](https://www.gnu.org/licenses/gpl-faq.html).

### GPL-3.0-or-later

- **Identidad.** `GPL-3.0-or-later`: versión 3 o cualquiera posterior.
- **Derechos y obligaciones.** Los de GPL-3.0 mientras no exista y se elija otra.
- **Fuente, binario, interno y SaaS.** Igual que `only`.
- **Alcance, patentes, terminación y marcas.** Igual que la versión ejercida.
- **Compatibilidad.** Puede incorporarse a proyectos que adopten una futura versión; sigue siendo incompatible con
  `GPL-2.0-only`.
- **Conviene** si se confía la evolución a la FSF o a un representante designado. **No conviene** si se requiere un
  texto congelado.
- **Error frecuente.** Poner solo `GPL-3.0` en metadatos → ambiguo → usar el identificador completo.
- **Evidencia y texto.** Encabezados y `SPDX-License-Identifier`. [Texto](https://spdx.org/licenses/GPL-3.0-or-later.html).

### AGPL-3.0

- **Identidad y origen.** `AGPL-3.0-only` / `-or-later`; GPL-3.0 con una sección 13 pensada para software usado a
  través de la red.
- **Derechos.** Los de GPL-3.0.
- **Obligaciones.** Las de GPL-3.0 y, **si modificas** el programa, ofrecer de forma visible a quienes interactúan
  remotamente con él la fuente correspondiente de tu versión.
- **Fuente y binario.** Igual que GPL-3.0 para copias.
- **Interno y SaaS.** El uso por usuarios remotos de una versión modificada activa la oferta, aunque nunca
  entregues un binario. Usuarios internos de una organización plantean preguntas de hechos que conviene escalar.
- **Alcance.** El de la obra basada en el programa. Un servicio independiente que solo consume su API no queda
  automáticamente cubierto, pero la integración estrecha debe analizarse.
- **Patentes, terminación y marcas.** Como GPL-3.0.
- **Compatibilidad.** Combinable con GPL-3.0 (sección 13 de ambas); incompatible con GPL-2.0-only. Muchas empresas
  la prohíben por política propia.
- **Conviene** para plataformas que quieren reciprocidad aun como servicio, o como parte de licenciamiento dual.
  **No conviene** en bibliotecas que buscan adopción en productos cerrados.
- **Error frecuente.** «No distribuimos, no aplica» → hay versión modificada en red → enlace «Código fuente» con la
  versión desplegada.
- **Evidencia y texto.** Endpoint o enlace que sirve la fuente del *commit* desplegado.
  [Texto](https://www.gnu.org/licenses/agpl-3.0.html).

### EUPL-1.2

- **Identidad y origen.** `EUPL-1.2`, European Union Public Licence de la Comisión Europea; disponible en las
  lenguas oficiales con el mismo valor.
- **Derechos.** Usar, reproducir, modificar, comunicar y distribuir; también comercialmente.
- **Obligaciones.** Conservar avisos, indicar modificaciones, distribuir derivados bajo EUPL y facilitar fuente.
- **Fuente y binario.** La fuente debe estar disponible mientras se distribuya o comunique la obra.
- **Interno y SaaS.** Su noción de distribución o comunicación incluye **dar acceso a funcionalidades esenciales**
  a terceros, por lo que el servicio en línea puede activar la obligación.
- **Alcance.** Copyleft sobre obras derivadas según la ley aplicable; la Comisión sostiene una lectura que no
  contagia por mero enlace de interoperabilidad.
- **Patentes, terminación y marcas.** Concesión de patentes en la medida necesaria; termina automáticamente al
  incumplir; no concede marcas.
- **Compatibilidad.** Su apéndice lista licencias compatibles (entre ellas GPL-2.0 y 3.0, AGPL-3.0, MPL-2.0, EPL,
  LGPL); la obra combinada puede distribuirse bajo la compatible.
- **Conviene** a administraciones públicas europeas. **No conviene** si el equipo no puede analizar ley aplicable y
  foro que la licencia determina.
- **Error frecuente.** Leerla como «GPL europea» idéntica → su compatibilidad y disparadores difieren.
- **Evidencia y texto.** Aviso, fuente accesible y análisis de compatibilidad.
  [Texto y recursos](https://interoperable-europe.ec.europa.eu/collection/eupl).

## Dominio público y dedicaciones

**Dominio público real** es el estado en que no existen derechos patrimoniales vigentes, por vencimiento del plazo o
porque la ley no protege ese material. Depende del país: una obra libre en uno puede estar protegida en otro, y los
**derechos morales** en muchos países no se pueden renunciar. Por eso «lo declaro de dominio público» en un README
es frágil y existen instrumentos con licencia de respaldo.

### CC0-1.0

- **Identidad y origen.** `CC0-1.0`, de Creative Commons, para renunciar a derechos en la máxima medida posible.
- **Derechos.** Renuncia a copyright y derechos conexos; si la renuncia no es válida, licencia incondicional.
- **Obligaciones.** Ninguna de atribución ni de avisos.
- **Fuente y binario, interno y SaaS.** Sin condiciones. **Alcance.** Sin copyleft.
- **Patentes, terminación y marcas.** **Declara que no licencia patentes ni marcas.**
- **Compatibilidad.** Compatible con GPL y propietario. No está aprobada por OSI (la cuestión de patentes fue
  central); la FSF la acepta para obras funcionales, y Creative Commons la considera apta para datos.
- **Conviene** para datos, metadatos y fragmentos de ejemplo. **No conviene** para código con riesgo de patentes o
  políticas que exijan licencia OSI.
- **Error frecuente.** Dedicar material ajeno → no tienes derechos que renunciar → verificar titularidad.
- **Evidencia y texto.** Declaración del titular y procedencia.
  [Texto legal](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en).

### Unlicense

- **Identidad y origen.** `Unlicense`, dedicación breve de origen comunitario, aprobada por OSI.
- **Derechos.** Dedica al dominio público y añade permiso amplio para copiar, modificar, vender y distribuir.
- **Obligaciones.** Ninguna.
- **Fuente, binario, interno y SaaS.** Libre. **Alcance.** Sin copyleft.
- **Patentes y marcas.** Sin concesión expresa de patentes ni marcas.
- **Compatibilidad.** GPL y propietario: sí; su redacción genera dudas en jurisdicciones que no admiten renuncia y
  algunas organizaciones no la aceptan.
- **Conviene** en ejemplos triviales. **No conviene** en productos corporativos o con múltiples contribuyentes.
- **Error frecuente.** Aceptar contribuciones sin que cada autor dedique la suya → pedir declaración explícita.
- **Evidencia y texto.** Archivo y declaraciones. [Texto](https://unlicense.org/).

## Contenido, documentación y medios: Creative Commons

Las seis licencias 4.0 comparten: atribución (autoría, título si se indicó, enlace a licencia, indicación de
cambios), prohibición de añadir restricciones legales o tecnológicas, **ninguna licencia de patentes ni marcas** y
terminación automática con restablecimiento si se corrige dentro de 30 días desde el descubrimiento. Creative
Commons **no recomienda usarlas para software**: no hablan de código fuente ni objeto, no tratan patentes y no son
compatibles en general con las licencias de software. Excepción documentada: BY-SA 4.0 puede relicenciarse en un
sentido hacia GPL-3.0.

### CC BY 4.0

- **Identidad.** `CC-BY-4.0`. **Derechos.** Compartir y adaptar para cualquier fin, incluso comercial.
- **Obligaciones.** Atribuir e indicar cambios; al redistribuir sin cambios, igual atribución.
- **Interno y SaaS.** Las obligaciones nacen al **compartir** públicamente; mostrar en un servicio comparte.
- **Alcance.** Sin reciprocidad: tu adaptación puede tener otros términos que no impidan cumplir BY.
- **Conviene** en documentación, cursos e iconos. **No conviene** en código.
- **Error frecuente.** Atribución solo en el repositorio → el usuario de la app no la ve → pantalla de créditos.
- **Evidencia y texto.** Registro título–autor–fuente–licencia–cambios.
  [Texto](https://creativecommons.org/licenses/by/4.0/legalcode.en).

### CC BY-SA 4.0

- **Identidad.** `CC-BY-SA-4.0`. **Derechos.** Compartir y adaptar, también comercialmente.
- **Obligaciones.** BY más **compartir igual**: la adaptación se publica bajo BY-SA o compatible.
- **Alcance.** La reciprocidad recae en la obra adaptada, no en una colección que la incluye sin adaptarla.
- **Compatibilidad.** Un sentido hacia GPL-3.0; incompatible con las variantes NC y ND.
- **Conviene** en conocimiento colaborativo. **No conviene** si el material se fusionará en manuales cerrados.
- **Error frecuente.** Traducir y publicar «todos los derechos reservados» → la traducción es adaptación.
- **Evidencia y texto.** Aviso en la adaptación.
  [Texto](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en).

### CC BY-ND 4.0

- **Identidad.** `CC-BY-ND-4.0`. **Derechos.** Compartir íntegro, también comercialmente.
- **Obligaciones.** Atribuir; **no se pueden compartir adaptaciones** (producirlas para uso propio sí lo permite el
  texto 4.0).
- **Alcance.** Cambios de formato no crean por sí solos una adaptación.
- **Conviene** a declaraciones y normas que no deben alterarse. **No conviene** en material educativo que se
  traduce o adapta; no es licencia abierta en el sentido de obras libres.
- **Error frecuente.** Publicar una traducción → pedir permiso.
- **Evidencia y texto.** Copia íntegra con atribución.
  [Texto](https://creativecommons.org/licenses/by-nd/4.0/legalcode.en).

### CC BY-NC 4.0

- **Identidad.** `CC-BY-NC-4.0`. **Derechos.** Compartir y adaptar solo con fines **no comerciales**, definidos como
  no dirigidos principalmente a ventaja comercial o compensación monetaria.
- **Obligaciones.** BY. **Alcance.** La restricción depende del uso, no de la naturaleza de quien usa: una entidad
  sin fines de lucro puede hacer uso comercial.
- **Conviene** si quieres vender licencias comerciales aparte. **No conviene** en recursos que deban integrarse en
  software libre o productos: no es abierta.
- **Error frecuente.** Usar un icono NC en una app de pago «porque es solo decoración» → reemplazar o licenciar.
- **Evidencia y texto.** Justificación del uso o permiso.
  [Texto](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en).

### CC BY-NC-SA 4.0

- **Identidad.** `CC-BY-NC-SA-4.0`. **Derechos.** Compartir y adaptar sin fin comercial.
- **Obligaciones.** BY y adaptaciones bajo la misma licencia o compatible NC-SA.
- **Alcance.** Combina las dos restricciones; incompatible con BY-SA.
- **Conviene** en materiales docentes que no quieres comercializados por terceros. **No conviene** si otros
  proyectos abiertos deben reutilizarlos.
- **Error frecuente.** Mezclar con contenido BY-SA en una sola obra → no hay licencia que satisfaga ambos.
- **Evidencia y texto.** Matriz de procedencia.
  [Texto](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en).

### CC BY-NC-ND 4.0

- **Identidad.** `CC-BY-NC-ND-4.0`, la más restrictiva de las seis.
- **Derechos.** Compartir íntegro sin fin comercial. **Obligaciones.** Atribuir; no compartir adaptaciones.
- **Alcance.** No hay copyleft porque no hay adaptaciones compartibles.
- **Conviene** para difundir una obra sin cesión de explotación. **No conviene** en cualquier colaboración.
- **Error frecuente.** Llamarla «abierta» → describirla como de acceso gratuito con restricciones.
- **Evidencia y texto.** Registro de permisos adicionales.
  [Texto](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en).

## Datos, tipografías y hardware

### ODbL 1.0

- **Identidad y origen.** `ODbL-1.0`, Open Data Commons; la usa OpenStreetMap.
- **Derechos.** Compartir, crear y adaptar bases de datos, con fin comercial posible.
- **Obligaciones.** Atribuir; las **bases derivadas** que se usen públicamente se ofrecen bajo ODbL; mantener una
  versión sin medidas técnicas restrictivas. Una *obra producida* (un mapa, un informe) requiere aviso de la base.
- **Alcance.** Cubre la base como tal; los contenidos individuales pueden tener otros derechos.
- **Interno y SaaS.** El uso interno no obliga a publicar; mostrar resultados al público puede hacerlo.
- **Patentes y marcas.** No concede. **Compatibilidad.** Mezclarla con datos de términos incompatibles impide
  publicar la base combinada.
- **Conviene** cuando quieres que las mejoras de los datos vuelvan. **No conviene** si debes combinarlos con datos
  confidenciales en una sola base pública.
- **Error frecuente.** Unir tablas sin registrar origen → separar colecciones independientes y documentar.
- **Evidencia y texto.** Linaje y decisión derivada/colectiva/obra producida.
  [Texto](https://opendatacommons.org/licenses/odbl/1-0/).

### PDDL 1.0

- **Identidad.** `PDDL-1.0`, *Public Domain Dedication and License* para datos.
- **Derechos.** Renuncia y licencia de respaldo sin condiciones. **Obligaciones.** Ninguna.
- **Alcance.** Derechos sobre la base; no resuelve privacidad, marcas, patentes ni derechos sobre contenidos ajenos.
- **Conviene** en datos de referencia propios. **No conviene** con datos personales o de terceros.
- **Error frecuente.** Publicar datos «libres» que identifican personas → la licencia no autoriza tratarlos.
- **Evidencia y texto.** Titularidad y evaluación de privacidad.
  [Texto](https://opendatacommons.org/licenses/pddl/1-0/).

### SIL Open Font License 1.1

- **Identidad y origen.** `OFL-1.1`, de SIL International, para tipografías.
- **Derechos.** Usar, estudiar, modificar, incrustar y redistribuir; empaquetar y vender **junto con software**.
- **Obligaciones.** No vender la fuente **por sí sola**; incluir copyright y licencia; los derivados siguen en OFL y
  no usan los **nombres reservados** sin permiso.
- **Alcance.** Los documentos creados con la fuente no quedan bajo OFL.
- **SaaS.** Servir la fuente web es distribuirla; conserva la información de licencia.
- **Patentes y marcas.** Sin concesión. **Compatibilidad.** Convive con software propietario como recurso separado.
- **Conviene** para familias tipográficas abiertas. **No conviene** para código.
- **Error frecuente.** Recortar (*subset*) y conservar un nombre reservado → renombrar o confirmar el permiso.
- **Evidencia y texto.** Archivo OFL junto a cada fuente.
  [Texto](https://openfontlicense.org/open-font-license-official-text/) y [FAQ](https://openfontlicense.org/ofl-faq/).

### CERN-OHL-P-2.0

- **Identidad y origen.** `CERN-OHL-P-2.0`, variante **permisiva** de la licencia de hardware abierto del CERN.
- **Derechos.** Usar, copiar, modificar y distribuir la documentación de diseño; fabricar y distribuir productos.
- **Obligaciones.** Conservar avisos y señalar cambios; sin deber de publicar derivados.
- **Alcance.** Sin reciprocidad. **Patentes.** Concesión expresa con terminación defensiva.
- **Marcas.** No concede. **Conviene** para adopción máxima del diseño. **No conviene** si esperas mejoras de vuelta.
- **Error frecuente.** Suponer que cubre el firmware → licenciarlo aparte.
- **Evidencia y texto.** Avisos en diseños y, si procede, en el producto.
  [Texto](https://spdx.org/licenses/CERN-OHL-P-2.0.html).

### CERN-OHL-W-2.0

- **Identidad.** `CERN-OHL-W-2.0`, variante **débilmente recíproca**.
- **Derechos.** Los anteriores.
- **Obligaciones.** Publicar la fuente completa de las partes cubiertas y modificaciones; indicar dónde obtenerla
  (*Source Location*, que debe esperarse accesible al menos tres años).
- **Alcance.** No se extiende a partes externas que se conectan por interfaces ni a componentes disponibles de forma
  general, según sus definiciones.
- **Patentes.** Expresas. **Conviene** para un bloque o módulo integrable en diseños propietarios. **No conviene**
  si quieres abrir el sistema completo.
- **Error frecuente.** Entregar PDF en lugar de los archivos editables → entregar la forma preferida para modificar.
- **Evidencia y texto.** Fuente completa y ubicación. [Texto](https://spdx.org/licenses/CERN-OHL-W-2.0.html).

### CERN-OHL-S-2.0

- **Identidad.** `CERN-OHL-S-2.0`, variante **fuertemente recíproca**.
- **Derechos.** Los anteriores, con fabricación y venta.
- **Obligaciones.** Los diseños derivados completos se ofrecen bajo la misma licencia; quien recibe un producto debe
  poder obtener la fuente completa.
- **Alcance.** Abarca el diseño en que se integra, con excepciones para componentes disponibles definidos.
- **Patentes y terminación.** Expresas. **Conviene** para impedir derivados cerrados de hardware. **No conviene**
  para núcleos que se integrarán en chips propietarios.
- **Error frecuente.** Integrar un bloque S sin saberlo → inventariar licencias de cada bloque de diseño.
- **Evidencia y texto.** Árbol de diseño con licencias y Source Location.
  [Proyecto CERN OHL](https://cern-ohl.web.cern.ch/).

## Source-available: se ve el código, no es open source

Todas las siguientes restringen campos de uso o actividades. Ninguna debe describirse como open source mientras la
restricción esté vigente.

### Business Source License 1.1

- **Identidad y origen.** `BUSL-1.1`, creada por MariaDB.
- **Derechos.** Copiar, modificar, derivar, redistribuir y uso **no productivo**; el titular puede añadir una
  *Additional Use Grant* que permita cierta producción.
- **Obligaciones.** Mostrar la licencia y sus parámetros; quien necesite uso fuera del permiso compra una licencia
  o deja de usar.
- **Conversión.** En la *Change Date*, o al cuarto aniversario de la primera publicación de esa versión, lo que ocurra
  antes, pasa a la *Change License*, compatible con GPL-2.0 o posterior.
- **Interno y SaaS.** El uso interno **en producción** puede requerir licencia; depende de la concesión adicional.
- **Alcance, patentes, terminación y marcas.** Se aplica por versión; incumplir termina los derechos; no concede
  marcas.
- **Compatibilidad.** No combinable como open source con GPL antes del cambio. Comercial: según parámetros.
- **Conviene** a quien vende el producto y acepta liberarlo después. **No conviene** si se busca adopción como
  dependencia.
- **Error frecuente.** Asumir que todas las BUSL permiten lo mismo → leer los parámetros de cada proyecto.
- **Evidencia y texto.** Parámetros archivados por versión. [Texto](https://mariadb.com/bsl11/).

### Server Side Public License 1

- **Identidad y origen.** `SSPL-1.0`, publicada por MongoDB en 2018 a partir de AGPL-3.0.
- **Derechos.** Parecidos a GPL para usar y modificar.
- **Obligaciones.** Si ofreces la funcionalidad **como servicio** a terceros, debes publicar bajo SSPL el código de
  **toda la infraestructura del servicio** (gestión, interfaces, monitoreo, respaldo, alojamiento).
- **Interno.** El uso interno no activa esa cláusula.
- **Alcance, patentes y marcas.** Base GPL-3.0 con concesión de patentes; no marcas.
- **Compatibilidad.** No aprobada por OSI; incompatible en la práctica con proveedores de servicio.
- **Conviene** a titulares que quieren impedir la oferta administrada por terceros. **No conviene** si usuarios o
  distribuciones exigen open source.
- **Error frecuente.** Tratarla como AGPL → su obligación es mucho más amplia.
- **Evidencia y texto.** Análisis de si hay servicio a terceros.
  [Texto](https://www.mongodb.com/legal/licensing/server-side-public-license).

### Elastic License 2.0

- **Identidad.** `Elastic-2.0`.
- **Derechos.** Usar, copiar, distribuir, poner a disposición y derivar.
- **Límites.** No ofrecerlo a terceros como servicio alojado o administrado con un conjunto sustancial de
  funciones; no eludir claves de licencia; no quitar avisos.
- **Obligaciones.** Entregar los términos a quien reciba copias y marcar modificaciones.
- **Patentes, terminación y marcas.** Licencia de patentes con terminación si demandas; incumplir termina, con
  posibilidad de cura; sin marcas.
- **Conviene** a productos que permiten autoalojar pero no revender como servicio. **No conviene** como base de un
  servicio administrado.
- **Error frecuente.** Ofrecer un panel multiempresa sobre el producto → analizar si es servicio sustancial.
- **Evidencia y texto.** Diagrama de oferta. [Texto](https://www.elastic.co/licensing/elastic-license).

### Commons Clause

- **Identidad.** No es una licencia ni tiene identificador SPDX propio de licencia: es una **condición añadida** a
  otra (por ejemplo Apache-2.0) que retira el derecho de **vender** el software.
- **Derechos.** Los de la licencia base menos la venta, definida de forma amplia para incluir servicios cuyo valor
  derive del software.
- **Obligaciones.** Las de la base más respetar la prohibición. **Alcance.** El que defina el titular.
- **Compatibilidad.** El resultado **no es open source** aunque la base lo fuera, e introduce una restricción
  incompatible con GPL.
- **Conviene** raramente; una licencia redactada como conjunto es más clara. **No conviene** si hay contribuyentes
  externos.
- **Error frecuente.** Etiquetar el paquete como `Apache-2.0` → declarar un `LicenseRef` con la condición.
- **Evidencia y texto.** Texto completo adjunto. [Texto](https://commonsclause.com/).

### PolyForm

- **Identidad.** Familia de licencias modulares; en SPDX figuran `PolyForm-Noncommercial-1.0.0` y
  `PolyForm-Small-Business-1.0.0`.
- **Derechos.** Usar y modificar **solo para los propósitos permitidos**: no comercial en la primera; empresas
  pequeñas en la segunda (menos de 100 personas entre empleados y contratistas y menos de 1.000.000 USD de 2019 de
  ingresos del año fiscal anterior, ajustados por inflación).
- **Obligaciones.** Entregar términos y avisos a quien reciba copias.
- **Patentes y terminación.** Licencia de patentes limitada al propósito; terminan ante reclamaciones o
  incumplimiento sin cura.
- **Interno y SaaS.** Lo decisivo es el propósito y quién usa, no la distribución.
- **Compatibilidad.** No open source; no mezclar en obras copyleft.
- **Conviene** para gratuidad selectiva con textos estandarizados. **No conviene** en bibliotecas.
- **Error frecuente.** La empresa crece y supera el umbral → monitorizar la condición y contratar a tiempo.
- **Evidencia y texto.** Constancia anual del cumplimiento del umbral.
  [Small Business](https://spdx.org/licenses/PolyForm-Small-Business-1.0.0.html) y
  [Noncommercial](https://spdx.org/licenses/PolyForm-Noncommercial-1.0.0.html).

### Fair Source y Functional Source License

- **Identidad.** *Fair Source* es una categoría promovida para licencias que publican el código con restricciones
  mínimas y **liberación diferida**. La **Functional Source License** (FSL) es un ejemplo.
- **Derechos.** Usar, copiar, modificar y redistribuir para cualquier fin salvo el **uso competidor** definido.
- **Conversión.** A los dos años cada versión pasa a Apache-2.0 o MIT, según la variante.
- **Obligaciones.** Conservar términos y avisos. **Patentes.** Revisar el texto de la variante.
- **Interno y SaaS.** Permitido mientras no compita según la definición.
- **Compatibilidad.** No es open source antes de convertirse.
- **Conviene** a empresas SaaS que quieren transparencia sin que un competidor revenda. **No conviene** si el cliente
  exige open source hoy.
- **Error frecuente.** No registrar la fecha de cada versión → no se sabe qué ya se liberó.
- **Evidencia y texto.** Fecha por versión. [FSL](https://fsl.software/) y [Fair Source](https://fair.io/).

## Licencias propietarias y modelos comerciales

Aquí no hay un texto estándar: manda el **contrato**. Para cada uno pregunta: qué se licencia, a quién, para cuántos,
dónde, por cuánto tiempo, qué se prohíbe, qué pasa al terminar y qué evidencia permite una auditoría.

### Instrumentos y términos

- **EULA** (*End User License Agreement*). Contrato de uso con la persona usuaria final. Fija alcance,
  prohibiciones, garantías y limitación de responsabilidad. *Límite:* la ley de consumo puede anular cláusulas.
  *Evidencia:* versión aceptada, fecha y forma de aceptación.
- **Licencia perpetua.** Derecho a usar **una versión** sin plazo; actualizaciones y soporte suelen contratarse
  aparte. *Error:* creer que incluye versiones futuras.
- **Suscripción.** Derecho mientras se paga; al terminar hay que cesar el uso y recuperar datos. *Decide:* plazo de
  exportación y período de gracia.
- **SaaS (términos de servicio).** No entrega copia: concede acceso. Regula disponibilidad, datos, subprocesadores,
  suspensión, cambios y salida. *Evidencia:* acuerdo de tratamiento de datos y nivel de servicio.
- **SDK.** Kit para construir sobre una plataforma; suele limitar a qué destino compilar y qué puede redistribuirse.
- **Redistribución de runtime.** Permiso para incluir componentes de ejecución en tu instalador; normalmente existe
  una **lista de archivos redistribuibles**. *Error:* copiar bibliotecas de desarrollo no incluidas en ella.
- **OEM.** Un fabricante integra y distribuye el software dentro de su producto, con soporte y marca pactados.
- **Freeware.** Gratis pero propietario. Gratis no autoriza redistribuir ni usar comercialmente.
- **Shareware.** Distribución para probar con pago posterior.
- **Trial.** Evaluación con límite de tiempo o función; define qué pasa con los datos al vencer.
- **Freemium.** Nivel gratuito permanente más niveles de pago; es un modelo comercial, no una licencia.

### Métricas de licenciamiento

- **Por usuario nominal:** cada persona identificada; define si se puede reasignar.
- **Por usuario concurrente:** máximo simultáneo; exige medición fiable.
- **Por dispositivo:** cada equipo; las máquinas virtuales requieren regla expresa.
- **Por núcleo o procesador:** según capacidad; la virtualización y la nube cambian el conteo.
- **Por servidor o instancia:** por instalación; define qué es un entorno de respaldo o de pruebas.

*Error común a todas:* escalar infraestructura y quedar fuera de la licencia → el inventario de despliegue debe
alimentar el conteo y alertar.

### Titularidad, contribuciones y estrategias

- **Cesión de copyright.** Transfiere la titularidad; en muchos países exige forma escrita y no alcanza derechos
  morales.
- **CLA** (*Contributor License Agreement*). El contribuyente conserva su titularidad y concede una licencia amplia
  al proyecto, a menudo con facultad de relicenciar. *Alternativa:* **DCO**, declaración de origen por *commit* que
  no concede facultades extra.
- **Dual licensing.** El titular ofrece la misma obra bajo dos licencias, típicamente copyleft o comercial. Requiere
  poder sobre **todas** las contribuciones.
- **Open core.** Núcleo abierto y funciones comerciales separadas. *Decide* la frontera y publícala.
- **Licenciamiento comercial alternativo.** Venta de excepciones a quien no puede cumplir la licencia abierta.
- **Trabajo por encargo.** Pagar un desarrollo no transfiere automáticamente los derechos: el contrato debe decir
  quién es titular, qué se licencia y qué componentes previos quedan fuera.

## Compatibilidad: método y casos

Compatibilidad significa que existe una forma de distribuir la obra combinada cumpliendo **todas** las licencias a
la vez. Es direccional: código MIT puede entrar en un proyecto GPL; código GPL no puede entrar en un proyecto que
se distribuya como MIT.

Método: (1) identifica expresiones exactas; (2) describe la **forma de combinación** (copia de código, enlace
estático, dinámico, complemento, proceso, red); (3) determina la acción (interno, binario, servicio); (4) consulta
la guía del autor de la licencia; (5) si queda duda material, escala con diagrama y archivos.

| De ↓ hacia proyecto → | Propietario | Apache-2.0 | GPL-2.0-only | GPL-3.0 |
|---|---|---|---|---|
| MIT / BSD-2 / BSD-3 / ISC | Sí, con avisos | Sí, con avisos | Sí | Sí |
| Apache-2.0 | Sí, con NOTICE | Sí | No | Sí |
| MPL-2.0 | Sí, por archivo | Sí, por archivo | Sí, salvo exclusión | Sí, salvo exclusión |
| LGPL-3.0 | Solo con sus condiciones | Analizar combinación | No | Sí |
| GPL-2.0-only | No como obra única | No | Sí | No |
| GPL-3.0 | No como obra única | No (resulta GPL) | No | Sí |

![Grafo dirigido en que el código permisivo puede entrar en Apache, MPL, LGPL y GPL, Apache entra en GPL tres pero no en GPL dos only, y nada fluye desde GPL hacia licencias permisivas](figures/anexo-licencias-compatibilidad.svg)

**Cómo leer la figura.** Una flecha significa «este código puede incorporarse a una obra distribuida bajo aquella
licencia, cumpliendo ambas». Las flechas apuntan hacia más reciprocidad y no se recorren al revés. La línea marcada
como imposible es el caso 4 de más abajo.

**Dónde deja de valer.** No incluye excepciones, declaraciones «or-later», licencias secundarias excluidas ni
separaciones por proceso; cualquiera de ellas puede cambiar la respuesta.

La tabla resume el caso de **incorporar** código en una obra que se distribuye; no responde por procesos separados
ni por servicios.

### Caso 1: el utilitario GPL como proceso

Andes Lab invoca un convertidor GPL-3.0 por línea de comandos intercambiando archivos. Si son programas
independientes y la distribución es mera agregación, la aplicación no queda bajo GPL; **sí** debe cumplir GPL para el
convertidor que entrega: licencia, fuente correspondiente y avisos. Si la aplicación dependiera de estructuras
internas o se modificara para formar una sola pieza, la conclusión cambiaría. *Evidencia:* diagrama, contrato de
interfaz y paquete de fuente.

### Caso 2: AGPL modificado en el servicio

El componente fue modificado y los clientes interactúan por la API. Se activa la oferta de fuente de esa versión.
Opciones: ofrecerla; revertir la modificación (seguir cumpliendo para las copias); obtener licencia comercial; o
reemplazar. *No es opción* ocultarlo.

### Caso 3: LGPL enlazado dinámicamente

Se entregan textos GPL y LGPL, aviso, fuente de la biblioteca y se prueba que el usuario puede sustituir la
biblioteca. El instalador no debe firmar de modo que impida ejecutar la reemplazada.

### Caso 4: Apache-2.0 junto a GPL-2.0-only

No hay forma de satisfacer ambas en una obra única. Soluciones: otra dependencia, que el titular GPL permita
«o posterior», excepción concedida o separación real.

## Del inventario al release

![Flujo desde inventario y clasificación hasta evaluación, empaquetado y verificación del artefacto, con retorno al inventario ante cada cambio de dependencia](figures/anexo-licencias-cadena-evidencia.svg)

**Cómo leer la figura.** Es un ciclo: cada dependencia nueva reabre el inventario. La conclusión es que el
cumplimiento se prueba **sobre el artefacto que se entrega**, no sobre el repositorio.

**Dónde deja de valer.** Las herramientas detectan manifiestos y encabezados, pero no código copiado sin aviso,
activos incrustados ni excepciones contractuales.

### Incorporar una dependencia

1. Registra nombre, versión, origen y hash.
2. Obtén la expresión SPDX del paquete **y revisa sus archivos**; los metadatos pueden mentir.
3. Revisa dependencias transitivas.
4. Compara con la política (permitida, requiere revisión, prohibida).
5. Registra la forma de combinación y la acción.
6. Anota las obligaciones y quién las cumplirá.

### SBOM, LICENSE y NOTICE

Un **SBOM** en formato SPDX o CycloneDX enumera componentes; no prueba cumplimiento. **LICENSE** dice cómo se
licencia tu obra. Un archivo de **avisos de terceros** reúne textos y copyrights. **NOTICE** es el mecanismo de
Apache para atribuciones que deben propagarse; no añade condiciones. Genera los tres desde la misma fuente y
verifica que describen el binario final.

### Revisión de un release

- El SBOM se genera **del artefacto**, no solo del árbol fuente.
- Cada componente tiene licencia concluida (sin «NOASSERTION» sin justificar).
- Los textos exigidos están dentro del instalador, contenedor o aplicación.
- La fuente correspondiente está archivada y accesible por el plazo debido.
- La oferta de fuente en red apunta a la versión desplegada.
- Las excepciones aprobadas tienen dueño y fecha de revisión.

## Decisiones y trade-offs: cómo licenciar lo propio

| Si tu prioridad es… | Considera | A cambio de… |
|---|---|---|
| Máxima adopción | MIT o BSD | Sin patentes expresas ni retorno de mejoras |
| Adopción con patentes | Apache-2.0 | Fricción con GPL-2.0-only |
| Que vuelvan mejoras de la biblioteca | MPL-2.0 o LGPL | Cumplimiento más exigente para quien integra |
| Que los derivados distribuidos sigan libres | GPL-3.0 | Exclusión de productos cerrados |
| Reciprocidad también como servicio | AGPL-3.0 | Prohibición interna en muchas empresas |
| Controlar la explotación comercial | Comercial o source-available | No ser open source |

Antes de elegir confirma titularidad, contribuciones existentes y dependencias. **Cambiar de licencia** exige permiso
de los titulares; las versiones ya publicadas conservan la que tenían.

## Ejemplos y contraejemplos

- **Correcto:** `SPDX-License-Identifier: MIT OR Apache-2.0` con ambos textos y la elección del consumidor anotada.
- **Contraejemplo:** «Licencia: open source» sin identificar cuál.
- **Correcto:** contenedor con textos de todos los paquetes del sistema operativo base y de la aplicación.
- **Contraejemplo:** declarar solo las dependencias del lenguaje y olvidar la imagen base.
- **Contraejemplo:** copiar un fragmento de un foro o de un asistente de IA sin comprobar origen y términos.

## Práctica guiada: expediente de Andes Lab

**1. Inventario mínimo.** Crea un archivo `inventario.csv`:

```csv
componente,version,expresion,forma,accion,modificado
http-cliente,4.2.0,Apache-2.0,enlace,binario,no
informes,2.1.1,LGPL-3.0-only,dinamico,binario,no
convertidor,1.9.0,GPL-3.0-or-later,proceso,binario,no
visor-web,0.8.3,AGPL-3.0-only,dentro,servicio,si
iconos,3.0,CC-BY-4.0,recurso,binario,si
```

**2. Deriva las obligaciones** con un guion reproducible:

```python
import csv

REGLAS = {
    "Apache-2.0": {"binario": ["texto", "NOTICE", "marcar cambios si los hay"]},
    "LGPL-3.0-only": {"binario": ["textos GPL y LGPL", "fuente biblioteca", "permitir sustitucion"]},
    "GPL-3.0-or-later": {"binario": ["texto", "fuente correspondiente"]},
    "AGPL-3.0-only": {"servicio": ["ofrecer fuente a usuarios en red si se modifico"]},
    "CC-BY-4.0": {"binario": ["atribucion", "indicar cambios"]},
}

with open("inventario.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        pasos = REGLAS.get(fila["expresion"], {}).get(fila["accion"])
        print(fila["componente"], "->", "; ".join(pasos) if pasos else "REVISION MANUAL")
```

El guion **no decide**: prepara la lista y marca lo que no conoce.

**3. Resuelve cada caso** (proceso, AGPL, LGPL, SDK propietario) con diagrama.
**4. Construye el paquete:** `LICENSE`, `THIRD-PARTY-NOTICES`, `source/`, SBOM.
**5. Verifica sobre el instalador:** instala en limpio y comprueba que cada obligación se puede señalar.
**6. Registra excepciones** y quién las aprobó.

## Artefactos que debes producir

Inventario, matriz obligación–entregable–prueba, SBOM, paquete de avisos, archivo de fuente correspondiente, acta
de excepciones y diagrama de combinación.

## Ejercicios graduados

**Básicos**

1. Interpreta `(MIT OR Apache-2.0) AND CC-BY-4.0`.
2. Explica por qué un repositorio público sin licencia no autoriza reutilización.
3. Distingue freeware de open source.

**Intermedios**

4. Compara las obligaciones de MPL-2.0 y LGPL-3.0 al integrar en un producto cerrado.
5. Determina qué cambia entre ofrecer AGPL sin modificar y modificado.
6. Prepara la atribución de un icono CC BY recortado.

**Avanzados**

7. Diseña la política de licencias de una empresa con producto móvil, SaaS y dispositivo.
8. Evalúa un cambio de Apache-2.0 a BUSL-1.1: permisos necesarios, efecto en versiones pasadas y comunidad.
9. Audita el release de un contenedor real e informa lo que no pudiste verificar.

## Reto integrador

Entrega a un «cliente» el expediente completo de un producto propio y defiende tres decisiones ante una revisión
adversarial: una compatibilidad, un disparador de red y una excepción.

## Preguntas frecuentes

**¿Puedo vender software GPL?** Sí; no puedes quitar a quien lo recibe sus derechos, incluido redistribuirlo.

**¿Usar una herramienta GPL para compilar hace GPL mi programa?** En general la salida no hereda la licencia de la
herramienta; ciertas bibliotecas incluidas en la salida tienen excepciones específicas que conviene comprobar.

**¿«Solo para uso interno» evita todo?** Evita muchos disparadores de distribución, no los contratos comerciales ni
las condiciones de uso source-available.

**¿Basta con un enlace al texto de la licencia?** Muchas exigen **copia** del texto; inclúyelo.

**¿Un modelo de IA publicado «abierto» es open source?** Hay que revisar por separado código, pesos, datos y
condiciones de uso; muchas licencias de modelos restringen usos.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El cliente rechaza el SBOM | Generado del repositorio y no del artefacto | Generarlo en el empaquetado y comparar |
| Falta fuente de una versión antigua | Se confió en el servidor del upstream | Archivar la fuente por release |
| Dependencia prohibida en producción | Solo se revisan directas | Analizar transitivas e imagen base |
| Atribuciones incompletas | Activos fuera del gestor de paquetes | Inventario manual de medios y fuentes |
| Contribución sin derechos | No hay DCO ni CLA | Política de contribución antes de aceptar |
| Se llama open source a lo que no lo es | Se confunde código visible con permisos | Verificar definición OSI y texto |

## Criterio de aceptación

El expediente se acepta si: (1) todo componente del artefacto aparece con versión y expresión; (2) cada obligación
tiene entregable y comprobación; (3) los casos dudosos están escalados y marcados, no supuestos; (4) otra persona
reproduce el paquete desde las instrucciones; (5) se declaran fecha, versión del producto y jurisdicción
considerada.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad:** el mismo inventario sirve para vulnerabilidades; una dependencia sin origen verificable es riesgo
  doble.
- **Ética:** cumplir atribuciones reconoce trabajo ajeno; no ocultes modificaciones para evitar obligaciones.
- **Accesibilidad:** pantallas de licencias y avisos deben ser navegables por teclado y legibles por lector.
- **Privacidad:** una licencia sobre datos no autoriza tratar datos personales.
- **Legal:** leyes de autor, consumo, exportación y contratos cambian por país y fecha.

## Límites

Cubre las licencias y modelos más habituales, no todas las de la lista SPDX. No reproduce textos legales, no decide
casos concretos y no reemplaza la lectura del texto de la versión que usas. Las licencias de modelos de IA y la
protección de salidas generadas cambian con rapidez y requieren revisión específica.

## Fuentes verificadas

Verificadas el 2026-12-03. Cada ficha enlaza además su texto.

- [Open Source Definition](https://opensource.org/osd): criterios para llamar open source.
- [SPDX License List](https://spdx.org/licenses/): identificadores, textos y aprobación OSI y FSF.
- [SPDX License Expressions](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/):
  sintaxis `AND`, `OR`, `WITH` y precedencia.
- [SPDX License Exceptions](https://spdx.org/licenses/exceptions-index.html): excepciones registradas.
- [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html): combinación, procesos y servicio en red según la FSF.
- [Lista de licencias de la FSF](https://www.gnu.org/licenses/license-list.html): compatibilidades GPL.
- [Apache y compatibilidad GPL](https://www.apache.org/licenses/GPL-compatibility.html): relación con GPLv2 y v3.
- [MPL 2.0 FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/): alcance por archivo y licencias secundarias.
- [Creative Commons FAQ](https://creativecommons.org/faq/): no usar CC para software y compatibilidades.
- [Open Data Commons](https://opendatacommons.org/licenses/): ODbL y PDDL.
- [CycloneDX](https://cyclonedx.org/specification/overview/): formato de SBOM.

[↑ Anexos](README.md) · [Versiones →](versiones-y-compatibilidad.md)
