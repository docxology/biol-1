"""Validate BIOL-1 course inventory, links, modules, and manuscript staging."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "docs" / "manuscript"


def _config_files() -> list[str]:
    text = (MANUSCRIPT / "config.yaml").read_text(encoding="utf-8")
    match = re.search(r"(?ms)^files:\s*\n((?:\s*-\s*.+\n?)+)", text)
    assert match, "docs/manuscript/config.yaml must declare files"
    return [line.split("-", 1)[1].strip().strip("\"'") for line in match.group(1).splitlines()]


def test_modules_and_course_layout() -> None:
    modules = sorted(ROOT.glob("module-*"))
    assert len(modules) >= 10, modules
    assert (ROOT / "course").is_dir()
    assert (ROOT / "dashboards").is_dir()
    assert (ROOT / "labs").is_dir()


def test_manuscript_sections_and_local_links() -> None:
    files = _config_files()
    assert "00_abstract.md" in files
    for name in files:
        section = MANUSCRIPT / name
        assert section.is_file(), name
        assert section.stat().st_size > 0, name
    for section in sorted(MANUSCRIPT.glob("[0-9][0-9]_*.md")):
        text = section.read_text(encoding="utf-8")
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            url = target.split("#", 1)[0].strip()
            if not url or url.startswith(("http://", "https://", "mailto:")):
                continue
            assert (section.parent / url).resolve().is_file(), (section.name, target)


def test_inventory_summary_covers_all_bulk_views() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "docs" / "inventory.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    data = json.loads(result.stdout)
    assert data["module_bundles"] == 16
    assert data["organized"]["paths"] > 0
    for mirror in ("full_flat", "ALL_FILES"):
        assert data["mirrors"][mirror]["unique_blobs"] == data["organized"]["unique_blobs"]
