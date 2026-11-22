"""Regenerate the archived bracket and cover without external reference files."""
import argparse,hashlib,json
from pathlib import Path
from cad_utils import export
from pocket_model import bracket,cover,COVER_FRONT

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args();out=args.output_dir;out.mkdir(parents=True,exist_ok=True)
    b,c=bracket(),cover()
    overlap=(b^c).volume();assert abs(overlap)<1e-6,overlap
    cp=c.rotate([180,0,0]).translate([0,0,COVER_FRONT])
    parts=[export(b,out/'apollo-r-pro-1-pocket-bracket-v9b-FIT-TEST.stl'),
           export(cp,out/'apollo-r-pro-1-pillar-cover-v9c-FIT-TEST.stl')]
    report={'units':'mm','assembly_projection_mm':COVER_FRONT,
            'bracket_cover_intersection_mm3':overlap,'parts':parts,
            'scope':'Exported mesh checks only; no insertion, reference or slicer validation'}
    (out/'export-validation.json').write_text(json.dumps(report,indent=2)+'\n')
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob('*.stl')}
    (out/'sha256.json').write_text(json.dumps(hashes,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
