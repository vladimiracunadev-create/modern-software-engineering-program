# Anexo · Niveles de servicio, incidentes y continuidad

[← Arquitecturas](arquitecturas-de-software.md) · [↑ Anexos](README.md) · [Datos personales →](datos-personales-y-privacidad.md)

## Propósito y límites

Este anexo enseña a **prometer solo lo que se puede medir y sostener**: qué nivel de servicio se ofrece, cómo se
detecta que se incumple, cómo se responde a un incidente y cómo se recupera el producto tras una pérdida grave. Los
números del caso son ficticios. No sustituye la revisión jurídica de un contrato de servicio ni un plan de
continuidad exigido por un regulador.

## Capacidad que construye

Diseñar el **expediente de fiabilidad** de un servicio: indicadores, objetivos, presupuesto de error, alertas,
procedimiento de incidentes, revisión posterior y plan de recuperación probado.

**Resultados observables:** distinguir SLI, SLO y SLA; calcular disponibilidad y presupuesto de error; alertar sobre
síntomas de usuario; repartir roles en un incidente; definir RPO y RTO y demostrarlos con un simulacro.

**Prerrequisitos:** saber qué es una petición, un registro y una métrica; porcentajes básicos.

## Glosario contextual

- **SLI** (indicador de nivel de servicio): medida de lo que vive el usuario, normalmente `buenos / totales`.
- **SLO** (objetivo): valor que el equipo se propone cumplir en una ventana.
- **SLA** (acuerdo): compromiso con un cliente y sus consecuencias si se incumple.
- **Presupuesto de error:** la fracción que el SLO permite fallar: `1 − SLO`.
- **Incidente:** interrupción o degradación que exige respuesta coordinada.
- **RTO:** tiempo máximo tolerable para recuperar el servicio.
- **RPO:** cantidad máxima de datos, medida en tiempo, que se tolera perder.
- **Runbook:** pasos verificados para una situación conocida.

## Escenario conductor

**Agenda Médica Norte** vende reservas de horas a centros de salud. Un cliente exige «99,99 %» en el contrato. El
equipo son cuatro personas, la base de datos tiene un respaldo nocturno que nadie ha restaurado y la última caída se
conoció porque llamó un paciente. Antes de seguir: ¿firmarías la cifra? ¿Cuántos minutos al mes permite?

## Mapa conceptual

![Cadena que va del recorrido del usuario al indicador, al objetivo, al presupuesto de error y a la decisión de publicar o estabilizar, con el acuerdo contractual aparte y más holgado](figures/anexo-servicio-cadena.svg)

**Cómo leer la figura.** La medición nace de un recorrido real y termina en una decisión. El acuerdo con el cliente
se sitúa aparte y promete menos que el objetivo interno, para tener margen de reacción.

**Dónde deja de valer.** Un servicio con muy poco tráfico no produce proporciones estables: una sola petición fallida
mueve el indicador y conviene complementar con sondas sintéticas.

## Mecanismo

### Del recorrido al indicador

1. Elige los recorridos críticos: «un paciente reserva una hora».
2. Define evento bueno: respuesta correcta en menos de dos segundos.
3. Decide dónde se mide; cuanto más cerca del usuario, más fiel y más ruidoso.
4. Excluye solo lo pactado y documentado.

Indicadores habituales: disponibilidad, latencia por percentil, exactitud, frescura de datos, durabilidad.
*Contraejemplo:* «el servidor está encendido» puede ser verdad con todas las reservas fallando.

### Objetivo y presupuesto de error

En una ventana de 30 días (43.200 minutos), la indisponibilidad total permitida es:

| SLO | Presupuesto | Minutos en 30 días |
|---|---:|---:|
| 99 % | 1 % | 432 |
| 99,5 % | 0,5 % | 216 |
| 99,9 % | 0,1 % | 43,2 |
| 99,99 % | 0,01 % | 4,3 |

Con 4,3 minutos no hay tiempo para que una persona despierte y actúe: exige redundancia y conmutación automáticas.
Prometerlo sin ellas es prometer incumplir.

![Barras de minutos de indisponibilidad permitidos al mes para cuatro objetivos, donde pasar de noventa y nueve a noventa y nueve coma noventa y nueve reduce el margen cien veces](figures/anexo-servicio-presupuesto.svg)

**Cómo leer la figura.** Cada nueve adicional divide por diez el tiempo disponible para fallar. La conclusión: cada
nueve es una decisión de arquitectura y de costo, no una frase comercial.

**Dónde deja de valer.** La indisponibilidad parcial consume presupuesto en proporción; los minutos equivalentes no
describen si el daño cayó en la hora de mayor demanda.

**Política de presupuesto:** si queda presupuesto, se publica con normalidad; si se agota, se prioriza estabilidad
hasta recuperarlo. Debe estar acordada **antes** del conflicto.

