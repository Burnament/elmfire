"""Generate the documented idealized ELMFIRE smoke inputs; no external data fetched."""
import argparse
from pathlib import Path
import numpy as np
import rasterio
from rasterio.transform import from_origin


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--engine-root',type=Path,default=Path('.local/engine'));a=parser.parse_args()
    root=a.engine_root.resolve();out=root/'burnament-smoke-inputs'
    if out.exists():raise FileExistsError('Preserve existing smoke inputs; select a fresh engine directory')
    out.mkdir(parents=True)
    meta=dict(driver='GTiff',width=64,height=64,crs='EPSG:32613',transform=from_origin(500000,4421600,25,25))
    with rasterio.open(out/'landscape.tif','w',count=8,dtype='int16',**meta) as f:
        for i,value in enumerate([0,0,0,102,0,0,0,0],1):f.write(np.full((64,64),value,dtype='int16'),i)
    for name,value in dict(ws=10,wd=180,m1=3,m10=3,m100=3,adj=1,phi=1).items():
        with rasterio.open(out/(name+'.tif'),'w',count=1,dtype='float32',**meta) as f:f.write(np.full((64,64),value,dtype='float32'),1)
    template=Path(__file__).with_name('smoke-namelist.in').read_text()
    (out/'elmfire.data').write_text(template.replace('{inputs}',str(out)))
    print('Created idealized smoke inputs; these are not historic observations.')


if __name__=='__main__':main()
