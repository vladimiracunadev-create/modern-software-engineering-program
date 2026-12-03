# Anexo · Costo real, planificación y precio del software

[← Versiones](versiones-y-compatibilidad.md) · [↑ Anexos](README.md) · [Arquitecturas →](arquitecturas-de-software.md)

## Propósito y límites

Este anexo enseña a calcular cuánto cuesta **crear, operar, mantener y retirar** software y a construir un precio
que se pueda sostener. Todas las cifras usan una **unidad monetaria ficticia, ¤**, con fecha base 2026-12-01 y
supuestos declarados. No hay aquí una tarifa universal ni asesoría contable, tributaria o legal: salarios, cargas,
impuestos y contratos dependen del país y de la fecha.

## Capacidad que construye

Producir un **expediente económico** que otra persona pueda auditar: alcance, estimación con incertidumbre, riesgos,
costo total, tarifa, precio, flujo de caja, sensibilidad, propuesta y actualización con datos reales.

**Resultados observables:** separar esfuerzo, duración, costo y precio; estimar con varios métodos y explicar sus
diferencias; leer P50, P80 y P95; calcular una tarifa desde la capacidad facturable; elegir un modelo comercial;
mostrar qué supuesto movería la decisión.

**Prerrequisitos:** aritmética, porcentajes y saber leer una tabla. La práctica usa Python sin bibliotecas externas.

## Glosario contextual

- **Esfuerzo:** trabajo necesario, en persona-días. **Duración:** tiempo de calendario.
- **Costo:** recursos que consume producir algo. **Precio:** lo que paga el cliente.
- **Margen:** `(precio − costo) / precio`. **Recargo (*markup*):** `(precio − costo) / costo`.
- **Baseline:** versión aprobada de alcance, calendario y costo contra la que se mide.
- **P80:** valor que no se supera en el 80 % de las simulaciones del modelo.
- **Contingencia:** reserva para riesgos identificados e incertidumbre de la estimación.
- **Reserva de gestión:** reserva para lo no identificado, que autoriza alguien por encima del equipo.
- **TCO:** costo total de propiedad durante la vida del producto.

## Escenario conductor

**Red Vet**, doce clínicas veterinarias, pide una plataforma de agenda, fichas y pagos. En la primera reunión dicen:
«queremos algo como una aplicación de reservas, ¿cuánto sale y para cuándo?». Hay datos históricos en planillas, un
proveedor de pagos que anuncia cambios y una sola persona que conoce el proceso actual. Antes de seguir, escribe la
cifra que darías hoy y qué información te falta para defenderla.

## Mapa conceptual

![Barras del costo total que muestran construcción, tres años de operación y retiro, donde la operación acumulada supera con holgura a la construcción](figures/anexo-costos-tco.svg)

**Cómo leer la figura.** Cada barra es un período del caso, en ¤. La conclusión: construir es cerca de un tercio del
costo total; operar y retirar es el resto.

**Dónde deja de valer.** La proporción depende del soporte, la escala y la vida del producto. Un prototipo de tres
meses tendrá casi todo en construcción.

## Mecanismo: de la conversación al precio

La cadena es: **resultado buscado → alcance → trabajo → esfuerzo con incertidumbre → capacidad → duración → costo →
precio → caja**. Cada flecha necesita sus supuestos. Saltar de «una app de reservas» a una cifra omite cinco.

### Discovery

Investigación acotada y pagada para reducir la incertidumbre que más pesa: usuarios, proceso actual, datos,
integraciones, restricciones legales y definición de éxito. **Entregables:** problema, mapa del proceso, riesgos,
prototipo si hace falta y una estimación con su rango. **Criterio de salida:** se puede decidir continuar, cambiar o
detener. *Error:* regalar el discovery y descubrir el alcance dentro de un precio fijo.

### Outcomes, alcance y no alcance

