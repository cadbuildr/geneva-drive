"""bom/bom.csv is what bom/make_bom.py writes from the current model."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

pytest.importorskip("cadbuildr.bom")


def test_bom_csv_is_current():
    spec = importlib.util.spec_from_file_location("make_bom", ROOT / "bom" / "make_bom.py")
    make_bom = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(make_bom)
    assert (ROOT / "bom" / "bom.csv").read_text() == make_bom.render(), "run python bom/make_bom.py"
