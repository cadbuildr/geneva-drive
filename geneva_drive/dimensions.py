"""Every dimension of the drive, in millimetres, in one place.

The two wheels turn about pins ``CENTER_DISTANCE`` apart. The drive pin sits
on a circle of radius ``CENTER_DISTANCE / sqrt(2)``: with four slots, that
radius is what makes the pin enter and leave each slot radially, so the star
starts and stops without a shock.
"""

import math

# Layout
CENTER_DISTANCE = 50.0  # drive axis to star axis
SLOTS = 4  # slots in the star wheel: four stops per star turn
DRIVE_PIN_RADIUS = CENTER_DISTANCE / math.sqrt(2)  # 35.36

# Base plate
PLATE_LENGTH = 100.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 2.0
PLATE_CORNER_RADIUS = 5.0  # handled corners: rounded on purpose

# 626 deep-groove ball bearing (6 x 19 x 6)
BEARING_BORE = 6.0
BEARING_OD = 19.0
BEARING_WIDTH = 6.0
BEARING_INSET = 3.0  # how deep each bearing sits in its wheel's pocket

# Plate pins: a spacer lip under the bearing's inner ring, then the pin itself
SPACER_DIAMETER = 8.0  # bears on the inner ring only (626 inner ring ~ 8.6 mm)
DRIVE_SEAT_HEIGHT = 4.0  # top of the drive spacer = underside of its bearing
STAR_SEAT_HEIGHT = 7.0  # star underside 0.5 mm above the drive disk flange

# Drive wheel (the disk with the pin)
DRIVE_DISK_DIAMETER = 2 * DRIVE_PIN_RADIUS + 4.0  # 74.7
LOCKING_DIAMETER = 0.8 * DRIVE_DISK_DIAMETER  # raised locking circle, 59.8
LOCKING_CLEARANCE = 0.5  # running gap between the locking circle and the star
DRIVE_DISK_THICKNESS = 5.0
DRIVE_PIN_DIAMETER = 4.0
PIN_HEIGHT = 8.0
CRANK_KNOB_RADIUS = 0.8 * LOCKING_DIAMETER / 2  # the knob you turn it by

# Star wheel (the cross with four slots)
STAR_DIAMETER = LOCKING_DIAMETER
STAR_THICKNESS = 1.0 + BEARING_WIDTH - BEARING_INSET  # 4
SLOT_WIDTH = DRIVE_PIN_DIAMETER + 1.0  # 0.5 mm running clearance each side
