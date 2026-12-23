# Parte 38 — Seguridad, privacidad y cumplimiento

<!-- visual-bloque:inicio -->
![Mapa del bloque 38: 16 clases con su tipo y sus horas.](../../site/assets/program/bloques/bloque-38.svg)
<!-- visual-bloque:fin -->

La [Parte 36](../part-36-calidad-rendimiento-y-resiliencia/README.md) enseñó a prometer una calidad medible y a medirla sin engañarse. La pregunta cambia de «¿cumple su promesa?» a «¿qué pasa cuando alguien quiere que no la cumpla?». Esta parte trabaja sobre **la plataforma de entregas de tareas**, un caso sintético, vista desde quien la ataca y desde quien la protege: alterar una nota, leer entregas ajenas, suplantar a un docente. Cada clase convierte una creencia («está cifrado», «tiene límite de intentos», «está anonimizado») en una medida, muestra cómo falla y declara qué no demuestra.

## Pregunta rectora

> ¿Qué evidencia reproducible permite a otra persona comprobar que un control protege lo que dice proteger, y decir en qué entrada deja de hacerlo?

## Antes del recorrido clase por clase

Esta parte no enseña una herramienta de pruebas de intrusión ni un producto de seguridad. Enseña a modelar amenazas buscando el camino más barato, a medir qué cuesta adivinar una contraseña o una sesión, a probar la autorización con una matriz y mutantes, a separar dato de instrucción por intérprete, a usar la criptografía por contrato, a rotar secretos sin caída, a medir cuánto identifica una combinación de atributos, a convertir abusos en pruebas, a operar la respuesta a vulnerabilidades, a construir evidencia con registros que resistan la manipulación, a desenmascarar controles aparentes y a entregar un paquete verificable.

![Diagrama de flujo con 12 pasos. Recorrido: «Principios y modelos de amenaza»; luego «Identidad, autenticación y sesiones»; luego «Autorización y mínimo privilegio»; luego «Validación, codificación e inyección»; luego «Criptografía y claves»; luego «Secretos y ambientes»; luego «Privacidad por diseño»; luego «Secure SDLC y abuso»; luego «Vulnerabilidades y divulgación»; luego «Cumplimiento y evidencia»; luego «Taller: controles aparentes»; luego «Proyecto: producto verificable». Retornos: «Proyecto: producto verificable» lleva a «Principios y modelos de amenaza» (hallazgo).](../../site/assets/figures/mermaid-de775ce3c3.svg)

El diagrama se lee de izquierda a derecha y no es un proceso obligatorio; el retorno indica que un hallazgo reabre el modelo de amenazas.

## Resultados acumulativos

Podrás calcular el camino más barato de un grafo de ataque y ver que corregir lo más grave no lo mueve, comparar la coincidencia de revisores con puntajes numéricos y con preguntas verificables y medir cuánto tiempo queda una frontera sin modelar; medir el costo por candidato de funciones de derivación de contraseñas y la fracción rota con y sin sal, comparar defensas frente al relleno de credenciales y recuperar una sesión con semilla predecible; detectar defectos de autorización plantados con cuatro diseños de matriz, comparar identificadores adivinables con la comprobación del dueño y simular la acumulación de permisos;

medir defensas de SQL por contexto contra SQLite real, codificadores por contexto de salida y el orden de decodificación y validación; mostrar el efecto de un nonce repetido, de una comparación que filtra y de la colisión de nonces; evaluar escáneres de secretos, rotar una clave con doble validez y calcular el radio de una credencial filtrada; medir la unicidad tras generalizar, el promedio de consultas con ruido y la reidentificación de seudónimos; medir mutantes de un validador, reglas de `ast` y una expresión regular catastrófica; puntuar con CVSS, comparar estrategias de priorización y dimensionar un triaje; construir un embudo de cobertura, calcular tamaños de muestra y probar un registro encadenado con ancla; romper y reparar cuatro controles aparentes; y validar un paquete de evidencia frente a 210 mutaciones y comparar su huella entre dos sistemas.

## Prerrequisitos enlazados

