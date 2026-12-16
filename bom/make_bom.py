"""Write bom/bom.csv from the model.

Quantities are counted from the assembly by cadbuildr-bom, never typed; this
file only says what each part is. Run it after changing the design and
commit the CSV with the change (tests/test_bom.py fails while it is stale):

    pip install "cadbuildr-bom @ git+https://github.com/cadbuildr/bom@v0.3.0"
    python bom/make_bom.py
"""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

from cadbuildr.bom import build_bom

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from geneva_drive import GenevaDrive  # noqa: E402

BOM_CSV = ROOT / "bom" / "bom.csv"
COLUMNS = ["find_number", "part_number", "description", "quantity", "unit", "make", "material", "vendor_part_number", "notes"]

# Part name in the model -> what it is. Printed parts: the clearances
# (0.5 mm on the slot, the locking circle and under the star) are set for FDM.
PARTS = {
    "base_plate": ("GEN-100", "PLATE, BASE, 100 X 50 X 2, TWO STEPPED PINS", "print", "PLA", "", ""),
    "drive_wheel": ("GEN-200", "WHEEL, DRIVE, 74.7 DIA, PIN AND CRANK KNOB", "print", "PLA", "", ""),
    "star_wheel": ("GEN-300", "WHEEL, STAR, 4 SLOT, 59.8 DIA", "print", "PLA", "", ""),
    "bearing626": (
        "GEN-900",
        "BEARING, BALL, DEEP GROOVE, 6 X 19 X 6",
        "buy",
        "",
        "626-2Z",
        "ISO 15 size 626; modelled as a plain ring",
    ),
}


def rows() -> list[dict]:
    out = []
    for row in build_bom(GenevaDrive()).rows:
        part_number, description, make, material, vendor_pn, notes = PARTS[row.name]
        out.append(
            {
                "part_number": part_number,
                "description": description,
                "quantity": row.quantity,
                "unit": "ea",
                "make": make,
                "material": material,
                "vendor_part_number": vendor_pn,
                "notes": notes,
            }
        )
    out.sort(key=lambda r: r["part_number"])
    for i, r in enumerate(out, start=1):
        r["find_number"] = i
    return out


def render() -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows())
    return buf.getvalue()


if __name__ == "__main__":
    BOM_CSV.write_text(render())
    print(f"wrote {BOM_CSV.relative_to(ROOT)}")
