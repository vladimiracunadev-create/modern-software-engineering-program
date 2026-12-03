# Anexo · Datos personales y privacidad en el ciclo de vida

[← Servicio e incidentes](servicio-incidentes-y-continuidad.md) · [↑ Anexos](README.md) · [Casos de estudio →](../casos/exito/README.md)

## Propósito y límites

Este anexo enseña a diseñar software que **recoge lo necesario, lo usa para lo declarado, lo protege, lo borra y
puede demostrarlo**. Es un método de ingeniería, **no asesoría jurídica**. Las obligaciones cambian por país, sector
y fecha: se usan el Reglamento General de Protección de Datos europeo (RGPD) y la Ley chilena 21.719 como
referencias a consultar, no como resumen suficiente. A la fecha de verificación (2026-12-03) la Biblioteca del
Congreso Nacional indica que la Ley 21.719 **entra en vigencia el 15 de octubre de 2027**.

## Capacidad que construye

Producir el **expediente de privacidad** de una funcionalidad: inventario y flujo de datos, finalidad y base de
licitud propuesta, minimización, retención, controles, atención de derechos, evaluación de riesgo y evidencia de
borrado.

**Resultados observables:** clasificar datos; dibujar su recorrido completo incluidas copias; aplicar minimización;
distinguir anonimizar de seudonimizar; diseñar borrado y exportación; detectar cuándo escalar.

**Prerrequisitos:** nociones de base de datos, interfaz de programación y control de acceso.

## Glosario contextual

- **Dato personal:** información sobre una persona identificada o identificable.
- **Dato sensible o de categoría especial:** salud, biometría, creencias y otros que la norma protege más.
- **Titular:** la persona a la que se refieren los datos.
- **Responsable:** quien decide para qué y cómo se tratan. **Encargado:** quien trata por cuenta del responsable.
- **Tratamiento:** cualquier operación: recoger, consultar, copiar, enviar, borrar.
- **Finalidad:** para qué se tratan. **Base de licitud:** por qué se permite hacerlo.
- **Seudonimizar:** reemplazar identificadores conservando la posibilidad de volver con información separada.
- **Anonimizar:** impedir razonablemente la identificación, de forma irreversible.

## Escenario conductor

**Clínica Puente** quiere recordatorios de citas por mensajería. El primer diseño copia la ficha completa al
proveedor de envíos, registra el mensaje en los logs, conserva todo «por si acaso» y usa los teléfonos también para
campañas. Antes de seguir: marca cada problema y quién podría resultar dañado.

## Mapa conceptual

![Flujo de un dato desde la persona hasta la aplicación, la base, los registros, los respaldos, la analítica y un proveedor externo, mostrando cuántas copias genera un solo formulario](figures/anexo-privacidad-flujo.svg)

**Cómo leer la figura.** Sigue cada flecha: todo destino es una copia que hay que proteger, conservar solo lo debido
y borrar. La conclusión es que el inventario debe incluir lo que no aparece en el modelo de datos: logs, respaldos,
analítica y terceros.

**Dónde deja de valer.** Faltan en el dibujo capturas de soporte, correos, exportaciones manuales y entornos de
prueba, que en la práctica son fuentes frecuentes de exposición.

## Mecanismo

### Principios que se convierten en requisitos

| Principio | Requisito verificable |
|---|---|
| Licitud y transparencia | Aviso claro antes de recoger y registro de la base |
| Limitación de finalidad | Cada campo declara para qué se usa |
| Minimización | No existe campo sin finalidad |
| Exactitud | La persona puede corregir |
| Limitación de conservación | Plazo y borrado automático |
| Integridad y confidencialidad | Acceso mínimo, cifrado y auditoría |
| Responsabilidad demostrable | Evidencia conservada de lo anterior |

### Base de licitud y consentimiento

El consentimiento es **una** base entre varias (contrato, obligación legal, interés legítimo y otras, según la
norma). Cuando se usa, debe ser libre, específico, informado, inequívoco y tan fácil de retirar como de dar.
*Contraejemplo:* una casilla premarcada que mezcla recordatorios con publicidad.

### Clasificar e inventariar

Para cada dato: categoría, origen, finalidad, base, dónde se guarda, quién accede, a quién se envía, país, plazo y
mecanismo de borrado. Sin inventario no se puede responder a una persona ni a un incidente.