- [Parte 13 — Especificaciones, contratos y modelos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-13-especificaciones-contratos-y-modelos/): contratos comprobables.
- [Parte 20 — Backend, APIs y procesamiento asíncrono](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/): sesiones, idempotencia y APIs.
- [Parte 27 — Arquitectura de software y dominio](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-27-arquitectura-de-software-y-dominio/): fronteras y decisiones registradas.
- [Parte 29 — Datos, persistencia y recuperación](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/): datos y copias.
- [Parte 35 — Estrategia y técnicas de prueba](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-35-estrategia-y-tecnicas-de-prueba/): pruebas y mutación.
- [Parte 36 — Calidad, rendimiento y resiliencia](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-36-calidad-rendimiento-y-resiliencia/): medir sin engañarse y paquetes reproducibles.
- Python 3.11+ y terminal; los experimentos usan solo la biblioteca estándar y datos sintéticos.

## Bloques y progresión

1. **Pensar como atacante:** `SE-P38-C001` modela amenazas.
2. **Identidad y acceso:** `SE-P38-C002` y `SE-P38-C003` prueban quién eres y qué puedes hacer.
3. **Entradas y claves:** `SE-P38-C004` a `SE-P38-C006` separan dato de instrucción, usan la criptografía por contrato y gestionan secretos.
4. **Datos, proceso y respuesta:** `SE-P38-C007` a `SE-P38-C010` cubren privacidad, desarrollo seguro, vulnerabilidades y evidencia.
5. **Ampliación profesional:** `SE-P38-C011` a `SE-P38-C014` profundizan en OWASP Top 10 a fondo, identidad federada: SAML y OIDC, seguridad en la nube, respuesta a incidentes de seguridad y análisis forense.
6. **Aplicar e integrar:** `SE-P38-C015` y `SE-P38-C016` rompen controles aparentes y entregan un paquete verificable.

## Evidencia medida y límites

Los experimentos se ejecutaron con CPython 3.12.9 en Windows 11 y se repitieron con CPython 3.12.3 en Ubuntu bajo WSL2. Los datos son **sintéticos**, las semillas están fijadas y las salidas deterministas fueron idénticas en ambos sistemas, cifra por cifra. Hay tres excepciones intencionales: las **lecturas de reloj** (tiempo por hash de `SE-P38-C002` y expresión regular de `SE-P38-C008`) cambian en cada equipo; y las **sondas de portabilidad** de `SE-P38-C016` difieren entre sistemas por diseño.

Los experimentos son: grafo de ataque, coincidencia de revisores y deriva del modelo (`SE-P38-C001`); costo de adivinar, relleno de credenciales y sesión predecible (`SE-P38-C002`); trece mutantes de autorización, identificadores adivinables y acumulación de permisos (`SE-P38-C003`); defensas de SQL, contextos de salida y orden de validación (`SE-P38-C004`); nonce repetido, comparación temprana y colisión de nonces (`SE-P38-C005`); escáner de secretos, rotación y radio de una fuga (`SE-P38-C006`); unicidad, ruido y seudónimos (`SE-P38-C007`); mutantes del validador, reglas de `ast` y expresión regular (`SE-P38-C008`); puntajes CVSS, priorización y triaje (`SE-P38-C009`); embudo de cobertura, muestreo y registro encadenado (`SE-P38-C010`); cuatro controles aparentes (`SE-P38-C015`); y validador y huella de paquete (`SE-P38-C016`).

Los parámetros (costos de aristas, ruido de revisores, distribución de contraseñas, reutilización del 2 %, adopción del 30 %, 13 defectos de autorización, 36 cargas SQL, 60 secretos plantados, 20 instancias, 5 000 estudiantes, 3 000 vulnerabilidades, 6 reportes por semana, 40 requisitos, 5 000 cargas de rutas y 14 mutaciones del paquete) son **supuestos del autor**, no mediciones. Cada clase los lista.