Un **outcome** es un cambio observable: «reducir las citas perdidas de 18 % a 10 % en seis meses». Un entregable es
lo que se construye. El **alcance** enumera lo incluido; el **no alcance** evita suposiciones: «no incluye
contabilidad, historia clínica certificada ni aplicación para dueños de mascotas». *Límite:* un proveedor no
controla por sí solo un outcome que depende de la conducta del cliente.

### WBS (estructura de desglose del trabajo)

Descompone el alcance en paquetes que se pueden estimar, asignar y aceptar. Regla: la suma de los hijos cubre el
padre, sin solapes. Incluye lo que se olvida: migración, seguridad, pruebas, capacitación, gestión y despliegue.

## Métodos de estimación

- **Análoga.** Compara con un proyecto parecido y ajusta. Rápida; depende de que el parecido sea real. *Ejemplo:*
  «la agenda anterior costó 40 días; esta añade multisede, +20 %».
- **Paramétrica.** Usa una relación medida: `esfuerzo = unidades × productividad`. *Ejemplo:* 14 formularios × 1,5
  días. Requiere datos propios; fuera de su rango miente.
- **Bottom-up.** Estima cada paquete y suma. Detallada y auditable; olvida integración si no se modela.
- **Tres puntos.** Optimista (O), más probable (M) y pesimista (P). Obliga a hablar de incertidumbre.
- **PERT.** Media `(O + 4M + P) / 6` y desviación aproximada `(P − O) / 6`. Es una aproximación, no una ley.
- **Throughput histórico.** Cuenta cuántos elementos terminados entrega el equipo por semana y remuestrea. Muy útil
  con trabajo troceado homogéneo; no sirve al cambiar de equipo o tipo de trabajo.
- **Monte Carlo.** Sortea miles de veces cada incertidumbre y suma, para obtener una **distribución** y no un punto.

Usa al menos dos métodos y explica la discrepancia: es información.

## Incertidumbre, riesgos y reservas

Un **riesgo** tiene causa, evento, efecto, probabilidad, respuesta y dueño. Respuestas: evitar, mitigar, transferir
o aceptar. **Riesgos correlacionados:** una misma causa mueve varias tareas a la vez (equipo nuevo, requisitos
volátiles). Tratarlos como independientes estrecha falsamente el rango: los excesos no se compensan.

En el caso: la suma de los valores más probables es 215 días; la media PERT, 232,5; con desviaciones
independientes, el P80 aproximado sería 245. Al simular riesgos discretos y un factor común, **P50 = 267, P80 = 304
y P95 = 347 persona-días**.

![Distribución acumulada del esfuerzo simulado con tres marcas, P50 en 267 días, P80 en 304 y P95 en 347, muy por encima de la suma de valores más probables](figures/anexo-costos-rango.svg)

**Cómo leer la figura.** Elige un porcentaje en el eje vertical y lee los días que no se superan en esa proporción
de simulaciones. La suma ingenua de 215 días queda muy abajo: prometerla es prometer casi un fracaso.

**Dónde deja de valer.** Los percentiles son del **modelo**, no del mundo. Si falta un riesgo o los rangos son
deseos, la curva será precisa y falsa.

- **Contingencia:** aquí P80 − P50 = 37 días, para riesgos identificados.
- **Reserva de gestión:** 10 % del costo a P80, para lo no previsto.
- **Margen:** beneficio buscado. **No es contingencia:** gastarlo en riesgos significa trabajar sin ganar.

## Anatomía del costo

- **Directos:** se atribuyen al proyecto (horas del equipo, licencias dedicadas).
- **Indirectos:** sostienen la empresa (administración, ventas, oficina, formación).
- **Fijos:** no cambian con el uso en un rango (sueldos, soporte base).
- **Variables:** crecen con cada unidad (comisión de pago, mensajes).
- **Escalonados:** fijos hasta un umbral y luego saltan (una segunda persona de guardia, otro nivel de base).
- **Costo de oportunidad:** lo que se deja de ganar al elegir esto.
- **Costo hundido:** ya gastado; no debe decidir lo que viene. *Contraejemplo:* seguir porque «ya invertimos tanto».

