#!/usr/bin/env python3
"""Shared trader folder conventions for the day-trading skill pack."""
from pathlib import Path
import os
import json
from datetime import datetime, timezone

def get_trader_root() -> Path:
    # Prefer project-local trader/ if CWD looks like a project, else artifacts
    cwd = Path.cwd()
    candidates = [
        cwd / "trader",
        Path("/home/workdir/artifacts/trader"),
        Path.home() / "trader",
    ]
    for p in candidates:
        if p.exists():
            return p
    # Default create under artifacts for this environment
    root = Path("/home/workdir/artifacts/trader")
    root.mkdir(parents=True, exist_ok=True)
    return root

def ensure_subdirs(root: Path | None = None) -> dict[str, Path]:
    root = root or get_trader_root()
    subs = {
        "scans": root / "scans",
        "news": root / "news",
        "plans": root / "plans",
        "replays": root / "replays",
        "risk": root / "risk",
        "tickets": root / "tickets",
        "alerts": root / "alerts",
        "earnings": root / "earnings",
        "congress": root / "congress",
        "journal": root / "journal",
    }
    for p in subs.values():
        p.mkdir(parents=True, exist_ok=True)
    # Write a small marker
    marker = root / "README.md"
    if not marker.exists():
        marker.write_text(
            "# Day Trading Shared Folder\n\n"
            "Outputs from the day-trading skill pack land here.\n"
            "Paper trading is the default mode.\n"
        )
    return subs

def timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

def save_json(subdir: str, name: str, data: dict, root: Path | None = None) -> Path:
    dirs = ensure_subdirs(root)
    path = dirs[subdir] / f"{name}_{timestamp()}.json"
    path.write_text(json.dumps(data, indent=2, default=str))
    # Also write a latest symlink-like copy
    latest = dirs[subdir] / f"{name}_latest.json"
    latest.write_text(path.read_text())
    return path

if __name__ == "__main__":
    print(json.dumps({k: str(v) for k, v in ensure_subdirs().items()}, indent=2))