### Dependencias en serie y en paralelo

Si tres dependencias necesarias tienen 99,9 % cada una y fallan de forma independiente, el conjunto es
`0,999³ ≈ 99,7 %`. Dos réplicas independientes de 99 % dan `1 − 0,01² = 99,99 %`, **solo** si no comparten causa de
fallo (mismo proveedor, misma configuración, mismo secreto). La independencia es el supuesto que suele ser falso.

### Alertas

Alerta sobre **síntomas** que requieren acción humana, no sobre cada causa posible. La alerta por **velocidad de
consumo** del presupuesto combina una ventana corta (reacciona rápido) y una larga (evita ruido). Toda alerta tiene
dueño, runbook y se revisa si no llevó a ninguna acción.

## Incidentes

### Severidad

Define niveles por impacto y no por componente. Ejemplo: **S1**, nadie puede reservar o hay exposición de datos;
**S2**, una función crítica degradada; **S3**, molestia con alternativa.

### Roles

- **Comandante:** coordina y decide; no teclea.
- **Operador:** ejecuta cambios.
- **Comunicador:** informa a clientes e internos con cadencia fija.
- **Registrador:** anota hora, observación, hipótesis y acción.

En un equipo pequeño una persona puede asumir dos, pero se nombran.

![Línea de un incidente con detección, declaración, mitigación, recuperación, verificación y revisión, que muestra que el daño al usuario empieza antes de la detección](figures/anexo-servicio-incidente.svg)

**Cómo leer la figura.** El daño comienza antes de que alguien lo sepa: reducir ese tramo suele valer más que
acelerar la reparación. Mitigar (dejar de dañar) precede a entender la causa.

**Dónde deja de valer.** En un incidente de seguridad, contener puede destruir evidencia; se sigue un procedimiento
específico con quien responde por seguridad y legal.

### Comunicación

Mensaje inicial: qué falla, a quién afecta, qué se sabe, qué se hace y cuándo será la próxima actualización. No
prometas hora de solución que no puedas sostener.

### Revisión sin culpa

Cronología, impacto medido, factores contribuyentes (en plural), qué funcionó, qué no y **acciones con dueño y
fecha**. «Error humano» es el comienzo del análisis, no su conclusión: ¿por qué el sistema permitió ese error?

### Métricas de respuesta

Tiempo hasta detectar, hasta reconocer, hasta mitigar y hasta recuperar. Úsalas para ver tendencia; los promedios de
pocos incidentes engañan.

## Continuidad y recuperación

### RPO y RTO

Se derivan del daño que tolera el negocio, no de lo que la herramienta ofrece. Con respaldo nocturno el RPO real es
de hasta 24 horas. Si el negocio tolera 15 minutos, hace falta archivo continuo del registro de transacciones o
réplica.

![Eje temporal con el último dato recuperable a la izquierda del desastre, que marca la pérdida posible, y la restauración a la derecha, que marca el tiempo fuera de servicio](figures/anexo-servicio-rpo-rto.svg)

**Cómo leer la figura.** Hacia atrás desde el desastre se mide lo que se pierde (RPO); hacia delante, lo que se
tarda (RTO). Son decisiones distintas con soluciones distintas.

**Dónde deja de valer.** Ante corrupción lógica o secuestro de datos, la última copia puede estar dañada: el punto
sano es anterior y la pérdida real mayor.

### Estrategias

| Estrategia | RTO típico relativo | Costo | Riesgo principal |
|---|---|---|---|
| Restaurar desde respaldo | Alto | Bajo | Respaldo que no restaura |
| Entorno mínimo encendido | Medio | Medio | Configuración desactualizada |
| Reserva caliente | Bajo | Alto | Conmutación no ensayada |
| Activo-activo | Muy bajo | Muy alto | Conflictos de datos |

Regla de respaldo útil: varias copias, en medios o cuentas distintas, al menos una fuera del alcance de las
credenciales de producción y **restauraciones ensayadas**.

## Decisiones y trade-offs

- **SLO exigente:** más confianza para el cliente; más redundancia, guardia y menos ritmo de cambio.
- **Alertas sensibles:** detectan antes; despiertan por ruido y se terminan ignorando.
- **Conmutación automática:** rápida; puede actuar ante una falsa señal y dividir los datos.
- **Reserva caliente:** recupera antes; cuesta aun cuando nada falla.

**Ejemplo y contraejemplo.** «99,9 % de reservas correctas en menos de 2 s, en 30 días» es un objetivo comprobable.
«Alta disponibilidad garantizada» no dice qué se mide, en qué ventana ni qué pasa si se incumple.

## Práctica guiada