### Fully loaded cost y capacidad

El costo de una persona no es su salario. Supuestos del caso, por año:

| Concepto | ¤ |
|---|---:|
| Salario | 42.000 |
| Cargas y beneficios (25 %) | 10.500 |
| Equipo y software | 3.000 |
| Indirectos asignados | 14.000 |
| **Costo total** | **69.500** |

De 260 días laborables se restan feriados (15), vacaciones (20), enfermedad (5) y formación (5): **215
disponibles**. La **utilización** (fracción facturable) es 70 %: quedan unos **150 días facturables**. El resto son
ventas, reuniones internas y espera.

`costo por día facturable = 69.500 / 150 = 463 ¤`
`tarifa con 20 % de margen = 463 / (1 − 0,20) = 579 ≈ 580 ¤`

![Barras que comparan el costo por día repartiendo el gasto anual entre 260 días, 215 disponibles y 150 facturables, y la tarifa resultante con margen](figures/anexo-costos-tarifa.svg)

**Cómo leer la figura.** El mismo gasto anual produce costos diarios distintos según entre cuántos días se reparta.
Dividir por 260 subestima la tarifa en cerca de la mitad.

**Dónde deja de valer.** Es la tarifa **mínima sostenible de estos supuestos**, no un precio de mercado ni
universal.

## Costos que se olvidan

- **Infraestructura:** entornos, datos, tráfico y respaldos; también los de prueba.
- **Licencias y servicios:** por usuario, uso o núcleo, con subidas anuales.
- **Seguridad:** revisión, pruebas, gestión de vulnerabilidades y secretos.
- **Compliance:** evidencia, auditorías, protección de datos.
- **Soporte:** canales, horarios, tiempos de respuesta.
- **Observabilidad:** registros y métricas cuestan por volumen.
- **Incidentes:** guardias, tiempo de recuperación, comunicación.
- **Evolución:** cambios de negocio, navegadores y sistemas operativos.
- **Deuda técnica:** interés pagado en lentitud y defectos; se presupuesta su reducción.
- **Migración:** limpiar, mapear, ensayar y conciliar datos.
- **Retiro:** exportar, borrar, revocar accesos, cancelar contratos y convivir con el sustituto.

## Caso numérico completo: Red Vet

### 1. Primera conversación

No se da precio. Se acuerda un discovery pagado (incluido en la WBS) y se registran outcome, no alcance y supuestos.

### 2. Baseline y WBS

| Paquete | O | M | P | PERT |
|---|---:|---:|---:|---:|
| Discovery y outcomes | 8 | 12 | 20 | 12,7 |
| Experiencia y accesibilidad | 12 | 18 | 30 | 19,0 |
| Agenda | 30 | 45 | 75 | 47,5 |
| Fichas y datos | 25 | 35 | 60 | 37,5 |
| Pagos e integraciones | 15 | 25 | 55 | 28,3 |
| Seguridad y privacidad | 12 | 18 | 30 | 19,0 |
| Plataforma y observabilidad | 10 | 15 | 28 | 16,3 |
| Migración de datos | 8 | 15 | 40 | 18,0 |
| Pruebas y aceptación | 15 | 22 | 36 | 23,2 |
| Despliegue y capacitación | 8 | 10 | 18 | 11,0 |
| **Total** | **143** | **215** | **392** | **232,5** |

Cifras en persona-días. **Baseline:** esta WBS, calendario de seis meses y el costo a P80.

### 3. Riesgos

| Riesgo | Probabilidad | Efecto (días: O, M, P) | Respuesta |
|---|---:|---|---|
| El proveedor de pagos cambia su interfaz | 25 % | 10, 18, 30 | Adaptador y prueba temprana |
| Datos antiguos sucios | 40 % | 8, 15, 30 | Muestra en discovery |
| Persona clave no disponible | 30 % | 5, 10, 20 | Segundo referente |

### 4. Costo de construcción

