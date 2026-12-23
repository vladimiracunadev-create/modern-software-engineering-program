# SE-P00-C003 — Ciclo de vida completo y responsabilidades profesionales

[← SE-P00-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md) · [↑ Parte 00](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P00-C004 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md)


## Antes de empezar

La clase anterior mostró que automatizar o modularizar responde a causas concretas,
pero ninguna práctica aislada sostiene un producto. Vuelve al mapa de Campus Abierto:
¿quién responde cuando cambia una regla, falla una migración, vence un certificado o
debe eliminarse información después del retiro?

Aquí transformarás el mapa estático en una **película del ciclo de vida**. Marcarás
decisiones, handoffs, señales y recuperación desde la necesidad hasta el retiro. Ese
recorrido hará visible la autoridad que `SE-P00-C004` someterá a juicio ético: poder decidir
también significa responder por consecuencias previsibles.

## Prerrequisitos

Fronteras y retroalimentación de `SE-P00-C001`–`SE-P00-C002`.

## Problema auténtico

Una función se declara terminada al fusionar código. Después nadie vigila comportamiento, actualiza dependencias, atiende incidentes o retira datos. La definición de terminado excluyó responsabilidades previsibles.

## Objetivos observables

Modelarás desde necesidad hasta retiro, asignarás autoridad sin crear silos y diseñarás transferencias con evidencia y recuperación.

## Temas y por qué importan

| Momento | Decisión clave |
| --- | --- |
| Concepción | problema y criterio de no construir |
| Desarrollo | arquitectura, datos, pruebas y suministro |
| Transición | migración, despliegue y reversión |
| Operación | niveles de servicio y respuesta |
| Mantenimiento | compatibilidad y aprendizaje |
| Retiro | exportación, conservación y eliminación |

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Necesidad»; luego «Requisitos y riesgos»; luego «Construcción»; luego «Verificación y validación»; luego «Operación»; luego «Mantenimiento» y «Retiro». Retornos: «Mantenimiento» lleva a «Requisitos y riesgos».](../../../site/assets/figures/mermaid-f1f59822eb.svg)

Los retornos muestran que operación corrige requisitos y diseño. El gráfico no prescribe fases separadas.

## Conceptos y decisiones

### 1. Ciclo de vida no significa una secuencia rígida de fases

El **ciclo de vida** reúne las actividades mediante las cuales un sistema o producto
nace, cambia, opera y deja de existir. Un modelo las ordena para poder razonar; no
obliga a ejecutarlas una sola vez ni por departamentos separados. ISO/IEC/IEEE 12207
describe procesos aplicables de manera concurrente, iterativa y recursiva. Mientras se
opera una versión, puede descubrirse la siguiente, mantenerse una anterior y retirarse
otra dependencia.

Confundir ciclo de vida con cascada produce dos errores. El primero es rechazar
actividades necesarias —requisitos, validación o retiro— porque se asocian a una
metodología. El segundo es tratarlas como handoffs irreversibles: “análisis terminó, ya
no puede aprender”. Un ciclo profesional conserva bucles; la operación informa nuevos
requisitos y una dificultad de retiro revela una decisión de diseño pendiente.

![Figura 1. Seis momentos del ciclo de vida con tres bucles de retorno: operación a requisitos, mantenimiento a diseño y retiro a concepción, y una pregunta de control por momento](../../../content/part-00/figures/se-p00-c003-ciclo-de-vida-con-bucles.svg)

**Cómo leer la figura.** La fila central es la secuencia de momentos; las flechas rojas
continuas son los bucles que impiden leerla como cascada: lo que se aprende al operar
corrige requisitos, el mantenimiento reabre decisiones de diseño y pruebas, y el retiro
devuelve a la concepción el criterio de no construir y la exportabilidad. Las flechas
punteadas apuntan a la pregunta que cada momento debe poder responder con evidencia.
**Dónde deja de valer:** el dibujo muestra un solo producto. En una organización real, varias
versiones y dependencias recorren momentos distintos a la vez: se opera la versión 3, se
descubre la 4, se mantiene la 2 y se retira un proveedor, de manera que el mismo equipo
habita varios puntos del ciclo simultáneamente.

### 2. Cada momento responde preguntas distintas