### Privacidad desde el diseño y por defecto

- Recoger menos: ¿basta el año de nacimiento?
- Enviar menos: el proveedor recibe teléfono, hora y un texto sin diagnóstico.
- Registrar menos: identificadores internos, nunca contenido sensible.
- Valores por defecto restrictivos.
- Separar identidad de actividad.

### Anonimización y seudonimización

![Comparación entre un conjunto seudonimizado, que puede volver a identificar con una tabla de claves separada, y uno agregado, que pierde el vínculo con individuos](figures/anexo-privacidad-identificacion.svg)

**Cómo leer la figura.** La seudonimización conserva un camino de vuelta, por lo que los datos siguen siendo
personales. La agregación elimina el camino directo, pero hay que comprobar que grupos pequeños no delaten.

**Dónde deja de valer.** Combinando fecha de nacimiento, sexo y zona se puede reidentificar. Quitar el nombre no
anonimiza; el riesgo depende de qué más existe fuera de tu sistema.

```python
import hashlib
import hmac

def seudonimo(identificador: str, clave: bytes) -> str:
    return hmac.new(clave, identificador.encode(), hashlib.sha256).hexdigest()[:16]

clave = b"clave-de-ejemplo-solo-para-practicar"
print(seudonimo("paciente-001", clave) == seudonimo("paciente-001", clave))  # True
print(seudonimo("paciente-001", clave) == seudonimo("paciente-002", clave))  # False
```

La clave real se genera y guarda en un gestor de secretos, separada de los datos. Un hash **sin** clave de un
teléfono se revierte probando números.

### Derechos de las personas

Según la norma: acceso, rectificación, supresión, oposición, portabilidad y otros. Requisitos de diseño: verificar
identidad sin pedir más datos de los necesarios, localizar en todos los almacenes, excepciones documentadas (una
obligación legal de conservar), plazos y registro de la respuesta.

### Retención y borrado

![Línea de vida de un registro desde la recogida hasta el uso activo, el archivo restringido, el borrado y la expiración posterior de las copias de respaldo](figures/anexo-privacidad-retencion.svg)

**Cómo leer la figura.** Borrar en la base no borra en el mismo instante las copias: el plazo de respaldo debe
declararse y una restauración debe volver a aplicar los borrados.

**Dónde deja de valer.** Registros contables o clínicos pueden tener plazos legales mínimos que prevalecen sobre la
solicitud de supresión para ciertos datos.

Técnica útil: lista de supresión que se reaplica tras restaurar; o cifrado por persona y destrucción de su clave,
que exige gestionar claves con rigor.

### Terceros y transferencias

Antes de enviar: contrato de encargo, finalidad limitada, medidas de seguridad, subencargados, ubicación, borrado al
terminar y notificación de incidentes. El responsable no se desentiende al contratar.

### Evaluación de impacto

Cuando el tratamiento puede suponer **alto riesgo** (datos sensibles a gran escala, vigilancia, decisiones
automatizadas con efectos relevantes, menores) se hace una evaluación documentada antes de construir: descripción,
necesidad, riesgos para las personas, medidas y riesgo residual. La pregunta no es qué riesgo corre la empresa sino
**qué le puede pasar a la persona**.

### Brechas

Detectar, contener, preservar evidencia, evaluar a quién afecta, notificar según plazos aplicables y corregir. El
RGPD fija, como regla general, notificar a la autoridad en un máximo de 72 horas desde que se tiene constancia,
salvo que sea improbable un riesgo para las personas.

### Datos en inteligencia artificial

Añade: procedencia y derechos de los datos de entrenamiento, memorización y filtración en respuestas, retención de
conversaciones por el proveedor, uso para entrenar, y revisión humana de decisiones con efectos sobre personas.

## Decisiones y trade-offs

![Balanza entre utilidad y riesgo que muestra cómo cada campo adicional enviado a un proveedor suma exposición aunque no mejore el recordatorio](figures/anexo-privacidad-minimizacion.svg)

**Cómo leer la figura.** A la izquierda está lo que el recordatorio necesita; a la derecha, lo que el primer diseño
enviaba además. La columna derecha no aporta utilidad y sí daño posible.

**Dónde deja de valer.** En otros casos un campo adicional sí mejora el servicio; la decisión se documenta con su
finalidad y se revisa.

