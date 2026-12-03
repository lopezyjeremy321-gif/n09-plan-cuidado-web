"""Genera site/: /care-plan/ (EN, también en /) y /es/plan-de-cuidado/ (ES, también en /es/). La firma es la bitácora del ÚLTIMO
ciclo real del sitio demo de PP26 (leída de ../pp26-plan-cuidado-web/verificacion/resultados.json). Incluye planes, qué no
incluye, el módulo de integridad del checkout, el informe de ejemplo, el panel multi-sitio y el contrato. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from plan.planes import MONTAJE, PLANES  # noqa: E402

PP26 = ROOT.parent / "pp26-plan-cuidado-web"
SITE = ROOT / "site"
URL = "https://n09-plan-cuidado-web.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n09-plan-cuidado-web"
CASO = "https://pp26-plan-cuidado-web.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape

T = {
    "en": {"path": "/care-plan/", "other": "/es/plan-de-cuidado/", "ol": "Español", "title": "Website care plan with accessibility and security monitoring",
           "desc": "A monthly website care plan that also watches accessibility: tested backups, updates in staging with automatic rollback, uptime and TLS checks, weekly axe scans, passive security and DMARC checks, and a plain-language report in English or Spanish.",
           "skip": "Skip to content", "tag": "N9 · Care plan", "reg": "Backups · updates · accessibility · security",
           "h1": "Your site keeps working, keeps being accessible, and you get a report you can read.",
           "hero": "After an accessibility audit or a security fix, the hard part is keeping it that way: every plugin or theme update can undo it. I back up daily and test the restore every month, update in a copy first with automatic rollback, and check accessibility and security every week. In English or Spanish.",
           "cta": "See the plans", "cta2": "Book 15 minutes",
           "bit_h": "Last real cycle on the demo site", "bit_n": "Demo WordPress site “Clínica Veterinaria Sosúa (demo)”, run on {f}.",
           "bit": {"rest": "Restore tested in staging: {m} min, same pages and posts", "fs": "Update that broke staging: production was not touched", "fp": "Update that broke production: rolled back automatically in {s} s",
                   "un": "Normal update: staging, tested, then production ({c})", "acc": "Accessibility scan: {n} issues found ({g} serious)", "seg": "Passive security: {c} missing headers, {a} exposed files"},
           "como_h": "What happens every month", "como": ["Daily backups stored off the web server; once a month one is restored in a staging copy and checked page by page.", "Updates go to staging first. If something breaks there, production isn't touched. If production breaks after updating, it's rolled back to the previous backup automatically.", "Uptime and TLS checks; weekly accessibility scan (axe, WCAG 2.2 AA) of your key templates; passive security and DMARC checks.", "A one-page monthly report in plain language, in English or Spanish."],
           "planes_h": "Plans", "mes": "/month", "montaje": f"One-time setup: US${MONTAJE}.",
           "no_h": "What's not included", "no": ["24/7 coverage: alerts are handled Monday–Friday, 08:00–18:00 (UTC-4).", "Penetration testing or port scans: only passive checks, with your authorization.", "Redesigns, content writing or hosting fees.", "Guarantees: the plan lowers risk; automated accessibility scans find only part of the issues."],
           "mod_h": "Checkout integrity module (Plus and Pro)", "mod": "An inventory of the scripts on your payment pages, with a written reason for each, a report-only CSP and alerts when a new script appears. Mostly useful for stores with their own checkout; if you redirect to Stripe or PayPal, PCI's script requirements generally don't apply (PCI SSC FAQ 1588). Not a PCI assessment.",
           "dem_h": "See it working", "dem": [("Sample monthly report (PDF, English)", "/muestras/informe-demo-en.pdf"), ("Informe de ejemplo (PDF, español)", "/muestras/informe-demo-es.pdf"), ("Multi-site dashboard", "/muestras/panel.html"), ("Technical case study (PP26)", CASO + "/")],
           "docs_h": "Contract", "doc": "Care plan agreement (EN/ES)",
           "faq_h": "Questions", "faq": [("Only WordPress?", "WordPress is where most of this is automated today. Other sites (Next.js, static) get backups, monitoring, accessibility and security checks; updates depend on how the site is built."),
                                         ("Where are the backups?", "Outside your web server, encrypted, for 30 days. You can ask for any of them."),
                                         ("What if my site goes down at night?", "There's no 24/7 coverage, and I say so up front. Alerts are handled from 08:00 (UTC-4) on business days; Pro answers within 8 working hours.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/plan-de-cuidado/", "other": "/care-plan/", "ol": "English", "title": "Plan de cuidado web con monitoreo de accesibilidad y seguridad",
           "desc": "Un plan mensual de cuidado web que también vigila la accesibilidad: copias con restauración probada, actualizaciones en staging con vuelta atrás automática, disponibilidad y TLS, revisión semanal con axe, revisión pasiva de seguridad y DMARC, e informe en lenguaje claro en español o inglés.",
           "skip": "Saltar al contenido", "tag": "N9 · Plan de cuidado", "reg": "Copias · actualizaciones · accesibilidad · seguridad",
           "h1": "Su web sigue funcionando, sigue siendo accesible, y recibe un informe que se entiende.",
           "hero": "Después de una auditoría de accesibilidad o un arreglo de seguridad, lo difícil es que siga así: cada actualización de un plugin o del tema puede deshacerlo. Hago copias diarias y pruebo la restauración cada mes, actualizo primero en una copia con vuelta atrás automática, y reviso accesibilidad y seguridad cada semana. En español o inglés.",
           "cta": "Ver los planes", "cta2": "Agenda 15 minutos",
           "bit_h": "Último ciclo real del sitio demo", "bit_n": "Sitio WordPress de demostración «Clínica Veterinaria Sosúa (demo)», ejecutado el {f}.",
           "bit": {"rest": "Restauración probada en staging: {m} min, mismas páginas y entradas", "fs": "Actualización que rompía staging: producción no se tocó", "fp": "Actualización que rompía producción: vuelta atrás automática en {s} s",
                   "un": "Actualización normal: staging, prueba y producción ({c})", "acc": "Revisión de accesibilidad: {n} problemas encontrados ({g} graves)", "seg": "Seguridad pasiva: faltan {c} cabeceras, {a} archivos expuestos"},
           "como_h": "Qué pasa cada mes", "como": ["Copias diarias guardadas fuera del servidor web; una vez al mes se restaura una en una copia de staging y se comprueba página por página.", "Las actualizaciones van primero a staging. Si algo se rompe ahí, producción no se toca. Si producción se rompe al actualizar, vuelve sola a la copia anterior.", "Disponibilidad y TLS; revisión semanal de accesibilidad (axe, WCAG 2.2 AA) de sus plantillas clave; revisión pasiva de seguridad y de DMARC.", "Un informe mensual de una página en lenguaje claro, en español o inglés."],
           "planes_h": "Planes", "mes": "/mes", "montaje": f"Montaje único: US${MONTAJE}.",
           "no_h": "Lo que no incluye", "no": ["Cobertura 24/7: las alertas se atienden de lunes a viernes, 08:00–18:00 (UTC-4).", "Pruebas de intrusión o escaneo de puertos: solo revisiones pasivas, con su autorización.", "Rediseños, redacción de contenidos ni hosting.", "Garantías: el plan baja el riesgo; las revisiones automáticas de accesibilidad encuentran solo una parte de los problemas."],
           "mod_h": "Módulo de integridad del checkout (Plus y Pro)", "mod": "Inventario de los scripts de sus páginas de pago, con la razón escrita de cada uno, una CSP en modo informe y avisos cuando aparece un script nuevo. Sirve sobre todo a tiendas con checkout propio; si redirige a Stripe o PayPal, los requisitos de scripts de PCI en general no aplican (FAQ 1588 del PCI SSC). No es una evaluación PCI.",
           "dem_h": "Véalo funcionando", "dem": [("Informe de ejemplo (PDF, español)", "/muestras/informe-demo-es.pdf"), ("Sample monthly report (PDF, English)", "/muestras/informe-demo-en.pdf"), ("Panel multi-sitio", "/muestras/panel.html"), ("Caso técnico (PP26)", CASO + "/es/")],
           "docs_h": "Contrato", "doc": "Contrato del plan de cuidado (ES/EN)",
           "faq_h": "Preguntas", "faq": [("¿Solo WordPress?", "WordPress es donde más está automatizado hoy. Otros sitios (Next.js, estáticos) tienen copias, vigilancia, accesibilidad y seguridad; las actualizaciones dependen de cómo esté hecho el sitio."),
                                         ("¿Dónde están las copias?", "Fuera de su servidor web, cifradas, durante 30 días. Puede pedir cualquiera."),
                                         ("¿Y si la web se cae de noche?", "No hay 24/7, y lo digo desde el principio. Las alertas se atienden desde las 08:00 (UTC-4) en días hábiles; el Pro responde en 8 horas laborables.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def bitacora(lang, t, r) -> str:
    demo = r["sitios"][0]
    rs, fs, fp, un = r["restauracion"], r["actualizacion_fallo_staging"], r["actualizacion_fallo_prod"], r["actualizacion_normal"]
    acc, seg = demo["accesibilidad"], demo["seguridad"]
    cambios = ", ".join(f'{c["plugin"]} {c["de"]}→{c["a"]}' for c in un.get("prod_cambios", []))
    filas = [(rs["exito"], t["bit"]["rest"].format(m=rs["minutos"]).replace(".", "," if lang == "es" else ".")),
             (fs["resultado"] == "bloqueado_en_staging" and fs["prod_intacto"], t["bit"]["fs"]),
             (fp["resultado"] == "vuelta_atras", t["bit"]["fp"].format(s=str(fp.get("vuelta_atras_s")).replace(".", "," if lang == "es" else "."))),
             (un["resultado"] == "actualizado", t["bit"]["un"].format(c=cambios)),
             (acc["nodos_por_impacto"]["critical"] + acc["nodos_por_impacto"]["serious"] == 0, t["bit"]["acc"].format(n=acc["total_nodos"], g=acc["nodos_por_impacto"]["critical"] + acc["nodos_por_impacto"]["serious"])),
             (not seg["cabeceras_que_faltan"] and not seg["archivos_expuestos"], t["bit"]["seg"].format(c=len(seg["cabeceras_que_faltan"]), a=len(seg["archivos_expuestos"])))]
    lis = "".join(f'<li><span class="m {"ok" if ok else "mal"}" aria-hidden="true">{"✓" if ok else "!"}</span><span class="t"><span class="sr">{"OK" if ok else ("Revisar" if lang == "es" else "Review")}: </span>{E(x)}</span></li>' for ok, x in filas)
    return f'<div class="bitacora"><h2>{t["bit_h"]}</h2><ol>{lis}</ol><p class="n">{E(t["bit_n"].format(f=r["fecha"]))}</p></div>'


def page(lang: str, r: dict) -> str:
    t, es = T[lang], lang == "es"
    planes = "".join(f'<div class="plan"><h3>{E(p["nombre"][lang])}</h3><p class="precio"><b>US${p["precio"]}</b>{t["mes"]}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in p["incluye"][lang])}</ul></div>' for p in PLANES)
    dem = "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in t["dem"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}/care-plan/"><link rel="alternate" hreflang="es" href="{URL}/es/plan-de-cuidado/"><meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:image" content="{URL}/og.png"><meta name="theme-color" content="#0f2a22"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><div><p class="registro">{t["reg"]}</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#planes">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div>{bitacora(lang, t, r)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-como"><h2 id="h-como">{t["como_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["como"])}</ol></section>
<section id="planes" aria-labelledby="h-planes"><h2 id="h-planes">{t["planes_h"]}</h2><div class="planes">{planes}</div><p>{E(t["montaje"])}</p></section>
<section aria-labelledby="h-no"><h2 id="h-no">{t["no_h"]}</h2><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-mod"><h2 id="h-mod">{t["mod_h"]}</h2><p class="lead">{E(t["mod"])} <a href="https://www.pcisecuritystandards.org/faqs/1588/">PCI SSC FAQ 1588</a></p></section>
<section aria-labelledby="h-dem"><h2 id="h-dem">{t["dem_h"]}</h2><figure><img src="/muestras/panel.png" alt="" width="1280" height="420" loading="lazy"><figcaption>{E(t["dem"][2][0])}</figcaption></figure><ul class="descargas">{dem}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><p><a href="/docs/CONTRATO.md">{t["doc"]}</a></p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer></body></html>"""



