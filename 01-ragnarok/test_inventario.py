import json
from pathlib import Path
import tempfile
import unittest

from inventario import demo, inventariar


class InventarioTest(unittest.TestCase):
    def test_demo_cuenta_ids_distintos_y_listas(self):
        resultado = demo()
        self.assertEqual(resultado["catalogos_json"], 2)
        self.assertEqual(resultado["identificadores_distintos"], 3)
        self.assertEqual(resultado["elementos_en_listas"]["profiles"], 1)
        self.assertEqual(resultado["elementos_en_listas"]["costs"], 1)

    def test_repetidos_y_anidados(self):
        with tempfile.TemporaryDirectory() as carpeta:
            Path(carpeta, "a.json").write_text(json.dumps({
                "id": "uno", "hijos": [{"id": "uno"}, {"id": 2}, {"id": True}],
            }), encoding="utf-8")
            self.assertEqual(inventariar(carpeta)["identificadores_distintos"], 2)

    def test_rechaza_carpeta_vacia(self):
        with tempfile.TemporaryDirectory() as carpeta:
            with self.assertRaises(ValueError):
                inventariar(carpeta)

    def test_rechaza_json_invalido(self):
        with tempfile.TemporaryDirectory() as carpeta:
            Path(carpeta, "a.json").write_text("{", encoding="utf-8")
            with self.assertRaises(ValueError):
                inventariar(carpeta)


if __name__ == "__main__":
    unittest.main()

