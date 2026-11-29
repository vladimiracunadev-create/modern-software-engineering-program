"""Doce figuras deterministas para los anexos profesionales."""
from __future__ import annotations

from figure_kit import Fig, grouped_bars, line_chart, stacked_bars


def title(fig: Fig, value: str, subtitle: str = "") -> None:
    fig.text(40, 42, value, 24, "start", 700, "#102a43")
    if subtitle:
        fig.text(40, 70, subtitle, 14, "start", 400, "#596774")


def licensing_assets() -> Fig:
    fig = Fig(1100, 600, "Un producto contiene activos con regímenes distintos", "Mapa que separa código, documentación, datos, fuentes, hardware y modelos antes de elegir una licencia; todos convergen en un paquete de distribución con avisos trazables.")
    title(fig, "Primero clasifica el activo; después elige la licencia", "Una licencia de código no cubre automáticamente datos, marca, fuentes o modelos")
    items = [("Código", "MIT · Apache · GPL", "teal"), ("Documentación", "CC BY · contrato", "gold"),
             ("Datos", "ODC · términos propios", "coral"), ("Tipografías", "OFL · comercial", "teal"),
             ("Hardware", "CERN OHL · patente", "gold"), ("Modelo de IA", "código + pesos + datos", "coral")]
    for i, (asset, examples, kind) in enumerate(items):
        row, col = divmod(i, 3)
        x, y = 45 + col * 345, 110 + row * 150
        fig.box(x, y, 300, 105, f"{asset}\n{examples}", kind, 15, bold=True)
        fig.arrow([(x + 150, y + 105), (x + 150, 430)], dashed=(row == 0), label="inventario" if i == 1 else "")
    fig.box(265, 430, 570, 105, "Distribución verificable\nLICENSE + NOTICE + SBOM + procedencia + excepciones", "navy", 17, bold=True)
    return fig


def licensing_triggers() -> Fig:
    fig = Fig(1100, 650, "Las obligaciones dependen de la acción, no solo del nombre de la licencia", "Árbol de decisión que parte de uso privado, modificación, distribución y acceso por red para identificar cuándo revisar avisos, código fuente correspondiente y obligaciones de red.")
    title(fig, "El disparador cambia la obligación", "Preguntar “¿qué licencia es?” no basta: hay que preguntar “¿qué haremos con el activo?”")
    fig.box(410, 100, 280, 75, "¿Qué acción realizas?", "navy", 17, bold=True)
    branches = [(70, "Uso privado", "Conservar inventario\ny condiciones", "teal"),
                (330, "Modificar", "Registrar cambios\ny autoría", "gold"),
                (590, "Distribuir", "Avisos + licencia +\nfuente si aplica", "coral"),
                (850, "Servicio en red", "Revisar AGPL y\ntérminos de servicio", "coral")]
    for x, action, outcome, kind in branches:
        fig.arrow([(550, 175), (550, 220), (x + 90, 220), (x + 90, 265)], label=action, label_at=(x + 90, 245))
        fig.box(x, 265, 180, 100, outcome, kind, 14, bold=True)
        fig.arrow([(x + 90, 365), (x + 90, 455)])
    fig.box(205, 455, 690, 120, "Decisión documentada\nartefacto · versión · titular · expresión SPDX · acción · obligación · evidencia", "plain", 17, bold=True)
    return fig


def licensing_reciprocity() -> Fig:
    fig = Fig(1100, 590, "Reciprocidad y control forman un continuo de disparadores diferentes", "Continuo desde licencias permisivas hasta contratos propietarios, con marcadores separados para redistribución, archivo o biblioteca, obra combinada, acceso por red y autorización contractual.")
    title(fig, "No existe un eje simple de “más libre” a “más restrictiva”", "La pregunta útil es qué evento activa qué obligación")
    fig.line(100, 265, 1000, 265, "#32505f", width=4)
    points = [(120, "Permisiva", "avisos", "teal"), (330, "Copyleft débil", "archivo/biblioteca", "gold"),
              (540, "Copyleft fuerte", "obra combinada", "coral"), (750, "Copyleft de red", "interacción remota", "coral"),
              (960, "Propietaria", "permiso contractual", "navy")]
    for i, (x, name, trigger, kind) in enumerate(points, 1):
        fig.dot(x, 265, str(i), kind)
        fig.box(x - 85, 115 if i % 2 else 330, 170, 95, f"{name}\nDisparador: {trigger}", kind, 14, bold=True)
        fig.line(x, 210 if i % 2 else 330, x, 245 if i % 2 else 285, "#8a9aa3", dashed=True)
    fig.text(100, 520, "Cada posición puede incluir patentes, marcas, excepciones y obligaciones de aviso distintas.", 15, "start", 700, "#5c1f14")
    return fig


