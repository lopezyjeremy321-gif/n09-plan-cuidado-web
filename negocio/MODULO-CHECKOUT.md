# Módulo de integridad del checkout (dentro del plan, no como SaaS aparte)

## Por qué es un módulo y no un producto
La FAQ 1588 del PCI SSC (febrero de 2025) aclaró que las tiendas con **redirección completa** al procesador (Stripe Checkout, PayPal, enlaces de pago) no están sujetas a los requisitos de scripts de la página de pago (6.4.3 / 11.6.1), y que las que usan el **iframe** del procesador pueden apoyarse en la confirmación de su procesador. https://www.pcisecuritystandards.org/faqs/1588/
Por eso un micro-SaaS para tiendas pequeñas tiene un riesgo alto de facturar US$0. El monitoreo de scripts entra como **módulo** del plan Plus y Pro (y de N2/N4), y se ofrece directo solo a agencias con checkouts propios (Magento/Adobe Commerce, WooCommerce a medida: comercios SAQ A-EP o SAQ D).

## Qué hace el módulo (pasivo, con autorización)
1. Inventario de los scripts que carga la página de pago y las páginas anteriores (dominio, propósito, quién lo pidió, fecha de alta).
2. Justificación escrita de cada script; los que nadie justifica se proponen para retirar.
3. CSP recomendada para esa página (en modo report-only primero) y revisión de sus reportes.
4. Aviso cuando aparece un script nuevo o cambia uno existente entre revisiones.
5. Informe trimestral para la agencia o el comercio.

No es una evaluación PCI ni una certificación; el cumplimiento lo determina el comercio con su QSA o su procesador.

## Regla de corte (del prompt N9 original)
Construir el producto multi-cliente con registro, verificación de dominio, panel y facturación **solo si en 90 días hay al menos 3 agencias interesadas** o 3 clientes de N2/N4 que lo compran como módulo. Mientras tanto, se entrega como servicio.
