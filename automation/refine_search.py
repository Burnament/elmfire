"""Reproduce v2/v3 fixed-horizon refinements from a prepared v0 seed; no official ranking."""
import argparse
from pathlib import Path
import json,shutil,struct


def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--objective',choices=['half','two_thirds','largest','fastest'],required=True);p.add_argument('--variant',type=int,choices=[2,3],required=True);a=p.parse_args();objective,variant=a.objective,a.variant
    engine=root/'.local/engine'
    seed='half-v0' if objective in ('half','largest','fastest') else 'two_thirds-v0'
    previous=engine/'burnament-search'/seed;target=engine/'burnament-search'/f'{objective}-v{variant}'
    if target.exists():raise FileExistsError('Preserve prior candidates')
    shutil.copytree(previous,target);case=json.loads((previous/'case.json').read_text());old='burnament-search/'+seed;new='burnament-search/'+target.name
    case=json.loads(json.dumps(case).replace(old,new));case['scenario_id']='explore-'+target.name;case['exploration'].update(objective=objective,variant=variant)
    import rasterio,numpy as np
    with rasterio.open(target/'landscape.tif','r+') as f:
     fuel=np.full((f.height,f.width),104 if objective in ('half','largest','fastest') else 102,dtype='int16')
     if objective=='two_thirds':
      yy,xx=np.indices(fuel.shape);spacing=8 if variant==2 else 4;fuel[(xx%spacing==0)&(yy%spacing==0)]=91;fuel[f.height//2,f.width//2]=102
     f.write(fuel,4)
    with rasterio.open(target/'wd.tif','r+') as f:f.write(np.full((f.height,f.width),[0.,45.][variant-2],dtype='float32'),1)
    text=(target/'elmfire.data').read_text().replace(str(previous),str(target));(target/'elmfire.data').write_text(text)
    (target/'case.json').write_text(json.dumps(case,indent=2)+'\n')


if __name__=='__main__':main()
