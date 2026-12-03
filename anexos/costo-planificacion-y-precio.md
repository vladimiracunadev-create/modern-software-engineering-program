# Anexo · Costo real, planificación y precio del software

[← Versiones](versiones-y-compatibilidad.md) · [↑ Anexos](README.md) · [Arquitecturas →](arquitecturas-de-software.md)

> **Propósito.** Construir estimaciones y precios que sobrevivan al contacto con discovery, cambio, operación y riesgo.
> Las cifras son ejemplos en unidades monetarias ficticias; impuestos, moneda, contratos y obligaciones laborales
> requieren profesionales y datos de la jurisdicción correspondiente.

## Capacidad que construye

Podrás definir alcance y baseline técnica, estimar por rangos, calcular costo total de propiedad (TCO), separar costo
de precio, obtener una tarifa mínima sostenible, elegir modelo comercial y actualizar el forecast con datos reales.
No aprenderás una “tarifa correcta” universal: aprenderás a demostrar qué incluye una cifra y qué la haría cambiar.

Resultados observables:

- producir WBS, supuestos, exclusiones, dependencias y registro de riesgos;
- distinguir costo directo, indirecto, variable, hundido, oportunidad, contingencia y margen;
- comparar precio por tiempo, precio fijo, hitos, retainer, capacidad y valor sin ocultar incentivos;
- presentar escenarios y sensibilidad, negociar alcance y conservar evidencia actual-versus-previsto.

## Escenario conductor

Un cliente pide “una plataforma como un marketplace” y pregunta plazo y precio en la primera reunión. El proveedor
estima 800 horas de programación, multiplica por una tarifa salarial y ofrece monto fijo. Después aparecen identidad,
pagos, migración, observabilidad, accesibilidad, soporte y cumplimiento. El precio no era barato: describía otro
producto. La reparación comienza con discovery pagado, outcomes, límites y escenarios.

## Mecanismo

### 1. El objeto de estimación debe existir

Antes del número define propósito, usuarios, journeys, calidad, integraciones, datos, seguridad, operación, entrega,
soporte y retiro. Una baseline técnica permite que dos estimadores calculen el mismo sistema. La guía GAO propone
alcance, WBS, supuestos, datos, métodos, sensibilidad, riesgo, documentación y actualización con costos reales; el
valor está en el proceso trazable, no en una fórmula aislada.

Una WBS descompone entregables hasta unidades estimables e incluye trabajo invisible: gestión, discovery, diseño,
ambientes, pruebas, seguridad, migración, documentación, formación, despliegue y soporte. No se usa para fingir que
todo se conoce; hace visible lo desconocido.

### 2. Costo total, no solo construcción

TCO incluye adquisición/construcción, personas, infraestructura, licencias, datos, seguridad, soporte, incidentes,
evolución, formación, downtime, transición y retiro a lo largo de un horizonte declarado. Un costo cloud por recurso
sin asignación de plataforma compartida subestima; un salario sin cargas, equipo y tiempo no facturable también.

![Composición de un escenario donde construcción es solo 180 de 507 unidades del costo total a tres años](figures/anexo-costos-tco.svg)

**Cómo leer la figura.** Compara el presupuesto inicial con el mismo producto durante tres años. La construcción es
35,5 % del escenario; operación, soporte, evolución y retiro no son “extras” si el proveedor asumirá esas obligaciones.

**Dónde deja de valer.** Los valores son hipotéticos y no representan un sector. El horizonte, riesgo, regulación y
modelo operativo pueden hacer que construcción pese mucho más o mucho menos.

Clasifica cada costo por cuatro lentes: momento (inicial/recurrente/retiro), comportamiento (fijo/variable/escalonado),
responsable (cliente/proveedor/tercero) y unidad conductora (usuario, transacción, GB, tenant, ticket). FinOps recomienda
conectar gasto tecnológico con unidades de valor y documentar asignación de costos compartidos; costo por request sin
outcome puede optimizar la cosa equivocada.

### 3. Estimar con más de un método

- **Análogo:** compara con trabajo terminado ajustando alcance, equipo y contexto. Rápido; hereda sesgos si la base no
  es comparable.
- **Paramétrico:** aplica relación calibrada como tamaño-productividad. Útil con datos propios; COCOMO o Function
  Points no son oráculos portables sin calibración.
- **Bottom-up:** estima paquetes de WBS. Da trazabilidad; puede omitir trabajo transversal y correlación.
- **Tres puntos y simulación:** modela rangos y dependencias. Comunica probabilidad; la salida solo vale lo que valen
  sus distribuciones.
- **Throughput histórico/Monte Carlo:** proyecta finalización desde flujo observado. Evita convertir puntos en horas;
  exige trabajo comparable y política estable.

Triangula al menos dos métodos y explica diferencias. Sumar valores “más probables” no produce automáticamente una
fecha con 50 % de probabilidad; riesgos correlacionados ensanchan la cola. Presenta P50/P80 cuando el modelo lo permita
y declara que son resultados condicionados a supuestos, no garantías.

