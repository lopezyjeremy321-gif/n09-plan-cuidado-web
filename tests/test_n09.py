"""Pruebas de N9: contraste, planes coherentes con el prompt, bitácora = resultados reales de PP26, palabras prohibidas, datos privados."""
import json
import re
import unittest
from pathlib import Path

from plan.planes import MONTAJE, PLANES

ROOT = Path(__file__).resolve().parent.parent
PP26 = ROOT.parent / "pp26-plan-cuidado-web" / "verificacion" / "resultados.json"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#16201c", "#f3f6f4"), "apagado": ("#46524c", "#ffffff"), "apagado en papel": ("#46524c", "#f3f6f4"), "enlace": ("#16694f", "#f3f6f4"), "enlace en tarjeta": ("#16694f", "#ffffff"),
         "peligro": ("#a3201a", "#ffffff"), "héroe": ("#eef6f2", "#0f2a22"), "héroe apagado": ("#c2d6cd", "#0f2a22"), "registro": ("#8fe3c3", "#0f2a22"), "bitácora texto": ("#eef6f2", "#1f4a3d"),
         "bitácora ok": ("#8fe3c3", "#1f4a3d"), "bitácora mal": ("#ff9a8a", "#1f4a3d"), "bitácora nota": ("#c2d6cd", "#163a2f"), "botón": ("#0f2a22", "#8fe3c3"),
         "oscuro texto": ("#edf4f0", "#0b1411"), "oscuro tarjeta": ("#edf4f0", "#121d19"), "oscuro apagado": ("#c3d0c9", "#121d19"), "oscuro enlace": ("#8fe3c3", "#0b1411"),
         "oscuro enlace tarjeta": ("#8fe3c3", "#121d19"), "oscuro peligro": ("#ff9e96", "#121d19"), "oscuro héroe": ("#eef6f2", "#081a14")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Planes(unittest.TestCase):
    def test_precios_del_prompt(self):
        self.assertEqual((MONTAJE, [p["precio"] for p in PLANES]), (150, [79, 129, 199]))
        self.assertEqual([p["horas"] for p in PLANES], sorted(p["horas"] for p in PLANES))
        self.assertTrue(all(p["respuesta_h"] >= 8 for p in PLANES))          # nada de 24/7


class Bitacora(unittest.TestCase):
    def test_pagina_usa_los_resultados_reales(self):
        if not PP26.exists() or not (ROOT / "site" / "es" / "plan-de-cuidado" / "index.html").exists():
            self.skipTest("falta pp26 o el sitio")
        r = json.loads(PP26.read_text(encoding="utf-8"))
        h = (ROOT / "site" / "es" / "plan-de-cuidado" / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'{r["restauracion"]["minutos"]}'.replace(".", ","), h)
        self.assertIn(str(r["actualizacion_fallo_prod"]["vuelta_atras_s"]).replace(".", ","), h)
        self.assertIn(r["fecha"], h)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "plan"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            self.assertNotIn("luisfeliz073", t, p.name)
            self.assertNotIn("lopezyjeremy321@gmail", t, p.name)


if __name__ == "__main__":
    unittest.main()
