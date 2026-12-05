"""Export native exploration geometry without claiming tournament eligibility."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import re
import numpy as np
import rasterio
from rasterio.transform import from_origin


def main():
    root=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    module=root.parent/'administration-/automation/probe_geometry.py';spec=importlib.util.spec_from_file_location('geometry_export',module);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
    run=a.run.resolve();candidate=run.name;limitations=['Weather-conditioned idealized/sample case; not a historical reconstruction.','Effective parameter/data inventories and scientific review remain incomplete.']
    source=next(run.glob('time_of_arrival*.bil'))
    with rasterio.open(source) as src:
        arrival=src.read(1,masked=True);transform=src.transform;native_crs=src.crs
    with rasterio.open(root/'.local/engine/burnament-search'/candidate/'landscape.tif') as landscape:
        if landscape.transform!=transform:raise ValueError('Arrival/input affine mismatch')
        if native_crs is not None and native_crs!=landscape.crs:raise ValueError('Arrival/input CRS mismatch')
        crs=dict(kind='projected',units='metre',wkt=landscape.crs.to_wkt())
    times=list(range(0,1801,60));masks=[np.asarray((~np.ma.getmaskarray(arrival))&(arrival.filled(-1)>=0)&(arrival.filled(-1)<=t)) for t in times];sources=[source]
    g.export(masks,times,transform,crs,run,a.output,root.name,candidate,sources,limitations)


if __name__=='__main__':main()