Lo que **no se hizo**: no se atacó ningún sistema, cuenta, servicio ni persona reales ni se usó dato personal real; no se usó ninguna herramienta de pruebas de intrusión, de análisis comercial, gestor de secretos ni servicio de claves; el cifrado de `SE-P38-C005` es una construcción didáctica que no debe usarse en producción; no se interpretó ninguna ley (la clase **no** da asesoría legal) ni se evaluó conformidad con ninguna norma; los escáneres, reglas, validadores y mutantes se escribieron conociendo los casos que los evalúan, de modo que sus porcentajes marcan una frontera y no una tasa; no se probó macOS. La parte no tiene laboratorio en `labs/` y su contenido sigue pendiente de revisión humana independiente. La ampliación de `SE-P38-C002` simula 20 000 robos de credencial por diseño y tipo de robo.

Las clases `SE-P38-C011` a `SE-P38-C014` añaden experimentos propios en `scripts/experiments_part38_amp.py` (`python scripts/experiments_part38_amp.py {owasp|federada|nube|incidentes|todo}`): datos sintéticos, semillas fijas y recuentos lógicos idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL (CPython 3.12.3); las cifras de cada clase se copian de esa ejecución y sus supuestos son del autor, no mediciones de sistemas reales.

## Guía razonada clase por clase

### Bloque 1 — Pensar como atacante

#### SE-P38-C001 — Principios de seguridad y modelos de amenaza

El camino más barato decide el riesgo, no el defecto más grave. La clase construye un grafo de ataque, compara dos revisores y simula la deriva del modelo. El estudiante entrega un modelo con fronteras, grafo y política de revisión. `SE-P38-C002` pregunta cómo se prueba quién llama.

### Bloque 2 — Identidad y acceso

#### SE-P38-C002 — Identidad, autenticación y sesiones

El costo por candidato y el origen del identificador deciden. Mide funciones de derivación, cinco defensas contra el relleno y una sesión predecible. Entrega una política de autenticación y sesión. `SE-P38-C003` pregunta qué puede hacer quien ya está autenticado. La ampliación aplica la confianza cero a la identidad: compara cuatro diseños de credencial y muestra que la vida corta y el atado a la clave frenan la copia filtrada pero no el equipo comprometido.

#### SE-P38-C003 — Autorización, recursos y mínimo privilegio

La política es una función de rol, relación y estado. Mide trece mutantes con cuatro matrices, identificadores adivinables y la acumulación de permisos. Entrega la política y su matriz. `SE-P38-C004` pregunta qué ocurre si la entrada se interpreta como código.

### Bloque 3 — Entradas y claves

#### SE-P38-C004 — Validación, codificación y clases de inyección

Cada defensa es de un contexto. Mide SQL real por contexto, ocho cargas en cinco contextos de salida y tres órdenes de validación. Entrega el inventario de intérpretes. `SE-P38-C005` pasa a la criptografía.

#### SE-P38-C005 — Criptografía aplicada y gestión de claves

La seguridad es la del uso. Muestra un nonce repetido, una comparación que filtra y la colisión de nonces. Entrega el contrato de uso y la política de claves. `SE-P38-C006` pregunta dónde viven los secretos.

#### SE-P38-C006 — Secretos, configuración y separación de ambientes

Un secreto tiene ciclo de vida y radio. Evalúa escáneres, rotaciones con doble validez y esquemas de credenciales. Entrega el inventario y el protocolo de rotación. `SE-P38-C007` pasa a los datos de personas.

### Bloque 4 — Datos, proceso y respuesta

#### SE-P38-C007 — Privacidad por diseño y minimización

El nombre no es el identificador, la combinación lo es. Mide unicidad, promedio de consultas con ruido y reidentificación de seudónimos. Entrega el inventario con finalidad y plazo. `SE-P38-C008` pasa al proceso.

#### SE-P38-C008 — Secure SDLC, abuso y pruebas negativas

Una suite se mide por los defectos que mata. Mide mutantes de un validador, reglas de `ast` y una expresión regular catastrófica. Entrega el catálogo de abusos. `SE-P38-C009` pregunta qué hacer ante un hallazgo externo.