En **concepción y descubrimiento** se aclaran necesidad, afectados, alternativas y
condición de no construir. En **realización** se convierten decisiones en arquitectura,
datos, código, pruebas y artefactos reproducibles. La **transición** prepara migración,
configuración, capacitación, comunicación, reversión y aceptación. **Operación**
observa el servicio real, atiende incidentes y mantiene controles. **Mantenimiento y
evolución** adaptan sin perder compatibilidad. **Retiro** desactiva capacidad, migra o
elimina datos, revoca accesos y comunica consecuencias.

“Terminado” cambia según la unidad. Un cambio puede estar fusionado, desplegado,
liberado, adoptado o producir el resultado esperado. Estos estados no son sinónimos.
Si el equipo usa “done” sin decir cuál, el trabajo restante queda invisible y suele
caer sobre operación, soporte o usuarios.

![Figura 2. Escalera de cinco significados de terminado, con la evidencia de cada peldaño y lo que queda oculto si se declara terminado allí](../../../content/part-00/figures/se-p00-c003-significados-de-terminado.svg)

**Cómo leer la figura.** Cada peldaño es un estado distinto y exige otra evidencia: un
pull request aprobado no demuestra que el cambio corra en el entorno destino, ni que esté
visible para su audiencia, ni que alguien lo use con éxito. La fila roja enumera lo que se
vuelve invisible cuando el equipo declara «done» en ese peldaño. **Dónde deja de valer:** los
peldaños no siempre se suben en orden ni los poseen las mismas personas; una función puede
estar adoptada y aun así dañar a un grupo, que es el territorio de `SE-P00-C004`. La utilidad
de la escalera es obligar a nombrar cuál se declara.

### 3. Responsabilidad, ejecución, autoridad y custodia

La persona que ejecuta una tarea no necesariamente posee la decisión. **Autoridad** es
la capacidad legítima de aceptar, detener o cambiar un curso. **Responsabilidad** es la
obligación de producir o cuidar un resultado. **Custodia** conserva un activo bajo
reglas acordadas. **Competencia** es la capacidad de emitir juicio. Diseñar gobernanza
consiste en alinear estas dimensiones, no en repartir iniciales en una tabla.

Quien diseña un esquema quizá no ejecute la migración, pero debe considerar
compatibilidad y recuperación porque su decisión crea esas condiciones. Quien opera
puede detectar el peligro, pero necesita autoridad de parada. Si una matriz asigna
responsabilidad sin acceso, tiempo o facultad de decidir, documenta una ficción.

### 4. Un handoff es un protocolo de aceptación y feedback

Transferir trabajo no equivale a enviar un enlace. Un handoff mínimo declara emisor,
receptor, artefacto o estado transferido, supuestos, evidencia, criterio de aceptación,
plazo, canal de dudas y mecanismo de devolución. La aceptación importa porque revela
si ambas partes comparten significado. Sin ella, el emisor puede considerar terminada
una tarea que el receptor no puede operar.

El handoff sano tampoco crea una pared. Si operación descubre que no puede distinguir
dos fallos, existe un bucle hacia diseño e instrumentación. Si soporte crea una
solución manual repetida, el producto debe observarla como evidencia de una capacidad
faltante. El protocolo distribuye trabajo y conserva aprendizaje.

### 5. Retirar es una actividad de ingeniería

Los productos acumulan consumidores, datos, identidades y expectativas. Apagar un
servidor no retira esas relaciones. Deben identificarse consumidores, fechas,
alternativas, exportación, obligaciones de conservación y borrado, credenciales,
dominios, documentación y señales que demuestran que el uso terminó.

El retiro puede fallar de dos formas opuestas: eliminar demasiado pronto y causar
pérdida, o conservar indefinidamente y mantener exposición, costo y datos sin
propósito. La política necesita autoridad y evidencia para ambos extremos. Diseñar con
retiro en mente favorece formatos exportables, dependencias reemplazables y propiedad
clara desde el inicio.

## Caso conductor: cambio del proveedor de identidad

Campus Abierto debe sustituir su proveedor antes del siguiente período. Producto
define qué experiencia no puede perderse; identidad conoce contratos y credenciales;
datos identifica relaciones; soporte prepara recuperación; seguridad revisa secretos;
operación establece señales y parada. El proveedor antiguo continúa activo durante una
ventana controlada para evitar cortar sesiones legítimas.

La decisión atraviesa el ciclo:

