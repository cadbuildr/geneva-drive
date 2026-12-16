"""Checks for requirements/requirements.csv that are not in test_geneva.py."""
import csv
import math
from pathlib import Path

import pytest

from geneva_drive import dimensions as d

ROOT = Path(__file__).resolve().parent.parent


def test_gen_004_radial_entry_geometry():
    assert d.DRIVE_PIN_RADIUS == pytest.approx(d.CENTER_DISTANCE * math.sin(math.pi / d.SLOTS))


def test_gen_005_slot_clearance():
    assert d.SLOT_WIDTH - d.DRIVE_PIN_DIAMETER == pytest.approx(1.0)


def test_gen_006_locking_clearance():
    assert d.LOCKING_CLEARANCE == pytest.approx(0.5)


def test_gen_007_bearing_626():
    assert (d.BEARING_BORE, d.BEARING_OD, d.BEARING_WIDTH) == (6.0, 19.0, 6.0)


def test_gen_008_plate_size():
    assert d.PLATE_LENGTH <= 100 and d.PLATE_WIDTH <= 50


def test_requirements_file_is_well_formed():
    with open(ROOT / "requirements" / "requirements.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert "shall" in r["statement"]
        assert r["method"] in {"test", "analysis", "inspection", "demonstration"}
        assert not r["parent"] or r["parent"] in ids