- Trabajo a P50: 267 × 463 ≈ 123.600 ¤.
- Trabajo a P80: 304 × 463 ≈ 140.750 ¤ (contingencia ≈ 17.100 ¤).
- Costos externos: licencias 2.400, entornos 1.800 y prueba de intrusión 6.000 = 10.200 ¤.
- **Costo de construcción a P80: 150.950 ¤.**
- Reserva de gestión (10 %): 15.100 ¤.

Duración: con 2,5 personas a unos 12,5 días facturables al mes cada una, 304 días requieren casi **10 meses**, no
seis. El calendario pedido exige cuatro personas o recortar alcance; añadir gente tarde añade coordinación.

### 5. Precio y margen

`precio fijo = (150.950 + 15.100) / (1 − 0,20) = 207.560 ≈ 207.600 ¤`

- Si no se usa la reserva: margen `(207.600 − 150.950) / 207.600` = **27,3 %**.
- Si se usa entera: **20,0 %**.
- Alternativa por tiempo y materiales a P50: 267 × 580 ≈ 154.900 ¤ más gastos, con el riesgo de plazo en el cliente.

### 6. Operación por varios años y retiro

| Partida anual (año 1) | ¤ |
|---|---:|
| Infraestructura | 6.000 |
| Licencias de servicios | 3.000 |
| Observabilidad | 1.200 |
| Soporte (60 días) | 27.780 |
| Evolución y mantenimiento (80 días) | 37.040 |
| Seguridad y compliance | 6.000 |
| Reserva de incidentes (10 días) | 4.630 |
| **Total** | **85.650** |

Con inflación supuesta del 4 % anual: año 2, 89.076; año 3, 92.639. **Retiro** en el año 4: exportación y migración
(25 días), borrado certificado y solape de infraestructura, 15.075 de hoy ≈ 16.957.

**TCO en costo:** 150.950 + 85.650 + 89.076 + 92.639 + 16.957 = **435.272 ¤**.

Precio mensual de operación con 25 % de margen el año 1: `85.650 / 0,75 / 12` ≈ **9.520 ¤** (unos 793 por clínica).

### 7. Punto de equilibrio

Si en vez de vender el proyecto la empresa lo ofreciera como producto: fijos anuales 60.000 ¤, construcción
amortizada en tres años 50.317 ¤, precio 350 ¤ por clínica al mes y costo variable 1.800 ¤ por clínica al año.
Contribución por clínica: 4.200 − 1.800 = 2.400 ¤. Equilibrio: `(60.000 + 50.317) / 2.400` ≈ **46 clínicas**. Con las
doce de Red Vet el producto pierde dinero: es una apuesta comercial, no un proyecto rentable.

### 8. Flujo de caja

Hitos de cobro 30/40/30, cobro a 30 días y gasto de construcción repartido en seis meses (≈ 25.160 al mes).

![Línea del saldo de caja acumulado mes a mes que baja hasta menos treinta y ocho mil antes del segundo cobro y termina positiva](figures/anexo-costos-caja.svg)

**Cómo leer la figura.** El eje vertical es dinero acumulado. El proyecto es rentable y, aun así, necesita financiar
unos 38.400 ¤ en el peor mes.

**Dónde deja de valer.** Supone pagos puntuales. Con **morosidad** de 60 días el hueco crece; añade impuestos cuyo
momento de pago depende de la jurisdicción.

### 9. Sensibilidad

![Barras horizontales del margen resultante cuando cambia la utilización, el esfuerzo, el salario o los costos externos frente a un margen base de veintisiete por ciento](figures/anexo-costos-sensibilidad.svg)

**Cómo leer la figura.** Cada barra cambia **un** supuesto y mantiene el precio fijo en 207.600. Utilización y
esfuerzo pesan mucho más que los costos externos.

**Dónde deja de valer.** En la realidad los supuestos se mueven juntos: más esfuerzo suele venir con menor
utilización.

