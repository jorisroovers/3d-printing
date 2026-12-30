# Duct tape holder for pegboard

Two identical PETG end plates hold three 15 mm beech dowels. Rolls rest on the
two lower dowels and turn on them when you pull tape. The front dowel stops a
roll riding up and out. To swap a roll, lift it straight out from above.
Replaces the original tape holder, whose CAD was lost and whose pegs snapped.

![Side view with largest and smallest roll](side-view.png)

![End plate](end-plate-preview.png)

## Parts

| File | Print | Size |
| --- | --- | --- |
| `duct-tape-holder-end-plate-v2.stl` | 2×, flat, no supports | 169 × 105 × 12 mm, ~44 g, ~1h30 |
| `duct-tape-holder-fit-coupon-v1.stl` | 1×, fit confirmed | 95 × 51 × 8 mm, ~12 g, ~30 min |

PETG, 0.20 mm layers, 4 walls, 25% infill. Pegs print lying flat with a
slightly flattened underside, so layers run along the peg.

## Dimensions

- Pegs: three, 6.6 mm round, 12.5 mm long, 25.4 mm apart, for 7 mm holes. 0.6 mm tip chamfer.
- Dowel holes: 15.6 mm for 15.3 mm dowels. Dowel centres (mm from board, height):
  (35, 0), (105, 0), (143.2, 60.8).
- Rolls: 80–125 mm outer diameter. A full 50 m roll is about 110–115 mm.
- Inner spacing between plates sets how many rolls fit: about 52 mm per 48–50 mm roll.
  Dowel length = inner spacing + 2 × 12 mm plate + any overhang.

The back edge sits flat against the board down to the bottom of the plate.
The roll weight then presses that edge into the board and pulls on the top
peg, rather than bending the pegs. V2 adds a third peg by raising the post one
hole: the top peg sits 95 mm above the bearing edge instead of 70 mm, so it
carries about a quarter less pull (`PEG_COUNT` in `source/model.py`).

## Fit coupon

The coupon carries the same pegs at 25.4 mm and three dowel holes: 15.4, 15.6
and 15.8 mm, smallest nearest the pegs. If 15.6 is too loose or tight, change
`DOWEL_HOLE` (or `PEG_D`) in `source/model.py` and regenerate.

## Regenerate

```sh
cd source
pip install -r requirements.txt matplotlib
python3 export.py --output-dir ..
```

All dimensions are parameters at the top of `source/model.py`, including
`MAX_ROLL_OD`. The export checks roll fit for 80–125 mm rolls and that each
STL is a single watertight solid.

## Verification limits

Geometry checks and Bambu Studio slices pass (`validation.json`,
`slicer-validation.json`). Peg and dowel fit are confirmed
with the printed coupon. The full plate and its load strength are not yet
tested on a print.