1. **concepción:** por qué cambiar y qué condición permitiría renovar en vez de migrar;
2. **realización:** adaptación de contrato, compatibilidad de identificadores y pruebas;
3. **transición:** cohorte pequeña, reconciliación, comunicación y reversión;
4. **operación:** fallos por proveedor, tasa de recuperación y soporte;
5. **retiro:** revocación de secretos, cierre contractual, eliminación o exportación y
   verificación de que no quedan consumidores.

El artefacto pasa el gate cuando un revisor puede localizar quién detiene la migración,
qué señal usa y quién decide reanudar. Una lista de tareas sin estados de aceptación ni
feedback sigue siendo planificación, no control de ciclo de vida.

![Figura 3. Matriz de seis roles por cuatro dimensiones (decide, ejecuta, custodia, puede detener) para el cambio de proveedor de identidad](../../../content/part-00/figures/se-p00-c003-matriz-de-autoridad.svg)

**Cómo leer la figura.** Las filas son roles; las columnas, las cuatro dimensiones que la
clase distingue. Cada columna debe tener al menos un propietario con acceso real a lo que
decide: la última columna responde la pregunta del reto (quién puede detener la migración y
con qué señal). Un rol puede ejecutar sin decidir (identidad), custodiar sin poder parar
(datos) o parar sin ejecutar (producto): precisamente esas asimetrías son las que una tabla de
iniciales no muestra. **Dónde deja de valer:** la matriz es una declaración, no una prueba.
Solo un ensayo —simular el umbral de parada y comprobar quién actúa y en cuánto tiempo—
demuestra que la autoridad existe.

## Definiciones de trabajo

- **[verificación](../../../glosario/entradas/v/verificacion.md):** conformidad con especificación;
- **[validación](../../../glosario/entradas/v/validacion.md):** utilidad en contexto;
- **[transición](../../../glosario/entradas/t/transicion.md):** cambio controlado entre configuraciones;
- **[mantenimiento](../../../glosario/entradas/m/mantenimiento.md):** corrección, adaptación o mejora posterior;
- **[retiro](../../../glosario/entradas/r/retiro.md):** eliminación controlada de capacidad, dependencias y datos.

## Glosario

**[Baseline](../../../glosario/entradas/b/baseline.md)** es una versión acordada. **[Owner](../../../glosario/entradas/o/owner.md)** posee autoridad de decisión. **[Custodio](../../../glosario/entradas/c/custodio.md)** conserva un activo bajo reglas sin poseer su propósito.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Baseline](../../../glosario/entradas/b/baseline.md) · [Custodio](../../../glosario/entradas/c/custodio.md) · [Mantenimiento](../../../glosario/entradas/m/mantenimiento.md) · [Operación](../../../glosario/entradas/o/operacion.md) · [Owner](../../../glosario/entradas/o/owner.md) · [Retiro](../../../glosario/entradas/r/retiro.md) · [Transición](../../../glosario/entradas/t/transicion.md) · [Validación](../../../glosario/entradas/v/validacion.md) · [Verificación](../../../glosario/entradas/v/verificacion.md).

## Ejemplo mínimo

Un script depende de credencial personal y falla cuando la persona se va. El defecto nació en construcción, apareció en operación y se previene con identidad de servicio, rotación y propietario.

## Ejemplo profesional

Al cambiar proveedor de correo, producto define experiencia; ingeniería adapta contrato; seguridad revisa secretos; soporte comunica; operaciones observa; legal decide conservación. El retiro revoca credenciales antiguas.

## Práctica guiada

Crea `lifecycle.md`. Para cada momento registra entrada, decisión, evidencia, responsable y salida. Añade dos bucles de feedback y un plan de retiro. Revisa con alguien en rol de operación.

## Ejercicios

1. Diferencia desplegado, liberado, adoptado y retirado.
2. Encuentra responsabilidades ausentes en un ticket que termina en PR fusionado.
3. Diseña transferencia de una migración con rollback.

## Reto verificable

Una persona identifica quién detiene el cambio, con qué evidencia y cómo recupera. Actividad sin dueño o dueño sin autoridad es defecto.

## Preguntas frecuentes

### ¿Agile elimina etapas?
No. Solapa actividades; requisitos, validación, operación y retiro permanecen.

### ¿Responsabilidad compartida es difusa?
No. El resultado puede ser colectivo, pero cada decisión requiere autoridad.

### ¿Un modelo de ciclo de vida como el de ISO/IEC/IEEE 12207 obliga a usar cascada?

