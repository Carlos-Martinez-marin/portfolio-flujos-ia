"""Funciones reducidas de auditoría de la academia NEXUS."""

from __future__ import annotations

import argparse
import json
import re
import tempfile
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any

REVIEW_INTERVALS = (1, 3, 7, 14, 30)
WIKILINK = re.compile(r"!?\[\[([^\]]+)\]\]")
FENCED_CODE = re.compile(r"\x60{3}.*?\x60{3}|~~~.*?~~~", re.DOTALL)

@dataclass(frozen=True)
class LinkIssue:
    source: str
    target: str


def parse_frontmatter(markdown: str) -> dict[str, Any]:
    """Parse the flat scalars and simple lists used by academy records."""
    lines = markdown.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}
    values: dict[str, Any] = {}
    list_key: str | None = None
    for line in lines[1:end]:
        if line.startswith("  - ") and list_key:
            values[list_key].append(_scalar(line[4:].strip()))
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):(?:\s*(.*))?$", line)
        if not match:
            list_key = None
            continue
        key, raw = match.group(1), (match.group(2) or "").strip()
        if raw == "":
            values[key] = []
            list_key = key
        else:
            values[key] = _scalar(raw)
            list_key = None
    return values


def _scalar(value: str) -> Any:
    if value in {"true", "false"}:
        return value == "true"
    if value in {"null", "~"}:
        return None
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [] if not inner else [_scalar(part.strip()) for part in inner.split(",")]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _note_targets(root: Path) -> dict[str, list[Path]]:
    targets: dict[str, list[Path]] = {}
    for path in root.rglob("*"):
        if not path.is_file() or ".obsidian" in path.parts:
            continue
        if path.suffix.lower() not in {".md", ".base", ".canvas", ".excalidraw", ".png", ".jpg", ".jpeg", ".svg", ".pdf", ".mp4", ".wav", ".mp3", ".vtt", ".srt"}:
            continue
        rel = path.relative_to(root).as_posix()
        stem = path.stem.casefold()
        targets.setdefault(stem, []).append(path)
        targets.setdefault(rel.casefold(), []).append(path)
    return targets


def audit_links(root: Path) -> tuple[int, list[LinkIssue]]:
    targets = _note_targets(root)
    count = 0
    issues: list[LinkIssue] = []
    for source in root.rglob("*.md"):
        if ".obsidian" in source.parts:
            continue
        text = FENCED_CODE.sub("", source.read_text(encoding="utf-8-sig"))
        for match in WIKILINK.finditer(text):
            count += 1
            target = re.split(r"[|#]", match.group(1), maxsplit=1)[0].strip()
            if not target:
                continue
            normalized = target.replace("\\", "/").casefold()
            candidates = [normalized]
            if not Path(normalized).suffix:
                candidates.extend((normalized + ".md", normalized + ".base"))
                normalized_stem = Path(normalized).name
            else:
                normalized_stem = Path(normalized).stem
            if any(key in targets for key in candidates) or normalized_stem in targets:
                continue
            resolved = (source.parent / target).resolve()
            if resolved.exists() or resolved.with_suffix(".md").exists() or resolved.with_suffix(".base").exists():
                continue
            issues.append(LinkIssue(source.relative_to(root).as_posix(), target))
    return count, issues


def next_review_date(base_date: date, step: int, result: str) -> date:
    """Return the next due date; a failed recall restarts at the 1-day interval."""
    if result.casefold() in {"error", "incorrecto", "fallo"}:
        interval = REVIEW_INTERVALS[0]
    else:
        interval = REVIEW_INTERVALS[max(0, min(int(step), len(REVIEW_INTERVALS) - 1))]
    return base_date + timedelta(days=interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--ruta", type=Path)
    args = parser.parse_args()
    try:
        if args.demo:
            with tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                (root / "Inicio.md").write_text("# Inicio\n[[Tema]] y [[Pendiente]]\n", encoding="utf-8")
                (root / "Tema.md").write_text("# Tema\n", encoding="utf-8")
                count, issues = audit_links(root)
        else:
            if not args.ruta.is_dir():
                parser.error("La ruta debe ser una carpeta existente")
            count, issues = audit_links(args.ruta)
        result = {"enlaces": count, "incidencias": [asdict(x) for x in issues],
                  "proximo_repaso_demo": next_review_date(date(2026, 12, 22), 1, "correcto").isoformat()}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except OSError as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()

