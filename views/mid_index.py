"""3D view: the middle of an index, the pin deepest in a slot (drive at 270 deg)."""
from cadbuildr.foundation import show

from geneva_drive import GenevaDrive

show(GenevaDrive(drive_angle_deg=270))
