"""A capture is kept only when a region still has text after redaction."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['screenredact']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import screenredact

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, regions, rules):
    saved = screenredact.capture(regions, rules)
    if saved["stored_raw"]:
        return _refuse("raw")
    if any(not item["text"].strip() or item["text"] == "[redacted]" for item in saved["regions"]):
        return _refuse("fully redacted")
    return _keep(directory, saved["regions"][0]["text"])