| Cambio | Costo de construcción | Margen sin reserva |
|---|---:|---:|
| Base (P80) | 150.950 | 27,3 % |
| Utilización 60 % (129 días) | 173.990 | 16,2 % |
| Esfuerzo a P95 (347 días) | 170.980 | 17,6 % |
| Salario +10 % | 161.690 | 22,1 % |
| Externos +50 % | 156.050 | 24,8 % |

### 10. Propuesta comercial

> **Objetivo:** reducir citas perdidas y unificar fichas en doce clínicas.
> **Incluye:** los diez paquetes de la WBS. **Excluye:** contabilidad, app para dueños, hardware.
> **Precio:** 207.600 ¤ más impuestos que correspondan; hitos 30/40/30.
> **Operación:** 9.520 ¤ al mes el primer año, reajustable según índice acordado.
> **Plazo:** diez meses con el equipo propuesto; opción de seis con alcance reducido.
> **Supuestos:** referente disponible ocho horas semanales; muestra de datos en la semana dos.
> **Aceptación:** pruebas por hito con criterios escritos y plazo de revisión de diez días.
> **Garantía:** corrección de defectos respecto de lo aceptado durante 90 días; no cubre funciones nuevas.
> **Propiedad intelectual:** el cliente recibe el código propio al pagar cada hito; componentes previos y de
> terceros conservan sus licencias.
> **Validez:** 30 días.

Una persona abogada debe revisar garantía, responsabilidad, propiedad y datos.

## Control de cambios

![Flujo de un cambio que se registra, se analiza en alcance, plazo, costo y riesgo, se decide y solo si se aprueba actualiza la baseline](figures/anexo-costos-cambios.svg)

**Cómo leer la figura.** Ningún cambio toca la baseline sin análisis y decisión. Rechazar o posponer son salidas
normales.

**Dónde deja de valer.** Con tiempo y materiales o capacidad reservada el control es una priorización continua; el
registro sigue siendo útil.

**Ejemplo.** A los dos meses piden recordatorios por mensajería: O 8, M 12, P 22 → PERT 13 días. Precio puntual
13 × 580 = 7.540 ¤; con margen de incertidumbre se ofrece 8.700 ¤, más 1.800 ¤ anuales de servicio. Impacto: tres
semanas, salvo que se retire otra función. Se firma antes de empezar.

## Actualizar el forecast con costos reales

Al tercer mes, con baseline de esfuerzo P50 = 267 días: el trabajo terminado equivale al 40 % (106,8 días de valor
ganado) y se han gastado 125 días.

- `índice de desempeño de costo = 106,8 / 125 = 0,85`
- `estimación al terminar = 267 / 0,85 ≈ 312 días`

Supera el P80 (304): se consume toda la contingencia y parte de la reserva de gestión. **Decisión:** informar al
cliente y a la dirección, revisar causas (datos sucios), reestimar lo restante de abajo hacia arriba y renegociar
alcance. No se oculta esperando recuperar el ritmo.

```python
presupuesto, avance, gastado = 267, 0.40, 125
ganado = presupuesto * avance
cpi = ganado / gastado
print(round(cpi, 2), round(presupuesto / cpi))  # 0.85 312
```

## Modelos comerciales comparados

| Modelo | Quién carga el riesgo de esfuerzo | Conviene | No conviene | Cuidado |
|---|---|---|---|---|
| Tiempo y materiales | Cliente | Alcance incierto | Presupuesto rígido | Tope y reporte frecuente |
| Precio fijo | Proveedor | Alcance estable y conocido | Descubrimiento pendiente | Control de cambios y aceptación |
| Por hitos | Compartido | Entregas verificables | Hitos difusos | Criterios y plazos de revisión |
| Retainer | Compartido | Mantenimiento continuo | Demanda esporádica | Qué pasa con horas no usadas |
| Capacidad reservada | Cliente | Producto que evoluciona | Entregable cerrado | Medir resultados, no solo horas |
| Por usuario | Proveedor sobre costo | Valor ligado a personas | Cuentas compartidas | Definir usuario activo |
| Por uso | Ambos | Consumo medible | Cliente que exige factura fija | Topes y alertas |
| SaaS por suscripción | Proveedor | Mismo producto para muchos | Cada cliente distinto | Retención y costo de servir |
| Por valor | Proveedor | Beneficio medible y alto | Beneficio opaco | No ignorar el costo mínimo |
| Outcome-based | Proveedor | Resultado atribuible | Dependencia del cliente | Línea base y arbitraje de la medición |
| Revenue share | Proveedor | Alianza de largo plazo | Ingresos no auditables | Definición de ingreso y salida |

