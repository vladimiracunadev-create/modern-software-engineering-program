# Escritura atómica

[↑ Glosario](../../README.md) · [← Escenario decorativo](./escenario-decorativo.md) · [Escritura condicional →](./escritura-condicional.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

La **escritura atómica** es un guardado que deja **siempre el estado anterior o el nuevo completos, nunca uno parcial**. El programa la define desde varios ángulos que coinciden: en [SE-P21-C004](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md) es el guardado que deja uno de los dos estados completos; en [SE-P18-C008](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c008-automatizacion-idempotente-y-reanudable/README.md), la publicación de un archivo de modo que un lector ve el contenido anterior o el nuevo completo, nunca una mezcla; en [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md), un reemplazo observado como cambio indivisible **bajo supuestos del sistema**. Se logra con un patrón: escribir un archivo temporal, forzar su sincronización y reemplazar el original de una vez.

## Por qué importa

Escribir directamente sobre el archivo y ser interrumpido (un corte de energía, un cierre forzado, un proceso terminado) deja un archivo a medias, y el estado queda corrupto «justo cuando más hace falta» ([SE-P21-C002](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md)): la aplicación se suspende y el guardado no termina. La decisión que cambia es cómo se persiste lo que importa: no se sobrescribe in situ; se prepara el estado nuevo aparte y se intercambia. Además, en automatizaciones, oculta el trabajo a medias a los lectores ([SE-P18-C008](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c008-automatizacion-idempotente-y-reanudable/README.md)): quien lee ve lo anterior hasta que lo nuevo está completo.

## Cómo funciona

El patrón tiene cuatro pasos y cada uno cubre un modo de fallo:

1. **Escribir en un archivo temporal** en el mismo directorio (y por tanto en el mismo sistema de archivos). El original no se toca.
2. **Sincronizar** el temporal (`flush` y `fsync` o equivalente), para que el contenido haya llegado al medio de almacenamiento y no quede solo en memoria del sistema.
3. **Reemplazar** el original con el temporal mediante una operación de renombrado que el sistema ofrece como indivisible (`os.replace` en Python). Mientras no ocurre, el estado anterior sigue válido.
4. **Opcionalmente sincronizar el directorio**, para fijar el cambio de nombre.

Si el proceso muere antes del paso 3, queda un temporal huérfano y el original intacto; si muere después, queda el nuevo. No existe un instante en que un lector encuentre un archivo mezclado. El reemplazo es atómico **bajo supuestos del sistema** ([SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md)): mismo volumen, sistema de archivos que lo garantice. El costo crece con el tamaño del estado, y ese costo decide qué cabe en un gancho de pausa y qué debe guardarse antes.

## Ejemplo

La herramienta `notas` de [SE-P18-C008](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c008-automatizacion-idempotente-y-reanudable/README.md) publica de forma nocturna con claves por fila, escritura atómica y reanudación verificada. [SE-P18-C009](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c009-distribucion-de-binarios-y-actualizaciones/README.md) aplica la misma técnica a una actualización de binarios: descargar a un temporal, verificar y reemplazar. Esquema mínimo (ilustración):

```python
import os, tempfile

def guardar_atomico(ruta, datos):
    dirn = os.path.dirname(ruta) or "."
    with tempfile.NamedTemporaryFile("w", dir=dirn, delete=False) as f:
        f.write(datos)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, ruta)      # indivisible bajo los supuestos del sistema
```

Cambiar el tamaño del lote de 20 a 200 filas, como hace la clase, se prueba con una matriz de caídas que confirma que los resultados siguen igual.

## Errores y confusiones comunes

- **Sobrescribir in situ.** Una interrupción deja el archivo parcial.
- **Temporal en otro volumen.** El renombrado deja de ser atómico y se convierte en copia.
- **Omitir la sincronización.** El renombrado puede persistir antes que el contenido y, tras un corte, quedar un archivo vacío.
- **Guardar solo en un evento de cierre.** El borrador vuelve vacío si ese evento no se entregó; se guarda al pasar a segundo plano y de forma periódica ([SE-P21-C002](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md)).
- **Estado de una versión que la siguiente rechaza.** Se resuelve con versión en el archivo y migraciones.

## Límites y cuándo no aplica

Garantiza que el archivo no queda a medias, no que el contenido sea correcto ni que dos escritores concurrentes no se pisen; para eso se necesitan bloqueos o una base de datos con transacciones. Las medidas de [SE-P21-C002](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md) fueron con datos sintéticos en Windows y Ubuntu (WSL2): no se midió ningún dispositivo móvil ni el plazo real de ningún gancho. En archivos enormes, copiar todo el estado en cada guardado puede ser prohibitivo y conviene un registro de cambios.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Estado](./estado.md), [Reemplazo](../r/reemplazo.md), [Supuestos](../s/supuestos.md), [Clave de idempotencia](../c/clave-de-idempotencia.md), [Contrato](../c/contrato.md), [Control](../c/control.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C007 — Entrada, salida y serialización](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P18-C008 — Automatización idempotente y reanudable](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c008-automatizacion-idempotente-y-reanudable/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P21-C002 — Ciclo de vida, suspensión y reanudación](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.
- [SE-P21-C004 — Almacenamiento local y sincronización](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P18-C012](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md), [SE-P09-C006](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c006-scripting-repetible-y-tareas-idempotentes/README.md), [SE-P18-C009](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c009-distribucion-de-binarios-y-actualizaciones/README.md), [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: `os.replace`](https://docs.python.org/3/library/os.html) — reemplazo de archivo usado en la escritura atómica.
- [Android Developers, «The activity lifecycle»](https://developer.android.com/guide/components/activities/activity-lifecycle) — estados y transiciones de una actividad; autoridad: Google.
- [Android Developers, «Save UI states»](https://developer.android.com/topic/libraries/architecture/saving-states) — qué estado guardar y dónde; autoridad: Google.
- [Android Developers, «Processes and app lifecycle»](https://developer.android.com/guide/components/activities/process-lifecycle) — prioridad de procesos y cuándo el sistema los termina; autoridad: Google.
- [Apple Developer, «Managing your app's life cycle»](https://developer.apple.com/documentation/uikit/app_and_environment/managing_your_app_s_life_cycle) — estados de una aplicación de iOS; autoridad: Apple.

---

[↑ Glosario](../../README.md) · [← Escenario decorativo](./escenario-decorativo.md) · [Escritura condicional →](./escritura-condicional.md)
