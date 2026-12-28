"""Caster brackets for the rattan chest, mm. Usage: bracket.py front|back out.stl
 z=0 is the underside (caster plate side). Print open side up."""
import sys, math
from manifold3d import Manifold as M, CrossSection as C
import trimesh, numpy as np
FOOT = 31                      # inner square, tightened from 32 after the first test print
FOOT_H = 27                    # wall height above the floor, 22 + 5
HOLE = 5
HOLES = {'back':  [(x*29.5/2, y*23.5/2) for x in (1,-1) for y in (1,-1)],
         'front': [(28.5/2, 0), (-28.5/2, 0)]}[sys.argv[1]]
# chosen
WALL = 3                       # same as the diaper station holders
FLOOR = 7                      # M5x10 DIN 965: 10 - ~2.5 head - ~1.2 plate = ~6.3 in the plastic
PITCH = 0.8                    # M5 coarse
O = FOOT + 2*WALL; H = FLOOR + FOOT_H
RMAJ = HOLE/2; RMIN = RMAJ - 0.5413*PITCH
def thread(h):                 # twisted extrusion of the 60 degree profile, right-handed
    N=64; pts=[]
    for i in range(N):
        u=abs(i/N-.5)*2        # 0 at groove, 1 at crest
        f=min(1,max(0,(u-1/8)/(3/4-1/8)))
        r=RMAJ-(RMAJ-RMIN)*f; a=2*math.pi*i/N
        pts.append((r*math.cos(a),r*math.sin(a)))
    return M.extrude(C([pts]),h,int(h/PITCH*32),360*h/PITCH)
b=M.cube((O,O,H),True).translate((0,0,H/2))-M.cube((FOOT,FOOT,FOOT_H+1),True).translate((0,0,FLOOR+(FOOT_H+1)/2))
t=thread(FLOOR+.2).translate((0,0,-.1))+M.cylinder(.7,RMAJ,circular_segments=120).translate((0,0,-.1))
for x,y in HOLES: b-=t.translate((x,y,0))
b=b.simplify(0.004); m=b.to_mesh(); t=trimesh.Trimesh(np.array(m.vert_properties)[:,:3],np.array(m.tri_verts))
print('watertight',t.is_watertight,'size',t.extents.round(3),'cm3',round(t.volume/1000,1),'bodies',len(b.decompose()))
s=lambda z:b.slice(z)
for p in b.slice(4).to_polygons():
    if np.ptp(p,axis=0).max()<6:
        c=(p.max(0)+p.min(0))/2; d=min(HOLES,key=lambda h:np.hypot(*(c-h))); q=np.hypot(*(p-np.array(d)).T)
        print('hole at',d,'thread minor/major',round(q.min()*2,2),round(q.max()*2,2))
t.export(sys.argv[2])
r=trimesh.load(sys.argv[2]); print('STL reloaded: watertight',r.is_watertight,'winding',r.is_winding_consistent,'faces',len(r.faces),'size',r.extents.round(3))
q=r.vertices[(r.vertices[:,2]>FLOOR+FOOT_H-.01)]; i=q[np.abs(q).max(1)>0]; i=i[np.maximum(abs(i[:,0]),abs(i[:,1]))<FOOT/2+.5]
print('pocket opening',np.ptp(i[:,:2],axis=0).round(3))
