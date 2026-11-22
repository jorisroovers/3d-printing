"""V9c cover with fully filled corners, paired with the unchanged V9b bracket."""
from cad_utils import rr, cube, cyl

TAPE=0.8
PCB_REAR=12.4
COVER_FRONT=28.9
TOP_BLOCKS=[(-8,30.9),(8,30.9)]

def bracket():
    b=rr(85,85,7,0,2.2)-rr(45.6,51,1,-1,5)
    # Two broad blocks beside the upper screw replace the slender upper post.
    # Their lower edges overlap the PCB's clear top edge in the seated position.
    # The board is inserted forward/angled, then seated back against the blocks.
    for x,y in TOP_BLOCKS:b=b+cube([6,6,10.3],[x,y,7.25])
    for x in [-20,20]:b=b+cube([2,2,10.3],[x,-27.5,7.25])
    # Keep the plate aperture open behind the PCB's populated rear face.
    p=cube([49,3,13.9],[0,-30,6.95])
    p=p+cube([49,2,26],[0,-31.5,13])
    p=p+cube([49,12,2],[0,-24.5,25])
    for x in [-23.5,23.5]:p=p+cube([2,12,23.9],[x,-24.5,14.05])
    # Screwdriver recess through the lower pocket, with a continuous base below.
    p=p-cyl(30,4.2,[0,-30,2.15])
    b=b+p
    for y in [-30,30]:
        b=b-cyl(32,1.9,[0,y,-1])-cyl(1.5,1.9,[0,y,.8],3.7)
    return b

def cover():
    outer=rr(69,77,7,3,25.9)
    c=outer-rr(66.6,74.6,5.8,2.9,24.8)
    # Keep the inner faces at |x|=25, |y|=29, but extend beyond the outside
    # envelope before clipping. This fills each rounded corner completely,
    # rather than leaving 0.3 mm slots beside the straight inner walls.
    for x in [-31,31]:
        for y in [-35,35]:c=c+(cube([12,12,24.9],[x,y,15.45])^outer)
    return c

def contacts():
    return [(x,y) for x in [-28.6,28.6] for y in [-32.6,32.6]]
