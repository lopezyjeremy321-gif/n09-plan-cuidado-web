"""Fuente única de N9 (plan de cuidado web): montaje, planes, tiempos de respuesta y el módulo de integridad del checkout.
Precios del prompt PP26 / lista auditada: montaje US$150 + US$79 / 129 / 199 al mes según horas de cambios incluidas. [inferencia]"""
from __future__ import annotations

MONTAJE = 150
PLANES = [
    {"id": "base", "precio": 79, "horas": 0.5, "respuesta_h": 48,
     "nombre": {"en": "Basic", "es": "Básico"},
     "incluye": {"en": ["Daily off-server backups, restore tested every month", "Updates in staging first, with automatic rollback", "Uptime and TLS checks", "Weekly accessibility scan (axe, WCAG 2.2 AA) of key templates", "Passive security and DMARC check", "Monthly plain-language report (EN/ES)", "30 minutes of changes"],
                 "es": ["Copias diarias fuera del servidor, con restauración probada cada mes", "Actualizaciones primero en staging, con vuelta atrás automática", "Vigilancia de disponibilidad y de la conexión segura (TLS)", "Revisión semanal de accesibilidad (axe, WCAG 2.2 AA) de las plantillas clave", "Revisión pasiva de seguridad y de DMARC", "Informe mensual en lenguaje claro (ES/EN)", "30 minutos de cambios"]}},
    {"id": "plus", "precio": 129, "horas": 2, "respuesta_h": 24,
     "nombre": {"en": "Plus", "es": "Plus"},
     "incluye": {"en": ["Everything in Basic", "2 hours of changes a month", "Fixes for new accessibility issues found by the scan", "Checkout script inventory (integrity module)"],
                 "es": ["Todo lo del Básico", "2 horas de cambios al mes", "Corrección de los problemas de accesibilidad nuevos que encuentre la revisión", "Inventario de scripts del checkout (módulo de integridad)"]}},
    {"id": "pro", "precio": 199, "horas": 4, "respuesta_h": 8,
     "nombre": {"en": "Pro", "es": "Pro"},
     "incluye": {"en": ["Everything in Plus", "4 hours of changes a month", "Quarterly manual accessibility check (keyboard and screen reader) of key flows", "Response within 8 business hours"],
                 "es": ["Todo lo del Plus", "4 horas de cambios al mes", "Revisión manual trimestral de accesibilidad (teclado y lector de pantalla) de los recorridos clave", "Respuesta en 8 horas laborables"]}},
]

