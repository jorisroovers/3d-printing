# Rattan chest caster brackets

Cups that slide over the square feet of a rattan storage chest, with small
plate casters bolted underneath. Dimensions are in millimetres.

## Files

Print two of each:

- `front-foot-caster-bracket.stl`: fixed caster, 2 holes, 28.5 apart
- `back-foot-caster-bracket.stl`: swivel caster, 4 holes, 29.5 × 23.5

![Front bracket](front-preview.jpg)
![Back bracket](back-preview.jpg)

## Dimensions and printing

- Inner square: 31; walls: 3 thick, 27 high; floor: 7; outside: 37 × 37 × 34.
- Holes are threaded for M5. Use M5×10 countersunk bolts (DIN 965), 12 in total.
- Print open side up, without supports. Tighten the bolts gently.

`bracket.py` generates both (needs `manifold3d`, `trimesh` and `numpy`):

    python bracket.py front front-foot-caster-bracket.stl
    python bracket.py back back-foot-caster-bracket.stl
