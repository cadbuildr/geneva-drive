"""The Geneva law: where the star wheel is for a given drive-wheel angle."""

import math

from geneva_drive.dimensions import CENTER_DISTANCE, DRIVE_PIN_RADIUS, SLOTS

__all__ = ["star_angle_deg", "ENGAGED_ARC_DEG"]

#: Drive-wheel arc during which the pin is in a slot and the star turns.
ENGAGED_ARC_DEG = 180.0 - 360.0 / SLOTS  # 90 for four slots

# The pin points along the drive wheel's local +Y at drive angle 0.
_PIN_PHASE_DEG = 90.0
_SLOT_PITCH_DEG = 360.0 / SLOTS


def star_angle_deg(drive_angle_deg: float) -> float:
    """Star-wheel angle (degrees) for a drive-wheel angle (degrees).

    Both angles are counter-clockwise about +Z, seen from above. The star is
    locked (by the drive wheel's raised circle) for 270 degrees of each drive
    turn and indexes one slot (-90 degrees, the opposite way) during the other
    90, while the pin is in a slot. Turning the drive wheel by whole turns
    keeps adding one slot per turn.
    """
    return _cumulative(drive_angle_deg) - _cumulative(0.0)


def _cumulative(drive_angle_deg: float) -> float:
    # u = 0 when the pin points straight away from the star (phi = -180).
    cycles, u = divmod(drive_angle_deg + _PIN_PHASE_DEG + 180.0, 360.0)
    phi = u - 180.0  # pin direction seen from the drive axis; 0 points at the star
    half = ENGAGED_ARC_DEG / 2
    if phi < -half:
        within = 0.0
    elif phi > half:
        within = -_SLOT_PITCH_DEG
    else:
        p = math.radians(phi)
        # Direction of the pin seen from the star axis, then how far the slot
        # it sits in has turned since the pin entered it (at phi = -half).
        slot_dir = math.degrees(
            math.atan2(
                DRIVE_PIN_RADIUS * math.sin(p),
                DRIVE_PIN_RADIUS * math.cos(p) - CENTER_DISTANCE,
            )
        )
        within = (slot_dir - (180.0 + half) + 180.0) % 360.0 - 180.0
    return cycles * -_SLOT_PITCH_DEG + within