#### SE-P38-C009 — Vulnerabilidades, divulgación y respuesta

El puntaje describe, no decide. Mide CVSS con tres lecturas, estrategias de priorización y un triaje con horario. Entrega la política de recepción y respuesta. `SE-P38-C010` pregunta cómo demostrarlo.

#### SE-P38-C010 — Cumplimiento, evidencia y límites legales

«Cubierto» depende de lo que se exija. Mide un embudo de cobertura, tamaños de muestra y un registro encadenado con ancla. Entrega la matriz de trazabilidad. `SE-P38-C011` pone a prueba controles que parecen funcionar.

### Bloque 5 — Ampliación profesional

#### SE-P38-C011 — OWASP Top 10 a fondo

La clase existe para que dejes de usar la lista OWASP Top 10 como un cartel de diez nombres y la uses como un instrumento: para cada categoría debes poder escribir los casos de abuso concretos, ejecutarlos contra la versión vulnerable y contra la corregida, y contar cuántos acepta cada una. Una categoría que no sabes traducir en casos de abuso medibles no está controlada, solo nombrada. `SE-P38-C012` continúa con **Identidad federada: SAML y OIDC**.

#### SE-P38-C012 — Identidad federada: SAML y OIDC

La clase existe para que dejes de tratar el inicio de sesión federado como una caja que «ya viene resuelta» por el proveedor de identidad y lo trates como una frontera de confianza que tu aplicación debe verificar. Debes poder enumerar qué comprueba un verificador de SAML o de OpenID Connect, qué abuso queda abierto por cada comprobación que falta y qué tolerancia de reloj aceptas a cambio de qué riesgo. `SE-P38-C013` continúa con **Seguridad en la nube**.

#### SE-P38-C013 — Seguridad en la nube

La clase existe para que dejes de pensar que «está en la nube, luego lo protege el proveedor» y puedas decir, para cada control de un sistema desplegado, de quién es, cómo se comprueba y qué pasa cuando una configuración se desvía. `SE-P38-C014` continúa con **Respuesta a incidentes de seguridad y análisis forense**.

#### SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense

La clase existe para que dejes de tratar un incidente como una emergencia que se resuelve con valentía y lo trates como un proceso con decisiones medibles: qué se detecta y cuándo, cuánto daño se acumula hasta que se contiene, qué evidencia se pierde si se actúa en un orden u otro y qué se puede afirmar después sin que nadie pueda cuestionar la cadena de la prueba. `SE-P38-C015` continúa con **Taller: explotar y reparar un control aparente**.

### Bloque 6 — Aplicar e integrar

#### SE-P38-C015 — Taller: explotar y reparar un control aparente

Un control que confía en un dato del atacante no controla. Rompe y repara cuatro controles con regresión. `SE-P38-C016` los integra.

#### SE-P38-C016 — Proyecto: producto con seguridad verificable

Un paquete completo no es un paquete verdadero. Mide tres validadores frente a 210 mutaciones y la huella entre dos sistemas. Entrega el paquete con `LIMITES.md`. La [Parte 39](../part-39-build-release-y-cadena-de-suministro/README.md) pasa a build, release y cadena de suministro.

## Resumen operativo del recorrido

