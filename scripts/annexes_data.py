"""Registro canónico de los anexos profesionales del programa."""
from __future__ import annotations

ANNEXES = [
    {
        "slug": "licencias-de-software",
        "title": "Licencias de software y activos digitales",
        "short": "Licencias",
        "hook": "Distinguir permisos, obligaciones, compatibilidad y evidencia antes de usar, modificar o distribuir un activo.",
    },
    {
        "slug": "versiones-y-compatibilidad",
        "title": "Versiones, compatibilidad y ciclo de release",
        "short": "Versiones",
        "hook": "Convertir un número de versión en un contrato verificable entre código, artefactos, datos, protocolos y operación.",
    },
    {
        "slug": "costo-planificacion-y-precio",
        "title": "Costo real, planificación y precio del software",
        "short": "Costo y precio",
        "hook": "Estimar el costo total, tratar la incertidumbre y construir un precio sostenible sin vender una fecha ficticia.",
    },
    {
        "slug": "arquitecturas-de-software",
        "title": "Arquitecturas de software: estilos, patrones y decisiones",
        "short": "Arquitecturas",
        "hook": "Reconocer, comparar y combinar estilos, patrones y topologías a partir de escenarios de calidad y de los fallos que introducen.",
    },
]

BY_SLUG = {annex["slug"]: annex for annex in ANNEXES}