**Mecanismo del precio.** El costo marca el **piso** sostenible; el valor para el cliente, el **techo**; la
competencia y las alternativas, la posición intermedia. Cobrar por valor no autoriza ignorar el piso.

## Unit economics, inflación, moneda, impuestos y mora

- **Unit economics:** ingreso y costo por unidad (cliente, transacción). Incluye costo de adquisición, margen de
  contribución, retención y recuperación. *Error:* crecer con contribución negativa.
- **Inflación:** declara índice y fecha de reajuste. **Moneda:** si cobras en una y gastas en otra, define tipo,
  fuente, fecha y quién asume la variación.
- **Impuestos:** son una **variable jurisdiccional**: impuestos al consumo, retenciones y doble tributación se
  confirman con un profesional y se muestran separados del precio.
- **Morosidad:** plazo, intereses permitidos, suspensión gradual y su efecto en la caja.
- **Garantías:** presupuesta su costo; distingue defecto de cambio.
- **Propiedad intelectual:** qué se cede, qué se licencia y desde cuándo; ver el anexo de licencias.
- **Aceptación:** criterios, evidencia, plazo y consecuencia del silencio, pactados de antemano.

## Ejemplos y contraejemplos

- **Correcto:** «entre 267 y 347 persona-días; comprometemos con P80 y estos supuestos».
- **Contraejemplo:** «tres meses exactos» sin conocer los datos a migrar.
- **Correcto:** mostrar la operación junto al precio de construcción.
- **Contraejemplo:** ganar la licitación omitiendo el soporte.

## Decisiones y trade-offs

Prometer P50 da un precio atractivo y falla la mitad de las veces según el propio modelo; P95 protege y puede perder
el contrato. Precio fijo da certeza al cliente a cambio de una prima; tiempo y materiales reduce la prima y exige
confianza. Recortar alcance suele ser más honesto que comprimir plazo.

## Práctica guiada

1. Escribe outcome, alcance y no alcance de Red Vet.
2. Reproduce la simulación:

```python
import random

WBS = [(8,12,20),(12,18,30),(30,45,75),(25,35,60),(15,25,55),
       (12,18,30),(10,15,28),(8,15,40),(15,22,36),(8,10,18)]
RIESGOS = [(0.25,10,18,30),(0.40,8,15,30),(0.30,5,10,20)]
azar = random.Random(20261201)
totales = []
for _ in range(20000):
    comun = azar.choice([0.9, 1.0, 1.0, 1.0, 1.25])   # causa que mueve todo a la vez
    total = sum(azar.triangular(o, p, m) for o, m, p in WBS) * comun
    for prob, o, m, p in RIESGOS:
        if azar.random() < prob:
            total += azar.triangular(o, p, m)
    totales.append(total)
totales.sort()
for q in (50, 80, 95):
    print(f"P{q}", round(totales[q * len(totales) // 100 - 1]))
```

3. Quita el factor común, compara y explica el cambio del P95.
4. Calcula tu propia tarifa con tus supuestos y su fuente.
5. Construye TCO a tres años y retiro.
6. Dibuja la caja con un atraso de 60 días.
7. Redacta la propuesta y un cambio.

## Artefactos que debes producir

Hoja de supuestos, WBS, registro de riesgos, simulación, cálculo de tarifa, TCO, flujo de caja, análisis de
sensibilidad, propuesta, registro de cambios y primer informe de forecast.

## Ejercicios graduados

**Básicos**

