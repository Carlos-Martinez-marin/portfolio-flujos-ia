import tempfile
import unittest
from datetime import date
from pathlib import Path

from boveda import audit_links, next_review_date, parse_frontmatter
from puente import DEMO_DIR, archivar, preparar


class BovedaTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_frontmatter(self):
        props = parse_frontmatter("---\nsintetico: true\npaso: 2\netiquetas: [uno, dos]\n---\nTexto")
        self.assertIs(props["sintetico"], True)
        self.assertEqual(props["paso"], 2)
        self.assertEqual(props["etiquetas"], ["uno", "dos"])

    def test_enlaces_y_bloques_de_codigo(self):
        (self.root / "Inicio.md").write_text(
            "# Inicio\n[[Tema|tema]] [[Falta]]\n~~~\n[[No contar]]\n~~~\n", encoding="utf-8")
        (self.root / "Tema.md").write_text("# Tema\n", encoding="utf-8")
        count, issues = audit_links(self.root)
        self.assertEqual(count, 2)
        self.assertEqual([x.target for x in issues], ["Falta"])

    def test_repasos(self):
        base = date(2026, 12, 22)
        self.assertEqual(next_review_date(base, 1, "correcto"), date(2026, 12, 25))
        self.assertEqual(next_review_date(base, 4, "fallo"), date(2026, 12, 23))

    def test_puente_archiva_solo_nota_sintetica(self):
        (self.root / DEMO_DIR).mkdir()
        relative = DEMO_DIR / "Unidad.md"
        source = self.root / relative
        source.write_text("---\nsintetico: true\n---\n# Unidad\n", encoding="utf-8")
        before = source.read_bytes()
        self.assertIn("Unidad.md", preparar(self.root, relative, "tutoria"))
        output = archivar(self.root, relative, "tutoria", "Respuesta de prueba")
        self.assertTrue((self.root / output).is_file())
        self.assertEqual(source.read_bytes(), before)
        source.write_text("---\nsintetico: false\n---\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            preparar(self.root, relative, "tutoria")
        with self.assertRaises(ValueError):
            preparar(self.root, Path("../Unidad.md"), "tutoria")

    def test_respuesta_vacia_y_modo_invalido(self):
        (self.root / DEMO_DIR).mkdir()
        relative = DEMO_DIR / "Unidad.md"
        (self.root / relative).write_text("---\nsintetico: true\n---\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            archivar(self.root, relative, "tutoria", " ")
        with self.assertRaises(ValueError):
            preparar(self.root, relative, "otro")


if __name__ == "__main__":
    unittest.main()

