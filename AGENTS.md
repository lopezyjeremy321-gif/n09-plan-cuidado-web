# AGENTS.md · N9 Plan de cuidado web con monitoreo de accesibilidad y seguridad pasiva

Reemplaza al N9 original (micro-SaaS de scripts de pago) según la lista auditada: tras la FAQ 1588 de PCI SSC, ese SaaS tenía alto riesgo de facturar US$0; el monitoreo de scripts queda como módulo (`negocio/MODULO-CHECKOUT.md`). Prueba técnica: **PP26** (`pp26-plan-cuidado-web`).

| Qué | Dónde / comando |
|---|---|
| Planes y precios (fuente única) | `plan/planes.py` |
| Página /care-plan/ y /es/plan-de-cuidado/ (la bitácora sale del último ciclo real de PP26) | `python scripts/build_site.py` → `site/` (Vercel `n09-plan-cuidado-web`, Root Directory `site`) |
| Verificación | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Contrato, módulo del checkout, mensajes | `negocio/` |

## Reglas
- Se vende después de N1/N2/N18, no en frío. Nada se envía sin la aprobación de Jeremy.
- Solo revisiones pasivas y con autorización escrita. Sin 24/7, dicho claramente.
- El módulo del checkout no es una evaluación PCI; el SaaS multi-cliente solo se construye si hay 3 agencias interesadas en 90 días.
