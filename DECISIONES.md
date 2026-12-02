# DECISIONES · N9

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | N9 es el **plan de cuidado web** (lista auditada), no el micro-SaaS de scripts de pago del prompt original. | El propio prompt N9 obliga al pivote (FAQ 1588 de PCI SSC) y la lista auditada lo reemplaza. El SaaS multi-cliente solo se construye con 3 agencias interesadas en 90 días; mientras, el monitoreo de scripts es un módulo de los planes Plus y Pro. |
| 2026-12-02 | La firma de la página es la bitácora del último ciclo REAL de PP26 (restauración, fallo en staging, vuelta atrás en producción, actualización normal, axe, seguridad). | Es la prueba más convincente de un plan de cuidado: no promesas, resultados de una ejecución. Un test comprueba que las cifras de la página salen de `resultados.json`. |
| 2026-12-02 | Precios: montaje US$150 y US$79 / 129 / 199 al mes; trabajo extra US$45/h. **[inferencia]** | Los del prompt PP26 / lista auditada; los US$45/h y las horas por plan son propuesta mía. **Jeremy debe aprobarlos.** |
| 2026-12-02 | Tiempos de respuesta 48 h / 24 h / 8 h laborables, sin 24/7. | Realistas para una persona; el prompt pide definirlos por escrito. |
| 2026-12-02 | Fuentes: Bitter 700, Nunito Sans 400/700, Overpass Mono 400 (OFL-1.1). Se descartó Ubuntu Mono por tener otra licencia (UFL). | Todo bajo OFL; combinación no usada en otros proyectos. PP26 comparte esta identidad por ser su proyecto hermano. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Website care plan · setup | US$150 | https://www.creem.io/payment/prod_6Wzq4Uqwpcn2kM5jOEYWcD |
| Website care plan · Basic | US$79/mes | https://www.creem.io/payment/prod_5dkM2SV4eoQmEe5S8zFbfb |
| Website care plan · Plus | US$129/mes | https://www.creem.io/payment/prod_3iSJAW8AEVgmAzKOoaiFXX |
| Website care plan · Pro | US$199/mes | https://www.creem.io/payment/prod_qhrgKFquKDPHLj7N1HjQJ |

