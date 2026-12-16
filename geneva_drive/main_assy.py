# %%
"""Open this file in CADbuildr Prototype and press Play to see the drive.

Change ``DRIVE_ANGLE_DEG`` and play again: the star follows the drive wheel
(locked for 270 degrees of each turn, then one quarter turn while the pin is
in a slot).
"""

from cadbuildr.foundation import show

from geneva_drive import GenevaDrive

DRIVE_ANGLE_DEG = 250.0

if __name__ == "__main__":
    show(GenevaDrive(drive_angle_deg=DRIVE_ANGLE_DEG))

# %%