def licensing_pipeline() -> Fig:
    fig = Fig(1100, 610, "La conformidad de licencias es una cadena de evidencia", "Flujo desde inventario y clasificación hasta política, revisión, avisos y verificación del artefacto final, con un retorno desde cambios de dependencia al inventario.")
    title(fig, "Cumplir es producir evidencia en cada release", "Un archivo LICENSE aislado no demuestra que las dependencias ni los activos estén cubiertos")
    steps = [(50, "1 · Inventariar", "componentes y activos", "teal"), (255, "2 · Clasificar", "uso, cambio, distribución", "teal"),
             (460, "3 · Evaluar", "compatibilidad y política", "gold"), (665, "4 · Empaquetar", "LICENSE, NOTICE, fuente", "coral"),
             (870, "5 · Verificar", "SBOM contra artefacto", "navy")]
    for i, (x, heading, body, kind) in enumerate(steps):
        fig.box(x, 180, 180, 120, f"{heading}\n{body}", kind, 14, bold=True)
        if i < len(steps) - 1:
            fig.arrow([(x + 180, 240), (x + 205, 240)])
    fig.arrow([(960, 300), (960, 430), (140, 430), (140, 310)], "nuevo componente", dashed=True, color="#c0432f", label_at=(550, 455))
    fig.box(300, 490, 500, 70, "Gate de release: ninguna obligación sin evidencia", "plain", 16, bold=True)
    return fig


