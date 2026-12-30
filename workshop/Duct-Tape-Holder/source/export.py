"""Export the end plate and fit coupon, check geometry, render previews."""
import argparse, hashlib, json, math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import model as m
from cad_utils import export, mesh_of


def roll_centre(r):
    return m.ROLL_CX, math.sqrt((r + m.RD) ** 2 - m.SUPPORT_HALF ** 2)


def check_rolls():
    """Every roll from bare core to MAX_ROLL_OD: rests on both supports, clears
    the board and the retainer, and cannot roll over the front support."""
    out = []
    for od in (80, 95, 110, m.MAX_ROLL_OD):
        r = od / 2
        cx, cy = roll_centre(r)
        board = cx - r
        retainer = math.dist((cx, cy), m.RETAINER) - r - m.RD
        # Roll centre when balanced on top of the front support
        over = (m.SUPPORTS[1][0], r + m.RD)
        blocked = math.dist(over, m.RETAINER) < r + m.RD
        assert board > 5 and retainer > 0 and blocked, (od, board, retainer)
        out.append({"roll_od": od, "centre": [round(cx, 1), round(cy, 1)],
                    "board_clearance": round(board, 1),
                    "retainer_clearance": round(retainer, 1),
                    "cannot_roll_out_front": blocked})
    gap = 2 * m.SUPPORT_HALF - m.DOWEL_D
    assert gap < 76, "a bare 76 mm core would drop between the supports"
    return out


def side_view(path):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for poly in m.outline().to_polygons():
        xs, ys = zip(*poly)
        ax.fill(xs + xs[:1], ys + ys[:1], color="#222", lw=0)
    for d in m.DOWELS:
        ax.add_patch(Circle(d, m.RD, color="#d9b98c"))
    for od, c in ((m.MAX_ROLL_OD, "#3a7bd5"), (80, "#e07b39")):
        ax.add_patch(Circle(roll_centre(od / 2), od / 2, fill=False, lw=1.5, ec=c, ls="--"))
        ax.add_patch(Circle(roll_centre(od / 2), 38, fill=False, lw=0.8, ec=c, ls=":"))
    for y in m.PEG_YS:
        ax.plot([-m.PEG_LEN, 0], [y, y], color="#222", lw=6.6 * 1.6, solid_capstyle="butt")
    ax.axvline(0, color="#999", lw=1)
    ax.axvspan(-m.PEG_LEN, 0, color="#eee", zorder=-1)
    ax.set_aspect("equal"); ax.set_xlim(-20, 165); ax.set_ylim(-20, 135 if m.POST_TOP < 120 else m.POST_TOP + 15)
    ax.set_title("Side view: 125 mm and 80 mm rolls (dashed)", fontsize=10)
    ax.grid(alpha=0.3); fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def iso_view(solid, path):
    mesh = mesh_of(solid)
    fig = plt.figure(figsize=(7, 5)); ax = fig.add_subplot(projection="3d")
    ax.add_collection3d(Poly3DCollection(mesh.triangles, facecolor="#444", edgecolor="#222", lw=0.05))
    b = mesh.bounds
    ax.set_xlim(b[0][0], b[1][0]); ax.set_ylim(b[0][1], b[1][1]); ax.set_zlim(b[0][2], b[1][2])
    ax.set_box_aspect(b[1] - b[0], zoom=1.0)
    ax.view_init(50, -75); ax.set_axis_off(); fig.tight_layout()
    fig.savefig(path, dpi=130); plt.close(fig)


def main():
    p = argparse.ArgumentParser(); p.add_argument("--output-dir", type=Path, required=True)
    out = p.parse_args().output_dir; out.mkdir(parents=True, exist_ok=True)
    plate, coupon = m.end_plate(), m.fit_coupon()
    parts = [export(plate, out / "duct-tape-holder-end-plate-v2.stl"),
             export(coupon, out / "duct-tape-holder-fit-coupon-v1.stl")]
    report = {"units": "mm", "peg_d": m.PEG_D, "peg_len": m.PEG_LEN, "peg_pitch": m.PEG_PITCH, "peg_ys": [round(y, 2) for y in m.PEG_YS],
              "dowel_hole": m.DOWEL_HOLE, "dowel_centres": [list(map(lambda v: round(v, 2), d)) for d in m.DOWELS],
              "rolls": check_rolls(), "parts": parts}
    (out / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    (out / "sha256.json").write_text(json.dumps(
        {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.glob("*.stl"))}, indent=2) + "\n")
    side_view(out / "side-view.png"); iso_view(plate, out / "end-plate-preview.png")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
