import tempfile
import unittest
from pathlib import Path

from qa_entrega import comparar, huella, indexar, verificar


class QATests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "catalogo.json"
        self.file.write_text('{"valor":1}', encoding="utf-8")
        self.manifest = {"archivos": [{"ruta": self.file.name, "sha256": huella(self.file)}]}

    def test_comparacion(self):
        result = comparar([{"id": "A", "valor": 1}, {"id": "B"}],
                          [{"id": "A", "valor": 2}, {"id": "C"}])
        self.assertEqual(result, {"altas": ["C"], "bajas": ["B"], "cambios": ["A"]})

    def test_ids_duplicados(self):
        with self.assertRaises(ValueError):
            indexar([{"id": "A"}, {"id": " A "}])

    def test_integridad_y_alteracion(self):
        self.assertTrue(verificar(self.root, self.manifest)["ok"])
        self.file.write_text("cambio", encoding="utf-8")
        self.assertEqual(verificar(self.root, self.manifest)["alterados"], ["catalogo.json"])

    def test_ausentes_y_extras(self):
        self.file.unlink()
        (self.root / "extra.txt").write_text("extra", encoding="utf-8")
        result = verificar(self.root, self.manifest)
        self.assertFalse(result["ok"])
        self.assertEqual(result["faltantes"], ["catalogo.json"])
        self.assertEqual(result["extras"], ["extra.txt"])

    def test_rutas_y_duplicados(self):
        for name in ("../escape", "/absoluta", "C:\\escape", "a//b"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                verificar(self.root, {"archivos": [{"ruta": name, "sha256": "0" * 64}]})
        with self.assertRaises(ValueError):
            verificar(self.root, {"archivos": self.manifest["archivos"] * 2})


if __name__ == "__main__":
    unittest.main()