def versions_layers() -> Fig:
    fig = Fig(1100, 620, "Una versión debe identificar varias capas coordinadas", "Capas de commit, etiqueta, paquete, esquema, protocolo, despliegue y documentación conectadas por una versión de release y una procedencia verificable.")
    title(fig, "“La versión” no es una sola cosa", "El incidente aparece cuando dos capas comparten un número pero no el mismo contenido")
    layers = [("Commit", "hash inmutable", "teal"), ("Tag", "nombre de release", "teal"), ("Artefacto", "digest y firma", "gold"),
              ("API/protocolo", "contrato", "coral"), ("Datos", "migración", "coral"), ("Despliegue", "configuración", "navy")]
    for i, (name, detail, kind) in enumerate(layers):
        x, y = 70 + (i % 3) * 335, 125 + (i // 3) * 175
        fig.box(x, y, 285, 105, f"{name}\n{detail}", kind, 16, bold=True)
        fig.arrow([(x + 142, y + 105), (x + 142, 450)])
    fig.box(265, 450, 570, 100, "Manifiesto de release\nversión + digest + contratos + migración + configuración", "plain", 17, bold=True)
    return fig


def versions_semver() -> Fig:
    fig = Fig(1100, 650, "Árbol para decidir el incremento SemVer desde el contrato público", "Árbol que distingue cambio incompatible, funcionalidad compatible, corrección compatible y cambio sin contrato público, y conduce a major, minor, patch o ausencia de release público.")
    title(fig, "SemVer clasifica el impacto sobre el contrato público", "El tamaño del diff, el esfuerzo y la intención no determinan MAJOR, MINOR o PATCH")
    fig.box(365, 95, 370, 75, "¿Cambió el contrato público observable?", "navy", 16, bold=True)
    fig.arrow([(550, 170), (550, 220), (260, 220), (260, 260)], "sí", label_at=(390, 210))
    fig.arrow([(550, 170), (550, 220), (840, 220), (840, 260)], "no", label_at=(710, 210))
    fig.box(95, 260, 330, 75, "¿Rompe consumidores compatibles?", "coral", 15, bold=True)
    fig.box(675, 260, 330, 75, "¿Corrige comportamiento prometido?", "gold", 15, bold=True)
    outcomes = [(85, 455, "Sí → MAJOR", "coral"), (315, 455, "No, añade → MINOR", "teal"),
                (650, 455, "Sí → PATCH", "gold"), (880, 455, "No → interno\no nueva versión según política", "plain")]
    for x, y, label, kind in outcomes:
        fig.box(x, y, 180, 95, label, kind, 15, bold=True)
    fig.arrow([(260, 335), (260, 400), (175, 400), (175, 455)], "sí")
    fig.arrow([(260, 335), (260, 400), (405, 400), (405, 455)], "no")
    fig.arrow([(840, 335), (840, 400), (740, 400), (740, 455)], "sí")
    fig.arrow([(840, 335), (840, 400), (970, 400), (970, 455)], "no")
    return fig


def versions_compatibility() -> Fig:
    fig = Fig(1100, 620, "Compatibilidad es una relación direccional entre productor y consumidor", "Cuatro recorridos muestran lectura nueva de datos antiguos, lectura antigua de datos nuevos, cliente nuevo contra servidor antiguo y cliente antiguo contra servidor nuevo; cada uno necesita una prueba distinta.")
    title(fig, "“Compatible” siempre necesita dirección, alcance y prueba", "Backward, forward, wire y data compatibility no son sinónimos")
    cases = [(60, 125, "Lector nuevo", "Datos antiguos", "backward", "teal"), (565, 125, "Lector antiguo", "Datos nuevos", "forward", "gold"),
             (60, 350, "Cliente nuevo", "Servidor antiguo", "version skew", "coral"), (565, 350, "Cliente antiguo", "Servidor nuevo", "wire/API", "navy")]
    for x, y, left, right, label, kind in cases:
        fig.box(x, y, 185, 90, left, kind, 15, bold=True)
        fig.arrow([(x + 185, y + 45), (x + 315, y + 45)], label)
        fig.box(x + 315, y, 185, 90, right, "plain", 15, bold=True)
    fig.text(550, 580, "La matriz de soporte declara combinaciones probadas, no esperanza de compatibilidad.", 15, "middle", 700, "#5c1f14")
    return fig


def versions_lifecycle() -> Fig:
    fig = Fig(1100, 620, "Un release progresa por estados con salidas y rollback explícitos", "Línea de vida desde desarrollo y prerelease hasta disponibilidad general, mantenimiento, deprecación y fin de vida, con rollback operativo desde despliegue hacia el artefacto anterior.")
    title(fig, "La versión vive dentro de una política de soporte", "Publicar no es terminar: todavía hay adopción, mantenimiento, deprecación y retiro")
    xs = [90, 275, 460, 645, 830, 1015]
    labels = [("Desarrollo", "0.x / snapshot", "grey"), ("Pre-release", "alpha · beta · rc", "gold"),
              ("GA", "contrato estable", "teal"), ("Mantenimiento", "patch + backport", "teal"),
              ("Deprecación", "aviso + migración", "coral"), ("EOL", "sin soporte", "navy")]
    fig.line(90, 300, 1015, 300, "#32505f", width=4)
    for i, (x, (name, detail, kind)) in enumerate(zip(xs, labels), 1):
        fig.dot(x, 300, str(i), kind)
        fig.box(x - 75, 135 if i % 2 else 360, 150, 100, f"{name}\n{detail}", kind, 14, bold=True)
        fig.line(x, 235 if i % 2 else 360, x, 280 if i % 2 else 320, "#8a9aa3", dashed=True)
    fig.arrow([(645, 480), (460, 480)], "rollback conserva datos compatibles", dashed=True, color="#c0432f")
    return fig


def cost_tco() -> Fig:
    return stacked_bars(
        "Ejemplo: el costo no termina al entregar la primera versión",
        "Barras apiladas de un escenario educativo: construir cuesta 180 unidades en el año inicial, pero tres años de descubrimiento, seguridad, operación, soporte, evolución y retiro elevan el costo total a 507; construcción representa 35,5 por ciento.",
        ["Propuesta inicial", "TCO a 3 años"],
        [("Construcción", [180, 180], "teal"), ("Discovery y gestión", [0, 54], "gold"),
         ("Calidad y seguridad", [0, 48], "navy"), ("Operación y soporte", [0, 126], "coral"),
         ("Evolución y retiro", [0, 99], "grey")],
        unit="Unidades monetarias ficticias", horizontal=True, label_w=170,
        note="Escenario didáctico, no benchmark de mercado. La conclusión es estructural: si la propuesta excluye operación, soporte, cambio y retiro, no está calculando el mismo producto.",
        note_kind="gold", foot="Datos hipotéticos; sustituir por evidencia propia y fecha de precios.")


def cost_range() -> Fig:
    fig = Fig(1100, 620, "La estimación se estrecha cuando aumenta la evidencia", "Embudo que parte de un rango amplio durante discovery y se reduce tras prototipo, arquitectura, descomposición, entrega y datos reales, sin colapsar nunca a una fecha sin incertidumbre.")
    title(fig, "Planificar es actualizar un rango, no defender el primer número", "Cada reducción necesita evidencia nueva y conserva riesgo residual")
    stages = [(80, 120, 940, "Idea: 80–320", "grey"), (155, 210, 790, "Discovery: 120–260", "gold"),
              (230, 300, 640, "Prototipo + riesgos: 145–225", "teal"), (305, 390, 490, "Baseline técnica: 160–205", "teal"),
              (380, 480, 340, "Forecast actualizado: 172–198", "navy")]
    for x, y, w, label, kind in stages:
        fig.box(x, y, w, 62, label, kind, 15, bold=True)
    fig.text(550, 585, "El rango se estrecha por aprendizaje; no por presión comercial.", 16, "middle", 700, "#5c1f14")
    return fig


def cost_rate() -> Fig:
    return stacked_bars(
        "Ejemplo: de compensación personal a tarifa sostenible por hora facturable",
        "Cascada apilada del costo anual de una persona independiente: 36 mil de compensación objetivo, 9 mil de cargas y beneficios, 7 mil de herramientas y administración, 8 mil de reserva de riesgo y 10 mil de margen forman 70 mil; dividido por 1 000 horas facturables da una tarifa base de 70 por hora.",
        ["Costo y precio anual"],
        [("Compensación objetivo", [36], "teal"), ("Cargas y beneficios", [9], "gold"),
         ("Herramientas y administración", [7], "grey"), ("Riesgo y retrabajo", [8], "coral"),
         ("Margen para reinversión", [10], "navy")],
        unit="Miles de unidades monetarias ficticias", horizontal=True, label_w=190,
        note="70 000 / 1 000 horas facturables = 70 por hora antes de impuestos indirectos. Si se dividen 36 000 por 2 080 horas nominales, se ignoran venta, vacaciones, formación, administración, riesgo y margen.",
        note_kind="coral", foot="Escenario didáctico; impuestos y obligaciones dependen de la jurisdicción.")


def cost_sensitivity() -> Fig:
    return line_chart(
        "Sensibilidad del precio fijo a horas y contingencia",
        "Tres líneas muestran el precio de un encargo a 70 unidades por hora para 600, 800 y 1 000 horas, con contingencia de 0, 15, 30 y 45 por ciento: la línea de 800 horas va de 56 mil a 81,2 mil y la de 1 000 de 70 mil a 101,5 mil.",
        [("600 h", [(0, 42), (15, 48.3), (30, 54.6), (45, 60.9)], "teal"),
         ("800 h", [(0, 56), (15, 64.4), (30, 72.8), (45, 81.2)], "gold"),
         ("1 000 h", [(0, 70), (15, 80.5), (30, 91), (45, 101.5)], "coral")],
        x_label="Contingencia explícita (%)", y_label="Precio (miles de unidades ficticias)",
        x_ticks=[(0, "0"), (15, "15"), (30, "30"), (45, "45")], y_zero=False,
        note="La contingencia no debe ocultar alcance indefinido: cubre riesgos identificados. Si el rango de horas domina el precio, conviene discovery pagado, hitos o precio objetivo con revisión, no fingir precisión.",
        note_kind="gold", foot="Cálculo determinista sobre datos hipotéticos; no es una tarifa de mercado.")


FIGURES = {
    "anexo-licencias-activos.svg": licensing_assets,
    "anexo-licencias-disparadores.svg": licensing_triggers,
    "anexo-licencias-reciprocidad.svg": licensing_reciprocity,
    "anexo-licencias-cadena-evidencia.svg": licensing_pipeline,
    "anexo-versiones-capas.svg": versions_layers,
    "anexo-versiones-semver.svg": versions_semver,
    "anexo-versiones-compatibilidad.svg": versions_compatibility,
    "anexo-versiones-ciclo.svg": versions_lifecycle,
    "anexo-costos-tco.svg": cost_tco,
    "anexo-costos-rango.svg": cost_range,
    "anexo-costos-tarifa.svg": cost_rate,
    "anexo-costos-sensibilidad.svg": cost_sensitivity,
}
