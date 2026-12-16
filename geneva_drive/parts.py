"""The four kinds of part in the drive. Each one is drawn in its own frame
and carries named anchors; the assembly joins anchors, it never moves parts
by hand."""

import math

from cadbuildr.foundation import (
    Axis,
    Circle,
    Extrusion,
    Lathe,
    Line,
    Part,
    Point,
    Polygon,
    RectangleRounded,
    Sketch,
    make_anchor,
)

from geneva_drive.dimensions import (
    BEARING_BORE,
    BEARING_INSET,
    BEARING_OD,
    BEARING_WIDTH,
    CENTER_DISTANCE,
    CRANK_KNOB_RADIUS,
    DRIVE_DISK_DIAMETER,
    DRIVE_DISK_THICKNESS,
    DRIVE_PIN_DIAMETER,
    DRIVE_PIN_RADIUS,
    DRIVE_SEAT_HEIGHT,
    LOCKING_CLEARANCE,
    LOCKING_DIAMETER,
    PIN_HEIGHT,
    PLATE_CORNER_RADIUS,
    PLATE_LENGTH,
    PLATE_THICKNESS,
    PLATE_WIDTH,
    SLOT_WIDTH,
    SLOTS,
    SPACER_DIAMETER,
    STAR_DIAMETER,
    STAR_SEAT_HEIGHT,
    STAR_THICKNESS,
)

__all__ = ["BasePlate", "Bearing626", "DriveWheel", "StarWheel"]


def _cylinder(part, diameter, z0, z1, center=(0.0, 0.0), cut=False):
    sketch = Sketch(part.xy())
    circle = Circle(Point(sketch, *center), diameter / 2)
    part.add_operation(Extrusion(circle, start=z0, end=z1, cut=cut))


class Bearing626(Part):
    """A 626 deep-groove ball bearing (6 x 19 x 6 mm), bought, not printed.

    Anchors: ``bottom`` and ``top`` faces, on the axis, +Z up.
    """

    def __init__(self):
        super().__init__()
        _cylinder(self, BEARING_OD, 0, BEARING_WIDTH)
        _cylinder(self, BEARING_BORE, 0, BEARING_WIDTH, cut=True)
        self.paint("grey")
        self.add_anchor(make_anchor("bottom"))
        self.add_anchor(make_anchor("top", (0, 0, BEARING_WIDTH)))


class BasePlate(Part):
    """The plywood base: a plate with two stepped pins, one per wheel.

    Each pin is a spacer that carries the bearing's inner ring, then a 6 mm
    shaft through the bore. Anchors, all on a pin axis with +Z up:
    ``drive_seat`` / ``star_seat`` (top of each spacer, where a bearing sits)
    and ``drive_axis`` / ``star_axis`` (top of each bearing, where a wheel
    turns).
    """

    def __init__(self):
        super().__init__()
        sketch = Sketch(self.xy())
        outline = RectangleRounded(
            center=sketch.origin,
            w=PLATE_LENGTH,
            h=PLATE_WIDTH,
            radius=PLATE_CORNER_RADIUS,
        )
        self.add_operation(Extrusion(outline, PLATE_THICKNESS))

        for name, x, seat in (
            ("drive", -CENTER_DISTANCE / 2, DRIVE_SEAT_HEIGHT),
            ("star", CENTER_DISTANCE / 2, STAR_SEAT_HEIGHT),
        ):
            _cylinder(self, SPACER_DIAMETER, PLATE_THICKNESS, seat, center=(x, 0))
            _cylinder(self, BEARING_BORE, seat, seat + BEARING_WIDTH, center=(x, 0))
            self.add_anchor(make_anchor(f"{name}_seat", (x, 0, seat)))
            self.add_anchor(make_anchor(f"{name}_axis", (x, 0, seat + BEARING_WIDTH)))
        self.paint("plywood")


