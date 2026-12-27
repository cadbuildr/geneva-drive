"""The scene records the drive's own motion, so the clip shows the pin in its slot."""
import math
import runpy
from pathlib import Path

import pytest

import cadbuildr.foundation
from geneva_drive.kinematics import star_angle_deg

SCENE = Path(__file__).resolve().parents[1] / "views" / "scene.py"


@pytest.fixture
def sent(monkeypatch):
    """What the scene hands to show(): the design and its story."""
    shown = {}
    monkeypatch.setattr(
        cadbuildr.foundation, "show", lambda design, story=None: shown.update(design=design, story=story)
    )
    scope = runpy.run_path(str(SCENE))
    return {**shown, "start": scope["START_DEG"]}


def turned_deg(pose):
    """The turn about z of a recorded pose (4x4, column by column)."""
    return math.degrees(math.atan2(pose[1], pose[0]))


def test_the_recorded_turn_follows_the_geneva_law(sent):
    story, start = sent["story"], sent["start"]
    parts = story.tracks["turn"]["parts"]
    star = next(poses for name, poses in parts.items() if "star" in name)
    law = [star_angle_deg(start + 360 * i / (len(star) - 1)) - star_angle_deg(start) for i in range(len(star))]
    for pose, expected in zip(star, law):
        assert turned_deg(pose) == pytest.approx(expected, abs=1e-4)
    # One full turn of the drive moves the star exactly one slot.
    assert law[-1] == pytest.approx(-90)


def test_only_the_wheels_move(sent):
    parts = sent["story"].tracks["turn"]["parts"]
    assert not [name for name in parts if "plate" in name or "bearing" in name]
    assert [beat for beat in sent["story"].beats if beat.get("play", {}).get("track") == "turn"]
