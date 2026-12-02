# N9 · Plan de cuidado web con monitoreo de accesibilidad y seguridad pasiva

Venta recurrente después de una auditoría WCAG (N2), un proyecto DMARC (N1) o una web blindada (N18): copias diarias con restauración probada cada mes, actualizaciones primero en staging con vuelta atrás automática, disponibilidad y TLS, revisión semanal de accesibilidad con axe, revisión pasiva de seguridad y DMARC, e informe mensual en lenguaje claro (ES/EN). Montaje US$150 + US$79 / 129 / 199 al mes. **Sin 24/7.**

Página: https://n09-plan-cuidado-web.vercel.app/es/plan-de-cuidado/ · English: https://n09-plan-cuidado-web.vercel.app/care-plan/ · Prueba técnica: https://pp26-plan-cuidado-web.vercel.app/es/

> **Reemplaza al N9 original** (micro-SaaS de monitoreo de scripts de pago): tras la FAQ 1588 de PCI SSC tenía alto riesgo de facturar US$0. El monitoreo de scripts queda como **módulo** de los planes Plus y Pro (`negocio/MODULO-CHECKOUT.md`).

![Página](docs/capturas/pagina-oscuro.png)

## Qué incluye
- **Bitácora en la cabecera con el último ciclo REAL** del WordPress de demostración de PP26: restauración en 1,17 min, una actualización que rompía staging (producción intacta), una que rompía producción (vuelta atrás en 63 s), la actualización normal (Akismet 5.5 → 5.7.2, Classic Editor 1.6.3 → 1.7.0) y las revisiones de accesibilidad y seguridad. Un test comprueba que las cifras salen de `resultados.json` de PP26.
- Planes, lo que no incluye, módulo de integridad del checkout, informe de ejemplo ES/EN, panel multi-sitio, contrato ES/EN y mensajes de venta cruzada (borradores).

## Resultados (`verificacion/resultados.json`)
Bitácora con 6 entradas reales · informes, panel y contrato servidos · axe 0 (ES y EN, claro y oscuro) · móvil sin scroll horizontal · 5/5 pruebas.

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py      # necesita ../pp26-plan-cuidado-web con su ciclo ejecutado
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · Licencia MIT
