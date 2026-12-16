"""Print where the star is while the drive wheel makes one turn, then show
the drive at the middle of an index (the pin deepest in a slot)."""

from cadbuildr.foundation import show

from geneva_drive import GenevaDrive, star_angle_deg

for drive in range(0, 361, 15):
    print(f"drive {drive:3d} deg -> star {star_angle_deg(drive):7.2f} deg")

if __name__ == "__main__":
    show(GenevaDrive(drive_angle_deg=270))