![Embudo de estimación que se estrecha desde la idea hasta un forecast actualizado a medida que aparece evidencia](figures/anexo-costos-rango.svg)

**Cómo leer la figura.** El rango se reduce tras discovery, prototipo de riesgos y baseline. No se estrecha porque una
fecha comercial lo exija. Cada etapa debe nombrar la evidencia que permitió actualizar.

**Dónde deja de valer.** No existe una curva de cono universal ni porcentajes garantizados. Un cambio regulatorio,
dependencia externa o incidente puede volver a ampliar el rango.

### 4. De costo a precio

**Costo** es lo que consume entregar y sostener la oferta. **Precio** es lo que se cobra. **Valor** es el beneficio o
pérdida evitada para el cliente. **Margen** financia reinversión y absorbe variabilidad; no es lo mismo que contingencia
ni impuesto. Precio menor que costo puede ser una inversión deliberada, pero debe registrarse como tal.

Para una persona independiente o consultora, una tarifa base por hora facturable puede modelarse así:

`tarifa = (compensación + cargas + overhead + herramientas + reserva de riesgo + margen) / horas facturables`

Horas facturables no son horas calendario: venta, propuestas, administración, formación, vacaciones, enfermedad y
trabajo interno consumen capacidad. Añade impuestos indirectos después según corresponda; no los llames ingreso.

![Composición hipotética que convierte 70 mil unidades anuales y mil horas facturables en una tarifa base de 70 por hora](figures/anexo-costos-tarifa.svg)

**Cómo leer la figura.** Cada segmento responde a una obligación distinta. Dividir solo la compensación por 2 080
horas nominales omite capacidad no vendible, overhead, riesgo y reinversión.

**Dónde deja de valer.** No es una recomendación de tarifa ni incluye legislación laboral, retenciones, IVA, inflación,
tipo de cambio o morosidad. Sustituye cada elemento con contabilidad y capacidad reales.

### 5. Elegir modelo comercial

| Modelo | Cuándo ayuda | Riesgo e incentivo | Control mínimo |
| --- | --- | --- | --- |
| tiempo y materiales | alcance incierto, colaboración continua | cliente asume variación; proveedor puede premiar duración | presupuesto, cadence, evidencia y stop rule |
| precio fijo | alcance estable y aceptable | proveedor absorbe variación; incentiva recortar calidad o change requests | baseline, aceptación, exclusiones y control de cambio |
| hitos | entregables verificables | pago puede adelantarse a valor integrado | criterios de salida y retención razonable |
| retainer/capacidad | demanda continua | capacidad ociosa o prioridades cambiantes | WIP, SLA, rollover y límites |
| precio por valor/outcome | valor medible y atribuible | causalidad, gaming y factores fuera de control | baseline, guardrails y fórmula auditable |
| SaaS/uso | servicio repetible | costo variable, abandono y vecino ruidoso | derechos, medición, límites, margen unitario y dunning |

El modelo no elimina incertidumbre: decide quién la financia. Un fijo con alcance desconocido contiene una opción
gratuita para el comprador; un T&M sin límite transfiere todo el riesgo al cliente. Discovery pagado puede terminar en
“no construir” y aun producir valor al evitar una inversión peor.

### 6. Contingencia, sensibilidad y cambio

Contingencia cubre riesgos identificados ponderados; reserva de gestión cubre incertidumbre no asignada bajo gobierno;
margen remunera la empresa. No escondas las tres en “buffer”. La guía británica de estimación de costos relaciona
contingencia con riesgo y propone escenarios optimista, mediano y pesimista que se actualizan al definir el proyecto.

![Tres curvas de precio fijo muestran cómo horas y contingencia cambian el monto incluso con la misma tarifa base](figures/anexo-costos-sensibilidad.svg)

**Cómo leer la figura.** Mantén una variable fija y cambia otra. A 800 horas, 0–45 % de contingencia mueve el precio de
56 a 81,2 mil; el rango de horas puede dominar todavía más. La sensibilidad revela qué supuesto debe investigarse.

**Dónde deja de valer.** Multiplicar horas por contingencia supone proporcionalidad y no modela riesgos discretos,
colas, inflación ni correlación. Para decisiones grandes usa escenarios y simulación documentada.

Todo cambio debe actualizar baseline, costo-a-completar, fecha probabilística, riesgo y decisión comercial. Variance
no es culpa: es señal para aprender. Conserva actual versus estimado por categoría; no recalibres el pasado para que
parezca exacto.

## Práctica guiada

Construye un dossier para un producto pequeño:

1. `baseline.md`: outcome, usuarios, alcance, no alcance, NFR, integraciones, datos, operación y criterios de aceptación.
2. `wbs.csv`: paquete, responsable, dependencia, rango bajo/moda/alto, método y fuente.
3. `cost-model.csv`: personas fully loaded, infraestructura, licencias, ventas, administración, soporte, riesgo,
   evolución y retiro; separa fijo/variable y cliente/proveedor.
