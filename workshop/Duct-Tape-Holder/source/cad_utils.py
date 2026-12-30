"""Shared Boolean primitives and watertight STL export checks."""
import math
import numpy as np
import manifold3d as md
import trimesh

def cube(size,pos,center=True):return md.Manifold.cube(size,center).translate(pos)

def cyl(h,r,pos,r2=None):
    return md.Manifold.cylinder(h,r,r if r2 is None else r2,64).translate(pos)

def rr(w,h,r,z,height):
    pts=[]
    for cx,cy,start in [(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)]:
        for a in np.linspace(start,start+90,16,endpoint=False):
            t=math.radians(a);pts.append([cx+r*math.cos(t),cy+r*math.sin(t)])
    return md.Manifold.extrude(md.CrossSection([pts]),height).translate([0,0,z])

def mesh_of(solid):
    data=solid.to_mesh64()
    mesh=trimesh.Trimesh(np.array(data.vert_properties[:,:3],float),np.array(data.tri_verts,int),process=True)
    # Coplanar CSG unions can leave zero-area facets after STL vertex welding.
    # Remove those and duplicate faces; verify closure and volume afterwards.
    mesh.update_faces(mesh.nondegenerate_faces());mesh.update_faces(mesh.unique_faces())
    mesh.remove_unreferenced_vertices()
    return mesh

def export(solid,path):
    assert solid.status()==md.Error.NoError,str(solid.status())
    assert len(solid.decompose())==1,'Disconnected solid'
    mesh=mesh_of(solid)
    assert mesh.is_watertight and mesh.is_winding_consistent
    assert mesh.volume>0 and np.isfinite(mesh.vertices).all()
    assert abs(mesh.volume-solid.volume())<max(1e-4,solid.volume()*1e-5)
    mesh.export(path,file_type='stl')
    loaded=trimesh.load(path,force='mesh',process=True)
    assert loaded.is_watertight and loaded.is_winding_consistent and loaded.volume>0
    assert np.allclose(loaded.bounds,mesh.bounds,atol=1e-4)
    return {'file':path.name,'dimensions_mm':loaded.extents.round(4).tolist(),
            'bounds_mm':loaded.bounds.round(4).tolist(),'volume_mm3':round(loaded.volume,2),
            'triangles':len(loaded.faces),'watertight':bool(loaded.is_watertight),
            'consistent_winding':bool(loaded.is_winding_consistent),'solid_components':len(solid.decompose())}