def _panel_sin_inline(origen, destino, css, href):
    """Copia el panel moviendo su <style> a un .css: la CSP del sitio (style-src 'self') bloquea estilos en línea."""
    import re as _re
    html = origen.read_text(encoding="utf-8")
    bloques = _re.findall(r"<style[^>]*>(.*?)</style>", html, _re.S)
    css.write_text("\n".join(bloques), encoding="utf-8")
    html = _re.sub(r"<style[^>]*>.*?</style>", "", html, flags=_re.S).replace("</head>", f'<link rel="stylesheet" href="{href}"></head>', 1)
    destino.write_text(html, encoding="utf-8")

def main():
    r = json.loads((PP26 / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/plan-de-cuidado", "care-plan", "docs", "muestras"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    shutil.copy(ROOT / "negocio" / "CONTRATO.md", SITE / "docs" / "CONTRATO.md")
    for l in ("es", "en"):
        shutil.copy(PP26 / "informes" / f"informe-demo-{l}.pdf", SITE / "muestras" / f"informe-demo-{l}.pdf")
    _panel_sin_inline(PP26 / "panel" / "index.html", SITE / "muestras" / "panel.html", SITE / "muestras" / "panel.css", "/muestras/panel.css")
    shutil.copy(PP26 / "docs" / "capturas" / "panel.png", SITE / "muestras" / "panel.png")
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for lang, rutas in (("en", ("", "care-plan")), ("es", ("es", "es/plan-de-cuidado"))):
        for ruta in rutas:
            (SITE / ruta / "index.html").write_text(page(lang, r), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/care-plan/", "/es/plan-de-cuidado/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
