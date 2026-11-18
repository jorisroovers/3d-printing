# Apollo MSR-2 toilet presence sensor wall mount

Custom two-piece mount for the toilet presence sensor: a frame screws to the
wall box and holds the sensor in its original housing; a separate smooth cover
attaches with four spring tabs. Dimensions are in millimetres.

## Files to reprint

- **Latest holder:** `msr2-mounting-frame-v2-VERTICAL-TOP-USB.stl` — sensor is
  vertical with its original side USB-C socket facing upward. The cradle is
  lowered 3 mm for cable clearance; no downward tilt is built in.
- **Matching cover:** `msr2-cover-v1-FIT-TEST.stl` — fits both holders.
- **Earlier holder:** `msr2-mounting-frame-v1-FIT-TEST.stl` — original horizontal
  cradle, kept for reference and reprints of that version.

![Latest vertical holder](vertical-frame-v2-preview.png)
![Matching cover](cover-v1-preview.png)

## Dimensions and printing

- Frame flange: 80 × 80 × 3; total frame depth: 21.8, including an 18.8 rear cradle.
- Screw-centre adjustment: 56–64.
- Assumed sensor case: 40 × 24 × 15, in its original housing.
- Cover: 85 × 85, with a 1.6 face and 6.8 installed projection from the wall.
- Print at **100% scale**, initially with **0.2 mm layers and four walls**.
- Holder: broad flat flange face on the bed, cradle upward, as exported.
- Cover: visible flat face on the bed, tabs upward, as exported.

The original conversation recorded support-free Bambu Studio slicing for the
vertical holder and cover. Recheck your slicer preview, especially the holder's
small retaining ledges. The original horizontal holder may require local support.
Fit the cover gently and check screw-head and USB plug/cable clearance.
These are fit-test designs; the latest cable route and clip fit need physical
verification. This printed mount is not an electrical insulation barrier.

## Recovery provenance

Designed in a Codex conversation on October 29–30, 2026. The original STL files
were missing when archived on November 18, 2026. These STLs were regenerated
from the original CAD source recovered from that conversation; they are not
claimed to be byte-for-byte copies of the old exports.

The original generator checks passed for watertight, single-solid meshes,
expected dimensions, and cover clearance. Historical slicing was not rerun
during recovery. SHA-256 checksums are in `sha256.json`.
