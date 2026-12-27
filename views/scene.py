"""Scene of the Geneva drive: its card, page hero and social clips on the Hub."""
from cadbuildr.foundation import show
from cadbuildr.foundation.story import Story

from geneva_drive import GenevaDrive

START_DEG = 250  # the pin entering a slot, as in views/assembly.py

story = Story(title="Geneva drive", formats=["hero", "square", "gif"])
story.orbit(turns=0.25, from_="iso", caption="#how-it-works", title="Intermittent motion")
# One turn of the drive from the pose shown; the star follows the design's own law.
story.record("turn", lambda t: GenevaDrive(drive_angle_deg=START_DEG + 360 * t), samples=49)
story.play(
    track="turn",
    from_="top",
    caption="The pin enters a slot and turns the star a quarter; the locking circle then holds it still.",
    title="One turn of the drive",
    duration=3,
)
story.focus(
    "drive_wheel",
    from_="top",
    zoom=1.4,
    caption="Its pin enters a slot of the star radially and turns it; the raised locking circle holds the star between moves.",
    title="The drive wheel",
)
story.focus(
    "star_wheel",
    from_="top",
    zoom=1.4,
    caption="Four slots, so four stops per turn of the star.",
    title="The star wheel",
)
story.explode(
    distance=1.2,
    from_="iso",
    caption="Base plate, two 626 bearings, the drive wheel and the star.",
    title="The parts",
)

show(GenevaDrive(drive_angle_deg=START_DEG), story=story)
