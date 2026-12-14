#!/usr/bin/env python3
"""Sync data/breaks.yaml from the stokeranker break catalogue and areas.yaml (north to south).

Usage (from the stokeranker repo, using its uv environment):
    uv run --all-packages python ../stokeranker.com/scripts/sync_breaks.py
"""
from __future__ import annotations

from pathlib import Path
import yaml

from stokeranker.model.params import load_model
from stokeranker_service import areas, invite_only


OUT = Path(__file__).resolve().parent.parent / "data" / "breaks.yaml"


def main() -> None:
    model = load_model(use_transfers=False)
    hidden = invite_only.load()
    rows = [(bid, b.name, b.takeoff.value.lat, b.takeoff.value.lon)
            for bid, b in model.breaks.items() if bid not in hidden]
    data = [
        {
            "id": area.id,
            "name": area.name,
            "breaks": [{"id": bid, "name": name} for bid, name, *_ in group],
        }
        for area, group in areas.grouped(rows)
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "# Public breaks grouped north to south from stokeranker's break catalogue and areas.yaml.\n"
        "# Regenerate with: cd ../stokeranker && uv run --all-packages python ../stokeranker.com/scripts/sync_breaks.py\n"
    )
    OUT.write_text(header + yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    total = sum(len(a["breaks"]) for a in data)
    print(f"Wrote {total} breaks across {len(data)} areas to {OUT}")


if __name__ == "__main__":
    main()
