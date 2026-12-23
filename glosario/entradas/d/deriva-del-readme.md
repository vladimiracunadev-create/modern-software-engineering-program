# Deriva del README

[↑ Glosario](../../README.md) · [← Deriva del contrato](./deriva-del-contrato.md) · [Deriva semántica →](./deriva-semantica.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 17](../../../classes/part-17-documentacion-y-conocimiento-tecnico/README.md)

## Definición

Diferencia entre lo que el README afirma y lo que el programa hace o acepta.

Definición de trabajo de [SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md).

## Por qué importa

La clase donde se define, [SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md), existe con este propósito: la clase existe para que escribas el README como el camino más corto desde «acabo de llegar» hasta «ya vi funcionar algo», y para que sepas calcular cuánta gente se pierde en ese camino según el número de pasos y qué parte del README puede comprobarse automáticamente.

## Cómo funciona

[SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para el portal; no reemplazan las de la documentación de Python y de GitHub enlazadas abajo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md):

El README de la plataforma queda en 70 líneas: dos frases de descripción, un bloque de instalación con los comandos de Windows y de Linux, un bloque «Primer éxito» con `entregas penalizar --nota 80 --horas 30` y la salida esperada `64`, y una lista de cuatro enlaces (guía por tareas, referencia, explicación y cómo contribuir). La integración continua ejecuta el bloque de instalación en un entorno limpio de ambos sistemas, compara las opciones citadas con las del analizador y ejecuta el primer éxito comprobando la salida.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md)) son:

- **La instalación funciona en Windows y falla en Linux** — causa: solo se escribió el comando de activación de un sistema. Corrección: dar ambos comandos y probarlos en la integración continua.
- **Quien sigue el README instala fuera del entorno** — causa: se omitió la activación y nada lo comprueba. Corrección: añadir un paso de comprobación que muestre la ruta del intérprete.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md)) son: Las definiciones son operativas para el portal; no reemplazan las de la documentación de Python y de GitHub enlazadas abajo. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se instaló ningún paquete real, no se observó a nadie instalando y el detector usa un atributo no documentado de `argparse`; las probabilidades de fallo son supuestos del autor. La siguiente clase pasa de las páginas que guían al registro de por qué el sistema es como es: las decisiones.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P17-C002](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c002-tutoriales-how-to-referencia-y-explicacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [README](../r/readme.md), [Entorno aislado](../e/entorno-aislado.md), [Paso de comprobación](../p/paso-de-comprobacion.md), [Primer éxito](../p/primer-exito.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P17-C003 — README, instalación y primer éxito](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md) — [Parte 17](../../../classes/part-17-documentacion-y-conocimiento-tecnico/README.md), Documentación y conocimiento técnico.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Make a README](https://www.makeareadme.com/) — estructura mínima de un README; autoridad: proyecto Make a README.
- [GitHub: acerca de los README](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) — cómo se muestra un README en un repositorio; autoridad: GitHub Docs.
- [Python Packaging User Guide: instalar paquetes](https://packaging.python.org/en/latest/tutorials/installing-packages/) — instalación y entornos virtuales; autoridad: Python Packaging Authority.
- [Python: `venv`](https://docs.python.org/3/library/venv.html) — creación y activación de entornos virtuales en cada sistema; autoridad: documentación de Python.
- [Python: `argparse`](https://docs.python.org/3/library/argparse.html) — definición de opciones y subcomandos; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Deriva del contrato](./deriva-del-contrato.md) · [Deriva semántica →](./deriva-semantica.md)
