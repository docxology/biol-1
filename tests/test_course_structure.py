"""Validate the course inventory and module structure."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_modules_and_docs_exist():
    modules = sorted(ROOT.glob("module-*"))
    assert len(modules) >= 10, modules
    assert (ROOT / "docs" / "manuscript" / "config.yaml").is_file()
    assert (ROOT / "docs" / "manuscript" / "00_abstract.md").is_file()
    assert (ROOT / "course").is_dir()
