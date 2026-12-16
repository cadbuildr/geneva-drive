# Geneva drive

A Geneva drive in Python CAD: one turn of the drive wheel moves the star a quarter turn, then holds it still.

![The drive in CADbuildr Prototype: the pin of the beige drive wheel entering a slot of the brown star, on a plywood base plate](preview.png)

## Run it

Install [CADbuildr Prototype](https://cadbuildr.com/downloads), clone the repo, open the folder and press **Play** on `geneva_drive/main_assy.py`.

```bash
git clone https://github.com/cadbuildr/geneva-drive
cd geneva-drive
pip install -e .
```

Or from Python:

```python
from cadbuildr.foundation import show
from geneva_drive import GenevaDrive, star_angle_deg

print(star_angle_deg(270))  # -45.0: half way through an index
show(GenevaDrive(drive_angle_deg=270))
```

## How it works

The drive wheel carries a pin on a circle of radius 50 / √2 mm. Once per turn the pin enters a slot of the star radially, turns it a quarter turn and leaves radially, so the star starts and stops without a jolt. For the other 270° of the turn, the drive wheel's raised locking circle sits in one of the star's four concave flanks, so the star cannot move. The relief cut in front of the pin lets the star's tip swing past.

The model is put together the way the real one is:

- every part is drawn in its own frame and carries named **anchors** (bearing seats, wheel axes);
- the bearings are fixed to the plate with **rigid joints**, and each wheel turns on a **revolute joint**;
- `GenevaDrive(drive_angle_deg=...)` sets the drive joint and puts the star where the Geneva law says (`star_angle_deg`).

![Top view at drive 270°: the pin is deepest in the slot and the star has turned 45°](site/motion/3-drive-270-mid-index.png)

## Parts

| Part | Size | Notes |
|---|---|---|
| Base plate (`BasePlate`) | 100 × 50 × 2 mm | Corners rounded 5 mm (handled edges); two stepped pins 50 mm apart |
| Drive wheel (`DriveWheel`) | ⌀ 74.7 × 5 mm | Locking circle ⌀ 59.3 mm, drive pin ⌀ 4 mm, crank knob |
| Star wheel (`StarWheel`) | ⌀ 59.8 × 4 mm | Four slots 5 mm wide, four concave flanks |
| 626 ball bearing (`Bearing626`) × 2 | 19 × 6 × 6 mm | Bought; pressed into each wheel's pocket |

Every dimension is in [`geneva_drive/dimensions.py`](geneva_drive/dimensions.py).

## Learn more

- Site: <https://cadbuildr--geneva-drive.cadbuildr.io>
- Hub: <https://hub.cadbuildr.com/projects/cadbuildr/geneva-drive>
- Example: [`examples/index_sequence.py`](examples/index_sequence.py) prints the star angle over one drive turn.
- Foundation: [cadbuildr-foundation](https://pypi.org/project/cadbuildr-foundation/) 0.4.2 or later.

## Limits

A teaching model, not a production drawing: the bearing is a plain ring (no balls or races), and the clearances (0.5 mm on the slot, the locking circle and the star's underside) are chosen for 3D printing, not checked against a tolerance stack.
