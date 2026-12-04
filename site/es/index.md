---
title: "Plan de mantenimiento web con accesibilidad | Jeiperd"
description: "Plan de mantenimiento web desde US$79/mes: copias con restauración probada, actualizaciones en staging, revisión axe semanal e informe. Vea los planes."
url: "https://n09-plan-cuidado-web.vercel.app/es/plan-de-cuidado/"
lang: "es"
updated: "2026-12-04"
---

## Qué pasa cada mes

- Copias diarias guardadas fuera del servidor web; una vez al mes se restaura una en una copia de staging y se comprueba página por página.
- Las actualizaciones van primero a staging. Si algo se rompe ahí, producción no se toca. Si producción se rompe al actualizar, vuelve sola a la copia anterior.
- Disponibilidad y TLS; revisión semanal de accesibilidad (axe, WCAG 2.2 AA) de sus plantillas clave; revisión pasiva de seguridad y de DMARC.
- Un informe mensual de una página en lenguaje claro, en español o inglés.

## Planes

### Básico

**US$79**/mes

- Copias diarias fuera del servidor, con restauración probada cada mes
- Actualizaciones primero en staging, con vuelta atrás automática
- Vigilancia de disponibilidad y de la conexión segura (TLS)
- Revisión semanal de accesibilidad (axe, WCAG 2.2 AA) de las plantillas clave
- Revisión pasiva de seguridad y de DMARC
- Informe mensual en lenguaje claro (ES/EN)
- 30 minutos de cambios

### Plus

**US$129**/mes

- Todo lo del Básico
- 2 horas de cambios al mes
- Corrección de los problemas de accesibilidad nuevos que encuentre la revisión
- Inventario de scripts del checkout (módulo de integridad)

### Pro

**US$199**/mes

- Todo lo del Plus
- 4 horas de cambios al mes
- Revisión manual trimestral de accesibilidad (teclado y lector de pantalla) de los recorridos clave
- Respuesta en 8 horas laborables

Montaje único: US$150.

## Lo que no incluye

- Cobertura 24/7: las alertas se atienden de lunes a viernes, 08:00–18:00 (UTC-4).
- Pruebas de intrusión o escaneo de puertos: solo revisiones pasivas, con su autorización.
- Rediseños, redacción de contenidos ni hosting.
- Garantías: el plan baja el riesgo; las revisiones automáticas de accesibilidad encuentran solo una parte de los problemas.

## Módulo de integridad del checkout (Plus y Pro)

Inventario de los scripts de sus páginas de pago, con la razón escrita de cada uno, una CSP en modo informe y avisos cuando aparece un script nuevo. Sirve sobre todo a tiendas con checkout propio; si redirige a Stripe o PayPal, los requisitos de scripts de PCI en general no aplican (FAQ 1588 del PCI SSC). No es una evaluación PCI. [PCI SSC FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/)

## Véalo funcionando

Panel multi-sitio