1. Con O 4, M 6, P 14 calcula PERT y desviación.
2. Convierte un margen de 20 % en recargo.
3. Clasifica cinco costos en fijos, variables o escalonados.

**Intermedios**

4. Recalcula la tarifa con utilización de 80 % y discute si es creíble.
5. Compara precio fijo y tiempo y materiales desde ambos lados.
6. Calcula el equilibrio con precio 420.

**Avanzados**

7. Modela dos riesgos correlacionados y muestra su efecto.
8. Diseña un contrato por resultado con línea base y exclusiones.
9. Reestima con throughput histórico propio y explica diferencias.

## Reto integrador

Entrega a un cliente ficticio el expediente completo, defiende el precio ante una persona que quiere 30 % menos
(cambiando alcance, no la aritmética) y actualiza el forecast tras un mes simulado.

## Preguntas frecuentes

**¿Debo mostrar la contingencia?** Depende del contrato; siempre debe existir y saberse quién la controla.

**¿Los puntos de historia sirven para cotizar?** No son dinero ni tiempo universal; úsalos solo con el historial del
mismo equipo.

**¿El software hecho con IA cuesta mucho menos?** Puede cambiar la productividad de algunas tareas; mídela y añade
revisión, licencias, seguridad y operación.

**¿Cobro el discovery?** Es trabajo con entregables; regalarlo es un costo comercial que alguien paga.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Se gana el contrato y se pierde dinero | Tarifa sobre 260 días | Calcular capacidad facturable |
| Plazo incumplido sistemáticamente | Se promete la suma de «más probables» | Distribución y percentil explícito |
| Contingencia agotada pronto | Se usó para cambios de alcance | Control de cambios aparte |
| Falta de caja con proyecto rentable | Hitos tardíos y mora | Anticipo y proyección mensual |
| Cliente sorprendido por la operación | TCO omitido | Presentarlo desde el inicio |
| Se sigue un proyecto inviable | Costo hundido | Decidir con costos y beneficios futuros |

## Criterio de aceptación

(1) Cada cifra remite a un supuesto con fuente y fecha; (2) esfuerzo, duración, costo y precio están separados;
(3) hay rango con percentil y riesgos con dueño; (4) incluye operación y retiro; (5) la sensibilidad identifica los
dos supuestos que más pesan; (6) otra persona reproduce los números; (7) existe regla de actualización.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad y accesibilidad** son trabajo estimado, no extras que se quitan para cerrar la venta.
- **Ética:** no presentes un deseo como fecha ni ocultes sobrecostos; no uses datos del cliente para otros fines.
- **Accesibilidad:** entrega propuestas legibles, con tablas simples y sin depender del color.
- **Legal:** contratos, consumo, competencia, empleo, impuestos y protección de datos requieren asesoría local.

## Límites

El caso es ficticio y didáctico; sus parámetros no describen ningún mercado. La simulación usa distribuciones
triangulares y un factor común simplificado. No cubre valoración de empresas, contabilidad de activos ni
contratación pública.

## Fuentes verificadas

Verificadas el 2026-12-03.

- [GAO Cost Estimating and Assessment Guide](https://www.gao.gov/products/gao-20-195g): prácticas de estimación,
  sensibilidad, riesgo y actualización.
- [GAO Schedule Assessment Guide](https://www.gao.gov/products/gao-16-89g): calendario y riesgo de plazo.
- [NASA Cost Estimating Handbook](https://www.nasa.gov/ocfo/ppc-corner/nasa-cost-estimating-handbook-ceh/): métodos
  análogo, paramétrico y bottom-up.
- [FinOps Framework](https://www.finops.org/framework/): gestión económica de nube.
- [FinOps, Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/): costo por unidad de
  negocio.
- [Scrum Guide](https://scrumguides.org/scrum-guide.html): planificación empírica por incrementos.

[← Versiones](versiones-y-compatibilidad.md) · [↑ Anexos](README.md) · [Arquitecturas →](arquitecturas-de-software.md)