Retener más facilita análisis y agrava cualquier brecha. Seudonimizar protege y complica soporte. Borrar de
inmediato respeta la minimización y puede chocar con obligaciones de conservación.

## Práctica guiada

1. Inventaría los datos de los recordatorios.
2. Dibuja el flujo con todas las copias.
3. Elimina o justifica cada campo.
4. Separa recordatorio de campaña, con bases distintas.
5. Define plazos y prueba el borrado en base, logs y analítica.
6. Restaura un respaldo y verifica que los borrados se reaplican.
7. Simula una solicitud de acceso y mide cuánto tardas.
8. Redacta el aviso en lenguaje claro.

## Artefactos que debes producir

Inventario, diagrama de flujo, matriz finalidad–base–plazo, aviso, evaluación de impacto, procedimiento de derechos,
evidencia de borrado y plan de brechas.

## Ejercicios graduados

**Básicos**

1. Clasifica diez campos como personales, sensibles o no personales.
2. Explica por qué seudonimizar no es anonimizar.
3. Reescribe un aviso incomprensible.

**Intermedios**

4. Diseña el borrado de una cuenta con pedidos facturados.
5. Encuentra datos personales en los logs de una aplicación de prueba y evita que se escriban.
6. Revisa el contrato de un proveedor ficticio de mensajería.

**Avanzados**

7. Evalúa el impacto de un modelo que prioriza pacientes.
8. Demuestra una reidentificación en datos sintéticos y corrígela.
9. Diseña la supresión en un sistema con event sourcing.

## Reto integrador

Audita una funcionalidad propia, entrega el expediente y atiende una solicitud de acceso y una de supresión
simuladas por otra persona.

## Preguntas frecuentes

**¿Un correo de trabajo es dato personal?** Si identifica a una persona, normalmente sí.

**¿Con consentimiento puedo recoger cualquier cosa?** No: finalidad, minimización y demás principios siguen.

**¿Los datos de prueba pueden ser copia de producción?** Evítalo; usa datos sintéticos. Si no hay alternativa,
requiere justificación y los mismos controles.

**¿Quién es responsable si falla mi proveedor?** Depende de roles y contrato; contratarlo no elimina tus deberes.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| No se puede responder un acceso | Sin inventario | Mapa de datos mantenido |
| Datos sensibles en logs | Se registra el objeto completo | Lista de campos permitidos |
| El borrado no borra | Copias olvidadas | Borrado orquestado y verificado |
| Publicidad no deseada | Finalidades mezcladas | Separar y registrar oposición |
| «Anónimo» reidentificado | Solo se quitó el nombre | Evaluar combinaciones |

## Criterio de aceptación

(1) Todo campo tiene finalidad, base propuesta y plazo; (2) el flujo incluye copias y terceros; (3) acceso y borrado
se probaron; (4) el riesgo se describe desde la persona; (5) lo dudoso está escalado a quien corresponde; (6) la
evidencia tiene fecha y versión.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad:** acceso mínimo, cifrado en tránsito y reposo, auditoría y gestión de secretos.
- **Ética:** no basta con que sea legal; pregunta si la persona lo esperaría.
- **Accesibilidad:** avisos, consentimientos y solicitudes deben poder usarse con teclado y lector de pantalla.
- **Legal:** confirma norma vigente, fechas de entrada en vigor, autoridad competente y reglas sectoriales.

## Límites

No resume el RGPD ni la ley chilena y no cubre todas las jurisdicciones. No sustituye la función de una persona
delegada de protección de datos ni el consejo legal.

## Fuentes verificadas

Verificadas el 2026-12-03.

- [RGPD, Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj): principios, derechos,
  evaluación de impacto y notificación de brechas.
- [Ley 21.719 de Chile](https://www.bcn.cl/leychile/navegar?idNorma=1209272): protección de datos personales.
- [EDPB, guías](https://www.edpb.europa.eu/our-work-tools/general-guidance/guidelines-recommendations-best-practices_en):
  consentimiento y protección desde el diseño.
- [NIST Privacy Framework](https://www.nist.gov/privacy-framework): gestión del riesgo de privacidad.
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): qué no
  registrar.
- [OWASP User Privacy Protection](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html):
  controles técnicos.

[← Servicio e incidentes](servicio-incidentes-y-continuidad.md) · [↑ Anexos](README.md) · [Casos de estudio →](../casos/exito/README.md)
