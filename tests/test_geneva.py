import math
import runpy
from pathlib import Path

import pytest

from geneva_drive import ENGAGED_ARC_DEG, GenevaDrive, star_angle_deg

ROOT = Path(__file__).resolve().parents[1]


def test_star_is_locked_for_three_quarters_of_a_turn():
    locked = [a for a in range(360) if min(abs(star_angle_deg(a)), abs(star_angle_deg(a) + 90)) < 1e-6]
    assert abs(len(locked) - (360 - ENGAGED_ARC_DEG)) <= 1  # +-1: the arc's end points


def test_one_drive_turn_indexes_one_slot():
    assert star_angle_deg(0) == 0
    assert star_angle_deg(360) == pytest.approx(-90)
    assert star_angle_deg(720) == pytest.approx(-180)


def test_mid_index_is_half_a_slot_and_monotonic():
    assert star_angle_deg(270) == pytest.approx(-45)
    values = [star_angle_deg(a / 4) for a in range(0, 4 * 720)]
    assert all(b <= a + 1e-9 for a, b in zip(values, values[1:]))


def test_star_moves_smoothly_at_entry():
    # Radial entry: the star starts from rest, so a small drive step moves it far less.
    assert abs(star_angle_deg(226)) < 1.0


def test_assembly_is_jointed_not_placed_by_hand():
    drive = GenevaDrive(drive_angle_deg=270)
    kinds = sorted(type(j).__name__ for j in drive.joints)
    assert kinds == ["RevoluteJoint", "RevoluteJoint", "RigidJoint", "RigidJoint"]
    star_joint = drive.joints[-1]
    assert star_joint.angle.value == pytest.approx(math.radians(-45))


@pytest.mark.parametrize("script", ["geneva_drive/main_assy.py", "examples/index_sequence.py"])
def test_scripts_run(script, monkeypatch):
    import cadbuildr.foundation as foundation

    monkeypatch.setattr(foundation, "show", lambda *a, **k: None)
    runpy.run_path(str(ROOT / script), run_name="not_main")