4. `scenarios.md`: conservador, base y adverso con demanda, plazo, TCO, precio, margen y punto de equilibrio.
5. `proposal.md`: entregables, supuestos, exclusiones, hitos, pago, aceptación, propiedad intelectual, soporte,
   control de cambio, cancelación y validez de oferta.
6. Reemplaza tres supuestos por datos observados y explica por qué cambió el forecast.

Ejemplo mínimo: costos fijos mensuales 12 000, precio por unidad 80 y costo variable 32. El punto de equilibrio es
`12 000 / (80 - 32) = 250` unidades. Esa fórmula no valida que se vendan 250 ni incluye capital de trabajo; solo
expone la condición necesaria bajo esos supuestos.

## Ejercicios graduados

1. **Básico.** Calcula tarifa mínima con dos escenarios de utilización facturable. Identifica qué costo faltante cambia
   más la conclusión.
2. **Intermedio.** Compara T&M y fijo para la misma WBS. Explica quién asume alcance, productividad, dependencia,
   inflación y aceptación.
3. **Avanzado.** Ejecuta una simulación Monte Carlo con rangos y dos riesgos correlacionados. Presenta P50/P80, costo
   de contingencia, criterio de parada y cómo actualizarás con throughput real.

## Errores frecuentes

- **Síntoma:** presupuesto = salario × meses. **Causa:** omitir fully loaded, no facturable y operación. **Solución:** TCO y capacidad.
- **Síntoma:** fecha única. **Causa:** ocultar rango para parecer preciso. **Solución:** escenarios, confianza y supuestos.
- **Síntoma:** margen negativo con “mucho trabajo”. **Causa:** confundir utilización con facturación. **Solución:** costo por unidad y margen de contribución.
- **Síntoma:** todo cambio es gratis o litigioso. **Causa:** baseline y aceptación ambiguas. **Solución:** discovery, ejemplos y change control.
- **Síntoma:** contingencia arbitraria de 20 %. **Causa:** porcentaje sin riesgos. **Solución:** registro, probabilidad, impacto y sensibilidad.
- **Síntoma:** competir solo bajando tarifa. **Causa:** precio desconectado de valor y riesgo. **Solución:** alcance, especialización, evidencia y opciones.

## Criterio de aceptación

El dossier es aceptable si otra persona reproduce la cifra desde fuentes y fecha; costo y precio están separados; el
TCO incluye ciclo de vida; el rango declara probabilidad o significado; los principales drivers tienen sensibilidad;
la propuesta define aceptación, cambio y soporte; y el forecast se actualiza con datos sin reescribir la historia.

## Fuentes verificadas

Verificadas el **2026-11-29**.

- [GAO Cost Estimating and Assessment Guide, GAO-20-195G](https://www.gao.gov/products/gao-20-195g) — proceso de doce pasos, WBS, riesgo, sensibilidad y actualización.
- [UK Infrastructure and Projects Authority: Cost Estimating Guidance](https://www.gov.uk/government/publications/cost-estimating-guidance) — baseline, incertidumbre y contingencia de proyectos.
- [U.S. SBA: Break-even point](https://www.sba.gov/business-guide/plan-your-business/calculate-your-startup-costs/break-even-point) — costos fijos, variables y fórmula de equilibrio.
- [FinOps Framework: Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/) — relación entre costo tecnológico y unidad de valor.
- [FinOps Framework: Allocation](https://www.finops.org/framework/capabilities/allocation/) — asignación directa y compartida.
- [FinOps Terminology: TCO](https://www.finops.org/assets/terminology/) — alcance de costo total de propiedad.
- [SWEBOK Guide v4](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — economía, gestión y prácticas de ingeniería de software.
- [COCOMO II model definition manual](https://csse.usc.edu/tools/COCOMOII.php) — modelo paramétrico y necesidad de calibración.
- [GOV.UK Service Manual: measuring service benefits](https://www.gov.uk/service-manual/measuring-success/measuring-service-benefits) — conectar costo de equipo y beneficios del servicio.
- [NIST Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — trabajo de seguridad que debe planificarse, no añadirse al final.

## Límites

No se publican tarifas de mercado porque cambian por país, moneda, seniority, demanda, modalidad, impuestos y riesgo.
Ninguna fórmula reemplaza discovery, datos históricos ni negociación. ROI y “valor” pueden ser inciertos o no
monetarios; seguridad, accesibilidad y derechos no se eliminan porque el caso financiero sea débil. Para contratos,
impuestos, nómina, reconocimiento de ingresos o inversión consulta especialistas de la jurisdicción.

[← Versiones](versiones-y-compatibilidad.md) · [↑ Anexos](README.md) · [Arquitecturas →](arquitecturas-de-software.md)