```python
def minutos_permitidos(slo: float, dias: int = 30) -> float:
    return (1 - slo) * dias * 24 * 60

def consumo(buenos: int, totales: int, slo: float) -> float:
    """Fracción del presupuesto de error ya gastada."""
    return ((totales - buenos) / totales) / (1 - slo)

for slo in (0.99, 0.995, 0.999, 0.9999):
    print(slo, round(minutos_permitidos(slo), 1))
print(round(consumo(998_800, 1_000_000, 0.999), 2))   # 1.2 -> presupuesto agotado
```

1. Elige dos recorridos y define sus SLI.
2. Fija SLO con datos de al menos dos semanas; sin datos, declara el objetivo como provisional.
3. Escribe la política de presupuesto y una alerta por consumo.
4. Redacta un runbook para «el proveedor de mensajería no responde».
5. Haz un simulacro con roles y registro.
6. **Restaura** un respaldo en un entorno aislado, cronometra y compara con RTO y RPO.
7. Escribe la revisión posterior del simulacro.

## Artefactos que debes producir

Catálogo de SLI y SLO, política de presupuesto, alertas con runbooks, matriz de severidad, plantilla de
comunicación, revisión posterior y acta de restauración.

## Ejercicios graduados

**Básicos**

1. ¿Cuántos minutos permite 99,95 % en 30 días?
2. Clasifica tres frases como SLI, SLO o SLA.
3. Explica por qué la media de latencia esconde problemas.

**Intermedios**

4. Calcula la disponibilidad de cuatro dependencias en serie.
5. Diseña la alerta que habría detectado la caída del escenario antes que el paciente.
6. Redacta tres actualizaciones de un incidente de dos horas.

**Avanzados**

7. Negocia el 99,99 % del cliente: costo, arquitectura y alternativa.
8. Diseña la recuperación ante borrado malicioso de base y respaldos.
9. Define un SLO de frescura para un informe diario.

## Reto integrador

Prepara el expediente de fiabilidad de un producto propio y somételo a un simulacro conducido por otra persona, que
elige el fallo sin avisar.

## Preguntas frecuentes

**¿100 % es un buen objetivo?** No: no deja margen para cambiar y no es alcanzable de extremo a extremo.

**¿El SLA puede ser igual al SLO?** Puede, pero te quedas sin aviso previo antes de pagar penalizaciones.

**¿Una réplica es un respaldo?** No: replica también el borrado.

**¿Hace falta guardia con tres personas?** Hace falta decidir y comunicar quién responde y cuándo; si nadie lo hace
de noche, el SLO y el contrato deben reflejarlo.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Alertas ignoradas | Alertan causas sin acción | Alertar síntomas y podar |
| Todo verde y clientes molestos | Se mide el servidor, no el recorrido | SLI de usuario |
| Respaldo inservible | Nunca se restauró | Restauración programada |
| El incidente se repite | Acciones sin dueño | Seguimiento con fecha |
| Penalizaciones constantes | Cifra comercial sin capacidad | Derivar el SLA de datos |

## Criterio de aceptación

(1) Cada SLI mide un recorrido; (2) cada SLO tiene ventana y política; (3) el SLA es más holgado que el SLO o se
justifica; (4) las alertas tienen dueño y runbook; (5) una restauración medida cumple RPO y RTO; (6) las acciones de
la revisión tienen seguimiento.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad:** accesos de emergencia temporales y auditados; respaldos cifrados.
- **Ética:** informar con honestidad; no ocultar pérdida de datos; cuidar el descanso de quien está de guardia.
- **Accesibilidad:** la página de estado debe funcionar con lector de pantalla y no depender del color.
- **Legal:** contratos y normas sectoriales o de protección de datos pueden exigir notificar en plazos definidos.

## Límites

No cubre planes de continuidad de toda la organización, ni fiabilidad de sistemas críticos para la vida, que exigen
normas y análisis específicos. Las cifras de estrategias son relativas, no mediciones.

## Fuentes verificadas

Verificadas el 2026-12-03.

- [Google SRE Book, Service Level Objectives](https://sre.google/sre-book/service-level-objectives/): SLI, SLO y
  SLA.
- [SRE Workbook, Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/): alertas por velocidad de consumo.
- [SRE Book, Managing Incidents](https://sre.google/sre-book/managing-incidents/): roles de respuesta.
- [SRE Book, Postmortem Culture](https://sre.google/sre-book/postmortem-culture/): revisión sin culpa.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final): respuesta a incidentes de
  ciberseguridad.
- [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final): planificación de contingencia, RTO y
  RPO.
- [AWS, recuperación ante desastres](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html):
  estrategias de recuperación.

[← Arquitecturas](arquitecturas-de-software.md) · [↑ Anexos](README.md) · [Datos personales →](datos-personales-y-privacidad.md)
