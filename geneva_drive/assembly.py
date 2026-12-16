"""The drive, put together with anchors and joints."""

import math

from cadbuildr.foundation import Assembly, RevoluteJoint, RigidJoint, show

from geneva_drive.kinematics import star_angle_deg
from geneva_drive.parts import BasePlate, Bearing626, DriveWheel, StarWheel

__all__ = ["GenevaDrive"]


class GenevaDrive(Assembly):
    """A Geneva drive: one turn of the drive wheel moves the star a quarter
    turn, then holds it still.

    ``drive_angle_deg`` turns the drive wheel (counter-clockwise from above);
    the star follows the Geneva law (:func:`geneva_drive.star_angle_deg`).
    Both wheels hang on revolute joints, so a viewer can also move them.
    """

    def __init__(self, drive_angle_deg: float = 0.0):
        super().__init__()
        self.plate = BasePlate()
        self.add_component(self.plate)  # the plate is the assembly's ground

        self.drive_bearing = Bearing626()
        self.star_bearing = Bearing626()
        for bearing, seat in ((self.drive_bearing, "drive_seat"), (self.star_bearing, "star_seat")):
            self.add_joint(
                RigidJoint(
                    parent_anchor=self.plate.anchor(seat),
                    child_anchor=bearing.anchor("bottom"),
                    flip=False,
                )
            )

        self.drive_wheel = DriveWheel()
        self.add_joint(
            RevoluteJoint(
                parent_anchor=self.plate.anchor("drive_axis"),
                child_anchor=self.drive_wheel.anchor("bearing_seat"),
                flip=False,
                angle=math.radians(drive_angle_deg),
            )
        )
        self.star_wheel = StarWheel()
        self.add_joint(
            RevoluteJoint(
                parent_anchor=self.plate.anchor("star_axis"),
                child_anchor=self.star_wheel.anchor("bearing_seat"),
                flip=False,
                angle=math.radians(star_angle_deg(drive_angle_deg)),
            )
        )


if __name__ == "__main__":
    show(GenevaDrive())
