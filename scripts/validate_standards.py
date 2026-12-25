#!/usr/bin/env python3
"""Schema, copyright-advisory & working-at-height validator for rfex-solar-standards."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STD_DIR = ROOT / "standards"
ALLOWED_TECH = {"solar_pv", "bess", "wind", "small_hydro", "biomass", "hybrid_microgrid"}


def main() -> int:
    files = sorted(STD_DIR.glob("*.json"))
    if len(files) < 11:
        print(f"[FAIL] Expected at least 11 global + ASEAN standard packs, found {len(files)}")
        return 1

    errors: list[str] = []
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema") != "rfex.cleanenergy.standard.v1":
            errors.append(f"{path.name}: invalid schema {data.get('schema')}")
        if not str(data.get("copyright_advisory", "")).strip():
            errors.append(f"{path.name}: missing copyright_advisory")
        techs = data.get("supported_technologies", [])
        if not techs or any(t not in ALLOWED_TECH for t in techs):
            errors.append(f"{path.name}: invalid supported_technologies {techs}")
        for section in ("electrical", "fire_safety", "structural", "working_at_height_safety"):
            if not isinstance(data.get(section), dict):
                errors.append(f"{path.name}: missing section {section}")
        if len(data.get("sld_stages", [])) < 4:
            errors.append(f"{path.name}: sld_stages must have at least 4 entries")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print(f"[PASS] rfex-solar-standards: {len(files)} global + ASEAN copyright-safe Clean-Energy packs verified (incl. working-at-height safety).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
