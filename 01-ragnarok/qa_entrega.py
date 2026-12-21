"""Comprobaciones locales para una entrega sintética, sin firma ni publicación."""

import argparse
import hashlib
import json
import re
import tempfile
from pathlib import Path, PurePosixPath


def indexar(registros):
    if not isinstance(registros, list):
        raise ValueError("El catálogo debe ser una lista")
    result = {}
    for registro in registros:
        if not isinstance(registro, dict) or not isinstance(registro.get("id"), str):
            raise ValueError("Cada registro necesita un identificador de texto")
        clave = registro["id"].strip()
        if not clave or clave in result:
            raise ValueError("Identificador vacío o duplicado")
        result[clave] = registro
    return result


def comparar(base, candidato):
    anterior, nuevo = indexar(base), indexar(candidato)
    return {
        "altas": sorted(nuevo.keys() - anterior.keys()),
        "bajas": sorted(anterior.keys() - nuevo.keys()),
        "cambios": sorted(k for k in anterior.keys() & nuevo.keys() if anterior[k] != nuevo[k]),
    }


def huella(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verificar(raiz, manifiesto):
    raiz = Path(raiz).resolve(strict=True)
    if not raiz.is_dir() or not isinstance(manifiesto, dict) or not isinstance(manifiesto.get("archivos"), list):
        raise ValueError("Raíz o manifiesto inválido")
    esperados = {}
    for item in manifiesto["archivos"]:
        if not isinstance(item, dict):
            raise ValueError("Entrada de manifiesto inválida")
        nombre, digest = item.get("ruta"), item.get("sha256")
        if not isinstance(nombre, str) or not isinstance(digest, str):
            raise ValueError("Ruta o huella inválida")
        ruta = PurePosixPath(nombre)
        if (not nombre or "\\" in nombre or ":" in nombre or ruta.is_absolute()
                or ".." in ruta.parts or str(ruta) != nombre or nombre == "."
                or not re.fullmatch(r"[a-fA-F0-9]{64}", digest)):
            raise ValueError("Ruta o huella inválida")
        clave = nombre.casefold()
        if clave in esperados:
            raise ValueError("Ruta duplicada")
        esperados[clave] = (nombre, digest.lower())

    encontrados = {}
    for path in raiz.rglob("*"):
        if path.is_symlink():
            raise ValueError("No se admiten enlaces simbólicos en la entrega")
        if path.is_file():
            nombre = path.relative_to(raiz).as_posix()
            clave = nombre.casefold()
            if clave in encontrados:
                raise ValueError("Rutas que solo difieren en mayúsculas")
            encontrados[clave] = path

    faltantes = sorted(esperados[k][0] for k in esperados.keys() - encontrados.keys())
    extras = sorted(encontrados[k].relative_to(raiz).as_posix() for k in encontrados.keys() - esperados.keys())
    alterados = sorted(esperados[k][0] for k in esperados.keys() & encontrados.keys()
                       if huella(encontrados[k]) != esperados[k][1])
    return {"ok": not (faltantes or extras or alterados), "faltantes": faltantes,
            "extras": extras, "alterados": alterados, "comprobados": len(esperados.keys() & encontrados.keys())}


def demo():
    base = [{"id": "A", "valor": 1}, {"id": "B", "valor": 2}]
    candidato = [{"id": "A", "valor": 3}, {"id": "B", "valor": 2}, {"id": "C", "valor": 4}]
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        payload = root / "catalogo.json"
        payload.write_text(json.dumps(candidato, ensure_ascii=False), encoding="utf-8")
        manifest = {"archivos": [{"ruta": payload.name, "sha256": huella(payload)}]}
        return {"comparacion": comparar(base, candidato), "integridad": verificar(root, manifest)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--verificar", nargs=2, metavar=("CARPETA", "MANIFIESTO"))
    args = parser.parse_args()
    try:
        if args.demo:
            result = demo()
            ok = result["integridad"]["ok"]
        else:
            folder, manifest = args.verificar
            result = verificar(folder, json.loads(Path(manifest).read_text(encoding="utf-8-sig")))
            ok = result["ok"]
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if ok else 1
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())

