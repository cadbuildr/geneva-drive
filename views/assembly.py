"""3D view: the drive with the pin entering a slot (drive wheel at 250 deg)."""
from cadbuildr.foundation import show

from geneva_drive import GenevaDrive

show(GenevaDrive(drive_angle_deg=250))
