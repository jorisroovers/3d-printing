"""Pegboard duct tape holder end plate.

Frame: x points away from the pegboard (board face at x=0), y points up,
z is plate thickness (print bed at z=0). Rolls sit between two plates on
two support dowels; a third dowel at the front stops them climbing out.
"""
import math
import manifold3d as md

# Pegboard
PEG_D = 6.6          # slip fit in 7 mm holes
PEG_LEN = 12.5
PEG_PITCH = 25.4
PEG_COUNT = 3        # extra pegs extend the post upward: longer lever, less pull on the top peg
PEG_FLAT = 0.3       # flattened bed side: peg centre sits this far below r
PEG_TIP_CHAMFER = 0.6

# Dowels and rolls
DOWEL_D = 15.3
DOWEL_HOLE = 15.6
MAX_ROLL_OD = 125.0  # full 50 m roll is ~110-115 mm
ROLL_CX = 70.0       # roll centre distance from board
SUPPORT_HALF = 35.0  # support dowels at ROLL_CX +/- this, y=0
RETAINER_GAP = 3.0

# Plate
T = 12.0
BOSS_R = 14.0
POST_W = 18.0
FILLET = 8.0
ROUND = 3.0

R_MAX = MAX_ROLL_OD / 2
RD = DOWEL_D / 2
MAX_ROLL_CY = math.sqrt((R_MAX + RD) ** 2 - SUPPORT_HALF ** 2)
SUPPORTS = [(ROLL_CX - SUPPORT_HALF, 0.0), (ROLL_CX + SUPPORT_HALF, 0.0)]
RETAINER = (ROLL_CX + R_MAX + RD + RETAINER_GAP, MAX_ROLL_CY)
DOWELS = SUPPORTS + [RETAINER]
POST_TOP = RETAINER[1] + 5.0 + (PEG_COUNT - 2) * PEG_PITCH
PEG_YS = [POST_TOP - 10.0 - i * PEG_PITCH for i in range(PEG_COUNT)]
BOTTOM = -BOSS_R


def circle(c, r, n=96):
    return md.CrossSection.circle(r, n).translate(c)


def rect(x0, y0, x1, y1):
    return md.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])


def hull(*parts):
    return md.CrossSection.batch_hull(list(parts))


def outline():
    post = rect(0, BOTTOM, POST_W, POST_TOP)
    bar = hull(rect(0, BOTTOM, POST_W, BOSS_R), *[circle(s, BOSS_R) for s in SUPPORTS])
    arm = hull(circle(SUPPORTS[1], BOSS_R), circle(RETAINER, BOSS_R - 1))
    shape = post + bar + arm
    shape = shape.offset(FILLET, md.JoinType.Round).offset(-FILLET, md.JoinType.Round)
    shape = shape.offset(-ROUND, md.JoinType.Round).offset(ROUND, md.JoinType.Round)
    # Keep the bearing face flat against the board after rounding.
    shape = shape + rect(0, BOTTOM + ROUND, ROUND, POST_TOP - ROUND)
    for d in DOWELS:
        shape = shape - circle(d, DOWEL_HOLE / 2)
    return shape


def peg(y, z_c):
    r = PEG_D / 2
    body = md.Manifold.cylinder(PEG_LEN - PEG_TIP_CHAMFER + 1.0, r, r, 64)
    tip = md.Manifold.cylinder(PEG_TIP_CHAMFER, r, r - PEG_TIP_CHAMFER, 64).translate(
        [0, 0, PEG_LEN - PEG_TIP_CHAMFER + 1.0])
    p = (body + tip).translate([0, 0, -1.0])  # 1 mm embedded in the post
    # cylinder axis +z -> -x
    return p.rotate([0, -90, 0]).translate([0, y, z_c])


def pegs(ys):
    z_c = PEG_D / 2 - PEG_FLAT
    solid = md.Manifold()
    for y in ys:
        solid = solid + peg(y, z_c)
    bed = md.Manifold.cube([100, 400, 100]).translate([-50, -200, 0])
    return solid ^ bed


def end_plate():
    return md.Manifold.extrude(outline(), T) + pegs(PEG_YS)


def fit_coupon(t=8.0, holes=(15.4, 15.6, 15.8)):
    """Two pegs at pitch plus three trial dowel holes, smallest nearest the post."""
    h = 2 * PEG_PITCH
    shape = rect(0, 0, POST_W, h) + rect(0, 0, 18 + 20 * len(holes) + 4, 22)
    shape = shape.offset(-2, md.JoinType.Round).offset(2, md.JoinType.Round)
    shape = shape + rect(0, 2, 2, h - 2)
    for i, d in enumerate(holes):
        shape = shape - circle((30 + 20 * i, 11), d / 2)
    return md.Manifold.extrude(shape, t) + pegs([h - 12.0, h - 12.0 - PEG_PITCH])
