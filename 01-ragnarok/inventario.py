"""Cuenta identificadores y tipos de estructuras JSON sin imprimir su contenido."""
import argparse
import json
from collections import Counter
from pathlib import Path
import tempfile

TIPOS = ("characteristics", "conditions", "costs", "profiles", "selectionEntries")


def inventariar(carpeta):
    carpeta = Path(carpeta)
    if not carpeta.is_dir():
        raise ValueError("La ruta debe ser una carpeta existente.")
    archivos = sorted(carpeta.rglob("*.json"))
    if not archivos:
        raise ValueError("No se encontraron archivos JSON.")
    ids = set()
    tipos = Counter()
    for archivo in archivos:
        pila = [json.loads(archivo.read_text(encoding="utf-8-sig"))]
        while pila:
            objeto = pila.pop()
            if isinstance(objeto, dict):
                identificador = objeto.get("id")
                if isinstance(identificador, (str, int)) and not isinstance(identificador, bool):
                    ids.add(str(identificador))
                for clave, valor in objeto.items():
                    if clave in TIPOS and isinstance(valor, list):
                        tipos[clave] += len(valor)
                    if isinstance(valor, (dict, list)):
                        pila.append(valor)
            elif isinstance(objeto, list):
                pila.extend(objeto)
    return {
        "catalogos_json": len(archivos),
        "identificadores_distintos": len(ids),
        "elementos_en_listas": {tipo: tipos[tipo] for tipo in TIPOS},
    }


def demo():
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta)
        (ruta / "a.json").write_text(json.dumps({
            "id": "a", "profiles": [{"id": "b"}],
            "selectionEntries": [{"id": "c", "costs": [{"value": 10}]}],
        }), encoding="utf-8")
        (ruta / "b.json").write_text(json.dumps({"id": "b"}), encoding="utf-8")
        return inventariar(ruta)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    opciones = parser.add_mutually_exclusive_group(required=True)
    opciones.add_argument("--ruta", type=Path)
    opciones.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    try:
        resultado = demo() if args.demo else inventariar(args.ruta)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error de inventario: {error}\n")
    print(json.dumps(resultado, ensure_ascii=False, indent=2))

