"""The story's play keys follow the drive's own law, so the clip shows the pin in its slot."""
import re
from pathlib import Path

from geneva_drive.kinematics import star_angle_deg

STORY = Path(__file__).resolve().parents[1] / "cadbuildr" / "story.yaml"
KEY = re.compile(r"drive_wheel: (-?[\d.]+), star_wheel: (-?[\d.]+)")


def test_play_keys_follow_the_geneva_law():
    keys = [(float(d), float(s)) for d, s in KEY.findall(STORY.read_text())]
    assert 2 <= len(keys) <= 24
    for drive, star in keys:
        assert abs(star - star_angle_deg(drive)) < 0.01, (drive, star)
    # One full turn of the drive moves the star exactly one slot.
    assert abs(keys[-1][0] - keys[0][0] - 360) < 1e-6
    assert abs(keys[-1][1] - keys[0][1] + 90) < 0.01
