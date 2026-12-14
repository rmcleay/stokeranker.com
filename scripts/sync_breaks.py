#!/usr/bin/env python3
"""Sync data/breaks.yaml from the stokeranker break catalogue, areas.yaml, and regions.yaml (north to south).

Usage (from the stokeranker repo, using its uv environment):
    uv run --all-packages python ../stokeranker.com/scripts/sync_breaks.py
"""
from __future__ import annotations

from pathlib import Path
import yaml

from stokeranker.model.params import load_model
from stokeranker_service import areas, invite_only, regions


OUT = Path(__file__).resolve().parent.parent / "data" / "breaks.yaml"


def main() -> None:
    model = load_model(use_transfers=False)
    hidden = invite_only.load()
    rows = [(bid, b.name, b.takeoff.value.lat, b.takeoff.value.lon)
            for bid, b in model.breaks.items() if bid not in hidden]
    by_area = {area.id: group for area, group in areas.grouped(rows)}
    data = []
    for region in regions.load_regions():
        group = [b for area_id in region.areas for b in by_area.get(area_id, ())]
        if group:
            data.append({
                "id": region.id,
                "name": region.name,
                "breaks": [{"id": bid, "name": name} for bid, name, *_ in group],
            })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "# Public breaks grouped north to south by region from stokeranker's break catalogue and regions.yaml.\n"
        "# Regenerate with: cd ../stokeranker && uv run --all-packages python ../stokeranker.com/scripts/sync_breaks.py\n"
    )
    OUT.write_text(header + yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    total = sum(len(r["breaks"]) for r in data)
    print(f"Wrote {total} breaks across {len(data)} regions to {OUT}")
    for r in data:
        print(f"  {r['name']}: {len(r['breaks'])}")


if __name__ == "__main__":
    main()