class DriveWheel(Part):
    """The driving disk: a turned disk with a raised locking circle, the
    drive pin that enters the star's slots, a relief cut in front of the pin
    so the star can turn, and a knob to crank it by.

    Anchor ``bearing_seat``: the bottom of the bearing pocket, on the axis
    (the pocket holds the bearing's top ``BEARING_INSET`` mm).
    """

    def __init__(self):
        super().__init__()
        step = DRIVE_DISK_THICKNESS / 2
        sketch = Sketch(self.yz())
        pen = sketch.pencil
        pen.line_to(0, BEARING_INSET)
        pen.line(BEARING_OD / 2, 0)
        pen.line(0, -BEARING_INSET)
        pen.line_to(DRIVE_DISK_DIAMETER / 2, pen.y)
        pen.line(0, step)
        pen.line_to((LOCKING_DIAMETER - LOCKING_CLEARANCE) / 2, pen.y)
        pen.line(0, step)
        pen.line_to(0, pen.y)
        axis = Axis(Line(sketch.origin, Point(sketch, 0, 1)))
        self.add_operation(Lathe(pen.close(), axis))

        # Relief in front of the pin: the star's tip swings through here.
        relief = Sketch(self.pf.get_parallel_plane(self.xy(), step))
        self.add_operation(
            Extrusion(
                Circle(Point(relief, 0, CENTER_DISTANCE), STAR_DIAMETER / 2),
                step,
                cut=True,
            )
        )
        # Drive pin, on the lower step, along +Y.
        _pin(self, (0, DRIVE_PIN_RADIUS), step)
        # Crank knob, on top, along +X.
        _pin(self, (CRANK_KNOB_RADIUS, 0), DRIVE_DISK_THICKNESS)
        self.paint("beige")
        self.add_anchor(make_anchor("bearing_seat", (0, 0, BEARING_INSET)))


def _pin(part, center, z0):
    sketch = Sketch(part.pf.get_parallel_plane(part.xy(), z0))
    part.add_operation(
        Extrusion(Circle(Point(sketch, *center), DRIVE_PIN_DIAMETER / 2), PIN_HEIGHT)
    )


class StarWheel(Part):
    """The driven star (the "Maltese cross"): four slots for the drive pin,
    four concave flanks that ride on the locking circle, and a bearing pocket
    underneath.

    Anchor ``bearing_seat``: the bottom of the bearing pocket, on the axis.
    """

    def __init__(self):
        super().__init__()
        _cylinder(self, STAR_DIAMETER, 0, STAR_THICKNESS)
        sketch = Sketch(self.xy())
        pitch = 2 * math.pi / SLOTS
        for i in range(SLOTS):
            a = i * pitch
            flank = Circle(
                Point(sketch, CENTER_DISTANCE * math.cos(a), CENTER_DISTANCE * math.sin(a)),
                STAR_DIAMETER / 2,
            )
            self.add_operation(Extrusion(flank, STAR_THICKNESS, cut=True))
        self._cut_slots(sketch, pitch)
        _cylinder(self, BEARING_OD, 0, BEARING_INSET, cut=True)
        self.paint("brown")
        self.add_anchor(make_anchor("bearing_seat", (0, 0, BEARING_INSET)))

    def _cut_slots(self, sketch, pitch):
        # Each slot runs radially, between two flanks, from the rim inwards to
        # where the drive pin's circle comes closest to the star axis.
        outer = STAR_DIAMETER / 2
        inner = CENTER_DISTANCE - DRIVE_PIN_RADIUS - DRIVE_PIN_DIAMETER / 2
        half_w = SLOT_WIDTH / 2
        for i in range(SLOTS):
            a = i * pitch + pitch / 2
            c, s = math.cos(a), math.sin(a)
            corners = [
                (r * c - w * s, r * s + w * c)
                for r, w in ((inner, -half_w), (inner, half_w), (outer + 1, half_w), (outer + 1, -half_w))
            ]
            slot = Polygon.from_points(sketch, [Point(sketch, x, y) for x, y in corners])
            self.add_operation(Extrusion(slot, STAR_THICKNESS, cut=True))