| Clase | Núcleo profesional | Aporte acumulativo |
|---|---|---|
| [SE-P38-C001](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/) | Principios de seguridad y modelos de amenaza | Entrega un modelo con fronteras, grafo y política de revisión |
| [SE-P38-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/) | Identidad, autenticación y sesiones | Entrega una política de autenticación y sesión |
| [SE-P38-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/) | Autorización, recursos y mínimo privilegio | Entrega la política y su matriz |
| [SE-P38-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/) | Validación, codificación y clases de inyección | Entrega el inventario de intérpretes |
| [SE-P38-C005](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/) | Criptografía aplicada y gestión de claves | Entrega el contrato de uso y la política de claves |
| [SE-P38-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/) | Secretos, configuración y separación de ambientes | Entrega el inventario y el protocolo de rotación |
| [SE-P38-C007](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/) | Privacidad por diseño y minimización | Entrega el inventario con finalidad y plazo |
| [SE-P38-C008](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/) | Secure SDLC, abuso y pruebas negativas | Entrega el catálogo de abusos |
| [SE-P38-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/) | Vulnerabilidades, divulgación y respuesta | Entrega la política de recepción y respuesta |
| [SE-P38-C010](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/) | Cumplimiento, evidencia y límites legales | Entrega la matriz de trazabilidad |
| [SE-P38-C011](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/) | OWASP Top 10 a fondo | Entrega `owasp-log.md` con la tabla de categorías, los casos de abuso de cada una, el recuento aceptado por la versión vulnerable y la corregida (los de este experimento o los de tu propia aplicación sintética), el residuo y la categoría que declaras no medida |
| [SE-P38-C012](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/) | Identidad federada: SAML y OIDC | Entrega `federada-log.md` con la tabla de abusos por configuración, la lista de comprobaciones que cierra cada uno y la elección de tolerancia con su ventana |
| [SE-P38-C013](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/) | Seguridad en la nube | Entrega `nube-log.md` con la tabla de 65 hallazgos y de los 11 posteriores al recorte, la comparación de márgenes, los tres niveles de bloqueo y el recuento de puertos abiertos |
| [SE-P38-C014](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/) | Respuesta a incidentes de seguridad y análisis forense | Entrega `incidente-log.md` con la predicción y la medida de pares invertidos, la tabla de reglas por latencia, la tabla de manipulaciones por forma de custodia y el orden de recolección elegido |
| [SE-P38-C015](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c015-taller-explotar-y-reparar-un-control-aparente/) | Taller: explotar y reparar un control aparente | Rompe y repara cuatro controles con regresión |
| [SE-P38-C016](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c016-proyecto-producto-con-seguridad-verificable/) | Proyecto: producto con seguridad verificable | Entrega el paquete con `LIMITES.md` |

## Fuentes

- [Saltzer y Schroeder](https://doi.org/10.1109/PROC.1975.9939), [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) y [NIST SP 800-30](https://csrc.nist.gov/pubs/sp/800/30/r1/final) — amenazas y riesgo.
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) y [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) — autenticación y contraseñas.
- [OWASP API1:2023](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) y [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) — autorización.
- [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) y [XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — inyección.
- [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) y [NIST SP 800-57](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) — criptografía y claves.
- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — secretos.
- [RGPD](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272), [Sweeney](https://doi.org/10.1142/S0218488502001648) y [Dwork y Roth](https://doi.org/10.1561/0400000042) — privacidad.
- [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) y [Jia y Harman](https://doi.org/10.1109/TSE.2010.62) — desarrollo seguro y mutación.
- [FIRST CVSS 3.1](https://www.first.org/cvss/v3.1/specification-document), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) y [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116) — vulnerabilidades.
- [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) y [Schneier y Kelsey](https://doi.org/10.1145/317087.317089) — controles y registros.
- [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725) y [CWE-22](https://cwe.mitre.org/data/definitions/22.html) — controles aparentes.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) y [Reproducible Builds](https://reproducible-builds.org/) — verificación.
- [RFC 8705](https://datatracker.ietf.org/doc/html/rfc8705) y [RFC 9449](https://www.rfc-editor.org/rfc/rfc9449) — tokens atados a la clave del cliente (mTLS y DPoP); autoridad: IETF.

Las fuentes se vinculan también dentro de cada clase. Definen vocabulario y mecanismos; la adecuación de las decisiones de seguridad se demuestra con el caso, la evidencia trazable y la revisión de otra persona.

## Criterios de aceptación de la parte

- cada clase conecta mecanismo, medida y límite en una conclusión revisable;
- cada medida puede reproducirse desde un checkout limpio con las mismas semillas, salvo las lecturas de reloj y las sondas, que declaran por qué no;
- ninguna afirmación sobre un sistema, una persona o una norma reales se apoya en una simulación;
- los límites declarados permiten a otra persona decidir qué comprobar antes de confiar.

[Volver al índice de clases](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md)