No. La norma describe procesos que pueden ejecutarse de manera concurrente, iterativa y
recursiva; no prescribe un orden único ni departamentos separados. Adoptar sus
actividades (requisitos, validación, operación, retiro) es compatible con trabajar en ciclos cortos.

### ¿Quién debe participar en el retiro si el equipo original ya no existe?

El retiro necesita un propietario designado antes de que el equipo se disuelva: alguien con
autoridad sobre datos, contratos y comunicación. Si ese rol falta, la primera tarea del retiro
es crearlo; de lo contrario los consumidores desconocidos descubren el cierre cuando falla.

### ¿Un rollback siempre es posible?

No. Existe un punto de no retorno cuando se han migrado datos de forma destructiva, enviado
comunicaciones irrevocables o dependido de un tercero que no revierte. El diseño responsable
declara ese punto antes, ensaya la reversión hasta él y define compensación después.

## Fallo controlado y diagnóstico

Parte de un script de práctica que autentica con un token personal guardado en un archivo
de configuración ficticio. Simula que la persona dueña sale del equipo: revoca ese token y
ejecuta el script. **Síntoma:** falla con un error de autenticación que no menciona a ninguna
persona. **Traza:** dependencia (token personal) → propietario (nadie nombrado) → señal (el
fallo se descubre cuando alguien necesita el resultado) → recuperación (reconstruir acceso
sin documentación). **Corrección sistémica:** identidad de servicio con permisos mínimos,
rotación programada, propietario nombrado y alerta de expiración con antelación. Corregir solo
el secreto repite el incidente la próxima vez que alguien salga. Documenta también qué dato
usarías para demostrar que la corrección funciona: una rotación ensayada sin interrupción.

## Errores comunes y cómo corregirlos

| Síntoma | Causa | Corrección |
| --- | --- | --- |
| el ciclo termina en despliegue | se definió entrega como final del producto | añade operación, evolución, conservación y retiro con responsables |
| RACI contiene muchas “R” y ninguna parada | se repartió actividad sin autoridad | declara una persona decisora y condiciones de escalamiento |
| el handoff es un enlace a documentación | falta aceptación y feedback | agrega receptor, criterio, prueba de comprensión y devolución |
| rollback significa “volver el código” | se ignoraron datos y efectos externos | diseña compatibilidad, compensación y punto de no retorno |
| retiro equivale a apagar infraestructura | se omitieron consumidores y obligaciones | inventaría dependencias, datos, accesos, comunicación y evidencia de cierre |

## Entorno y archivos clave

`lifecycle.md`, `responsibility-matrix.md`, `handoff-checklist.md`, `retirement.md`; sin producción.

## Seguridad, ética y accesibilidad

Incluye abuso, privacidad, accesibilidad y conservación en todas las etapas. El retiro debe ofrecer exportación cuando se pierde una capacidad.

## Puente hacia el trabajo con agentes

Un agente de código completa tareas y las declara terminadas con la misma facilidad que un
equipo apresurado: «hecho» suele significar *fusionado* o incluso *propuesto*. La escalera
de la figura 2 pasa a ser una especificación de salida: qué peldaño debe alcanzar la tarea y
qué evidencia lo prueba. La matriz de la figura 3 se traduce en permisos: qué puede
ejecutar el agente, qué decide un humano y quién puede detener una acción en curso. Un agente
no hereda autoridad por tener acceso técnico; el acceso es una custodia delegada y debe
acotarse. Las partes sobre harness y agentes retoman este diseño con herramientas, sandbox y
aprobaciones.

## Transferencia

Compara web, biblioteca y firmware: actualización inmediata, coordinada o físicamente costosa.

## Evaluación y evidencia

Aprueba un mapa con ciclo completo, transferencias, autoridad de parada y recuperación; una lista lineal no basta.

## Fuentes

- [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html), ciclo completo.
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/), expectativas, realización y revisiones.
- [SWEBOK v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering/v4), práctica profesional.
- [NIST SP 800-88, Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r1/final) (revisión 1): criterios de eliminación segura de datos al retirar un sistema; verifica si existe una revisión posterior.

## Límites y siguiente paso

El mapa no resuelve conflictos de interés. `SE-P00-C004` introduce juicio ético.

---

[← SE-P00-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md) · [↑ Parte 00](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/README.md) · [SE-P00-C004 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md)