- [Informe de ejemplo (PDF, español)](https://n09-plan-cuidado-web.vercel.app/muestras/informe-demo-es.pdf)
- [Sample monthly report (PDF, English)](https://n09-plan-cuidado-web.vercel.app/muestras/informe-demo-en.pdf)
- [Panel multi-sitio](https://n09-plan-cuidado-web.vercel.app/muestras/panel.html)
- [Caso técnico (PP26)](https://pp26-plan-cuidado-web.vercel.app/es/)

## Contrato

[Contrato del plan de cuidado (ES/EN)](https://n09-plan-cuidado-web.vercel.app/docs/CONTRATO.md)

## Preguntas

### ¿Solo WordPress?

WordPress es donde más está automatizado hoy. Otros sitios (Next.js, estáticos) tienen copias, vigilancia, accesibilidad y seguridad; las actualizaciones dependen de cómo esté hecho el sitio.

### ¿Dónde están las copias?

Fuera de su servidor web, cifradas, durante 30 días. Puede pedir cualquiera.

### ¿Y si la web se cae de noche?

No hay 24/7, y lo digo desde el principio. Las alertas se atienden desde las 08:00 (UTC-4) en días hábiles; el Pro responde en 8 horas laborables.

### ¿Cuánto cuesta al mes un plan de cuidado web con revisión de accesibilidad?

El Básico cuesta US$79 al mes, el Plus US$129 al mes y el Pro US$199 al mes, con un montaje único de US$150.

### ¿Qué incluye el plan de cuidado web Básico de US$79 al mes?

Copias diarias fuera del servidor con restauración probada cada mes, actualizaciones primero en staging con vuelta atrás automática, vigilancia de disponibilidad y TLS, revisión semanal de accesibilidad (axe, WCAG 2.2 AA) de plantillas clave, seguridad pasiva y DMARC, informe mensual ES/EN y 30 minutos de cambios.

### ¿Qué pasa si una actualización de un plugin de WordPress rompe mi web con el plan de cuidado?

Las actualizaciones van primero a staging, así que si algo se rompe ahí, producción no se toca. Si producción se rompe al actualizar, vuelve sola a la copia anterior; en el sitio demo tardó 63,0 segundos.

### ¿El plan de cuidado corrige los problemas de accesibilidad o solo los informa?

El Básico los informa con la revisión semanal. El Plus y el Pro incluyen la corrección de los problemas nuevos que encuentre la revisión, y el Pro suma una revisión manual trimestral con teclado y lector de pantalla. Las revisiones automáticas encuentran solo una parte de los problemas.

### ¿El inventario de scripts del checkout es una evaluación PCI para mi tienda en línea?

No, no es una evaluación PCI. Es un inventario de los scripts de sus páginas de pago con la razón de cada uno, una CSP en modo informe y avisos de scripts nuevos, incluido en Plus y Pro. Si redirige a Stripe o PayPal, los requisitos de scripts de PCI en general no aplican.

### ¿El plan de cuidado web incluye pruebas de intrusión, rediseños o hosting?

No. Las revisiones de seguridad son solo pasivas y con su autorización; no incluye pruebas de intrusión, escaneo de puertos, rediseños, redacción de contenidos ni hosting.

### ¿Qué trae el plan de cuidado web Plus de US$129 al mes que no tenga el Básico?

Todo lo del Básico más 2 horas de cambios al mes, la corrección de los problemas de accesibilidad nuevos que encuentre la revisión semanal y el módulo de inventario de scripts del checkout.

### ¿Qué añade el plan de cuidado Pro de US$199 al mes sobre el Plus?

4 horas de cambios al mes, una revisión manual trimestral de accesibilidad de los flujos clave con teclado y lector de pantalla, y primera respuesta en 8 horas laborables.

### ¿Para qué es el montaje único de US$150 del plan de cuidado web?

Se cobra una sola vez al empezar, además de la cuota mensual, para meter su sitio en el ciclo de copias, staging, vigilancia e informes.

### ¿En cuánto tiempo responde a un problema según el plan de cuidado?

En días hábiles, de lunes a viernes de 08:00 a 18:00 UTC-4: primera respuesta en 48 horas en el Básico, 24 horas en el Plus y 8 horas laborables en el Pro.

### ¿Las horas de cambios que no uso en el plan de cuidado se pasan al mes siguiente?

No. Los 30 minutos, 2 horas o 4 horas de cambios son por mes y no se acumulan.

### ¿Cuánto cuesta el trabajo extra si me paso de las horas de cambios del plan?

El trabajo adicional cuesta US$45 la hora y solo se hace con su aprobación previa.

### ¿Puedo cancelar el plan de cuidado web mensual cuando quiera?

Sí, el plan es mensual y cualquiera de las partes puede cancelarlo con 30 días de aviso.

### ¿Qué pasa con mi web y las copias cuando cancelo el plan de cuidado?

Recibe la última copia y se retiran todos mis accesos a su sitio.

### ¿Cuánto tiempo se guardan las copias de seguridad de la web?

30 días, cifradas y guardadas fuera de su servidor web.

### ¿Por qué probar cada mes la restauración de una copia en vez de solo hacer copias?

Porque una copia que nunca se restauró puede fallar justo cuando la necesita. Cada mes se restaura una en una copia de staging y se revisa página por página; en el sitio demo tardó 1,17 minutos con las mismas páginas y entradas.

### ¿Qué es un sitio de staging y por qué las actualizaciones de WordPress deben ir ahí primero?

Staging es una copia privada de su sitio. Actualizar ahí primero muestra si un plugin o un tema rompe algo antes de que lo vean sus visitantes.

### ¿Las actualizaciones mayores de tema o framework de WordPress están incluidas en el plan de cuidado?

No. Los cambios de versión mayor, como pasar a un framework de tema nuevo, se presupuestan aparte; las actualizaciones normales sí están incluidas.

### ¿Qué accesos necesita a mi web y a mi hosting para el plan de cuidado?

Una cuenta de administrador propia con MFA y, si se puede, acceso al servidor, SFTP o panel del hosting. Las credenciales se comparten solo por gestor de contraseñas.

### ¿Qué revisa la revisión semanal de accesibilidad del plan de cuidado?

Una revisión automática con axe contra WCAG 2.2 AA de sus plantillas clave, como la portada, las páginas de producto o servicio y los formularios. Detecta una parte de los problemas, no todos.

### ¿Por qué aparecen problemas de accesibilidad nuevos si mi web ya pasó una auditoría?

Cada actualización de plugin, tema o contenido puede cambiar el código. Un botón nuevo sin etiqueta o un cambio de contraste deshace el trabajo anterior, por eso la revisión corre cada semana.

### ¿Una revisión automática de accesibilidad con axe encuentra todos los problemas de WCAG?

No. Las herramientas automáticas encuentran solo una parte; cosas como el recorrido con teclado o la experiencia con lector de pantalla necesitan a una persona, por eso el Pro suma una revisión manual trimestral.

### ¿Qué añade WCAG 2.2 frente a WCAG 2.1?

WCAG 2.2 mantiene la 2.1 y suma criterios como foco no oculto, tamaño mínimo del objetivo, alternativas al arrastre, ayuda coherente, entrada redundante y autenticación accesible, y retira el 4.1.1 Análisis.

### ¿Qué mira la revisión pasiva de seguridad de mi web?

Disponibilidad, TLS, cabeceras de seguridad, archivos expuestos públicamente y DMARC, sin atacar el sitio. En el sitio demo encontró 5 cabeceras faltantes y 2 archivos expuestos.

### ¿Qué diferencia hay entre una revisión pasiva de seguridad y una prueba de intrusión?

La revisión pasiva solo mira lo que el sitio ya muestra en público, como cabeceras, configuración TLS y archivos expuestos. Una prueba de intrusión intenta entrar de forma activa y no forma parte del plan.

### ¿Por qué un plan de cuidado web revisa DMARC si eso es del correo?

Porque su dominio sirve para las dos cosas. DMARC dice a los proveedores de correo qué hacer con los mensajes que suplantan su dominio, y un registro roto o ausente facilita la suplantación.

### ¿De qué me avisa la vigilancia de disponibilidad y TLS?

De que el sitio está caído o de que hay un problema con el TLS de su HTTPS, como un vencimiento cercano. Las alertas se atienden en el horario de cobertura.

### ¿Cómo es el informe mensual del plan de cuidado web?

Una página en lenguaje claro, en inglés o en español, con copias y prueba de restauración, actualizaciones, disponibilidad y hallazgos de accesibilidad y seguridad. En la página hay informes de ejemplo en PDF en los dos idiomas.

### Gestiono varias webs de clientes. ¿Hay una vista de todas en un solo lugar?

Sí, hay un panel multi-sitio; puede abrir una demo desde la página.

### ¿El sitio demo de la bitácora del plan de cuidado es un cliente real?

No. Clínica Veterinaria Sosúa es un WordPress de demostración; la bitácora muestra un ciclo real de mantenimiento corrido sobre él el 2026-12-02, no datos de un cliente.

### ¿Cómo fue un ciclo real de actualización en el WordPress de demostración?

La restauración se probó en 1,17 minutos, una actualización que rompía staging nunca llegó a producción, otra que rompía producción volvió atrás en 63,0 segundos y una normal pasó por staging, prueba y producción.

### ¿Cómo se sabe si una actualización rompió la web en vivo?

Después de cada actualización, producción pasa una prueba de humo. Si falla, el sitio vuelve a la copia hecha justo antes de actualizar.

### ¿Necesito un plan de cuidado si a mi web le acaban de hacer una auditoría de accesibilidad o un arreglo de seguridad?

Es justo cuando más sirve: lo difícil después de una auditoría o un arreglo es mantenerlo, porque cada actualización de plugin o tema puede deshacerlo. El plan lo vigila cada semana.

### ¿A quién le sirve el inventario de scripts del checkout?

Sobre todo a tiendas con checkout propio, como WooCommerce a medida o Magento. Si su tienda redirige a Stripe o PayPal para pagar, es mucho menos relevante.

### ¿Qué piden los requisitos 6.4.3 y 11.6.1 de PCI DSS 4.0 sobre los scripts de la página de pago?

En resumen, el 6.4.3 pide inventariar y justificar los scripts de las páginas de pago y confirmar que están autorizados, y el 11.6.1 pide detectar cambios no autorizados en esas páginas. Cómo le aplican lo decide su QSA o su procesador.

### ¿Qué dice la FAQ 1588 del PCI SSC sobre las tiendas que redirigen a Stripe o PayPal?

Aclaró que las tiendas con redirección completa al procesador en general no están sujetas a los requisitos de scripts de la página de pago, y que las que usan el iframe del procesador pueden apoyarse en la confirmación de este.

### ¿Qué es una Content Security Policy en modo informe y por qué empezar por ahí?

Es una CSP que informa qué scripts se bloquearían sin bloquear nada. Empezar así muestra lo que de verdad carga su checkout antes de que una regla pueda romper un pago.

### ¿Qué pasa cuando aparece un script nuevo en la página de pago?

Le llega un aviso. Cada script de las páginas de pago tiene una razón escrita, así que uno nuevo o cambiado salta a la vista y se justifica o se retira.

### ¿El plan de cuidado incluye redactar contenido o rediseñar mi web?

No. La redacción de contenidos y los rediseños quedan fuera del plan; las horas de cambios mensuales cubren ajustes pequeños.

### ¿El hosting está incluido en el precio mensual del plan de cuidado?

No. El hosting y las licencias de software los paga usted aparte.

### ¿Un plan de cuidado puede evitar todos los hackeos y caídas?

No. El plan baja el riesgo con copias probadas, actualizaciones en staging y revisiones semanales, pero ningún plan puede evitar todos los incidentes.

### ¿El plan de cuidado web es asesoría legal sobre leyes de accesibilidad como la ADA?

No. Es mantenimiento y vigilancia técnica; no incluye asesoría legal. Para preguntas legales, consulte a un abogado.

### ¿Qué responsabilidad asume en el contrato del plan de cuidado web?

Se limita a lo pagado en los 3 meses anteriores a una reclamación, sin daños indirectos. Usted también conserva sus propias copias del contenido.

### ¿Puedo leer el contrato del plan de cuidado antes de contratarlo?

Sí. El contrato está publicado en la página en inglés y español; es una plantilla para revisar con su abogado.

### ¿Cómo pago el plan de cuidado web?

Con el pago seguro de Creem que está en la página: el montaje de US$150 y el plan mensual. Creem es el comerciante registrado y se encarga de impuestos y facturas.

### ¿Puedo recibir los informes y el soporte del plan de cuidado en español?

Sí. Los informes y la comunicación están disponibles en español o en inglés, según prefiera su equipo.

### ¿Vale la pena un plan de cuidado frente a activar las actualizaciones automáticas de WordPress?

Las actualizaciones automáticas aplican los cambios directo en el sitio en vivo. El plan las prueba antes en staging, vuelve atrás solo si producción se rompe y suma copias probadas y revisiones semanales de accesibilidad y seguridad.

### ¿Dónde puedo ver los detalles técnicos de cómo funciona la automatización del plan de cuidado?

En el caso técnico PP26 enlazado desde la página, que corre el ciclo completo sobre el WordPress de demostración.

### ¿Qué son los archivos expuestos de una web y por qué importan?

Son archivos a los que cualquiera puede llegar y que no deberían ser públicos, como copias viejas, registros o archivos de configuración. Pueden filtrar información útil para un atacante, por eso la revisión pasiva los señala.

### ¿Necesita mi permiso antes de hacer revisiones de seguridad en mi web?

Sí. El contrato deja constancia de que usted es dueño o controla el sitio y autoriza las revisiones pasivas; no se hace nada más allá de eso.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [Website care plan · setup · US$150](https://www.creem.io/payment/prod_6Wzq4Uqwpcn2kM5jOEYWcD)
- [Website care plan · Basic · US$79/mes](https://www.creem.io/payment/prod_5dkM2SV4eoQmEe5S8zFbfb)
- [Website care plan · Plus · US$129/mes](https://www.creem.io/payment/prod_3iSJAW8AEVgmAzKOoaiFXX)
- [Website care plan · Pro · US$199/mes](https://www.creem.io/payment/prod_qhrgKFquKDPHLj7N1HjQJ)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
