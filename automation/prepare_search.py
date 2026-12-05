"""Prepare an idealized, weather-conditioned candidate. Not a historical prediction."""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil


def change(text,name,value):
    return re.sub(r'(?m)^(\s*'+re.escape(name)+r'\s*=)[^!\n]*',lambda m:m.group(1)+' '+str(value)+', ',text)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--shared',type=Path,required=True);p.add_argument('--candidate',required=True);p.add_argument('--objective',choices=['half','two_thirds','largest','fastest','compute'],required=True);p.add_argument('--variant',type=int,choices=[0,1],required=True);a=p.parse_args()
    root=Path(__file__).resolve().parents[1];engine=root/'.local/engine';shared=json.loads(a.shared.read_text())
    if shared['metadata']['vs']['units'] not in ('m/s','m s-1'):raise ValueError('Confirm wind-speed units before conversion')
    candidate=engine/'burnament-search'/a.candidate
    if candidate.exists():raise FileExistsError('Preserve candidate inputs')
    candidate.mkdir(parents=True);base=json.loads((root/'config/native-case.json').read_text());case=copy.deepcopy(base)
    case['scenario_id']='explore-'+a.objective+'-'+str(a.variant);case['purpose']='native-smoke'
    weather_index=0 if a.objective=='compute' else a.variant
    wind=shared['values']['vs'][weather_index if a.objective in ('half','compute') else a.variant+1]
    moisture=6. if a.objective=='compute' else ([6.,10.][a.variant] if a.objective=='half' else [3.,6.][a.variant])
    relative='burnament-search/'+a.candidate
    # Native conventions and sampling decisions are documented in docs/optimization.md.
    import numpy as np
    import rasterio
    source=engine/'burnament-smoke-inputs'
    for name in ['landscape.tif','ws.tif','wd.tif','m1.tif','m10.tif','m100.tif','adj.tif','phi.tif']:shutil.copyfile(source/name,candidate/name)
    # gridMET vs is a daily 10 m speed. Explicitly declare kph/10 m to ELMFIRE.
    with rasterio.open(candidate/'ws.tif','r+') as f:f.write(np.full((f.height,f.width),wind*3.6,dtype='float32'),1)
    for name,value in [('m1',moisture),('m10',moisture),('m100',shared['values']['fm100'][weather_index])]:
        with rasterio.open(candidate/(name+'.tif'),'r+') as f:f.write(np.full((f.height,f.width),value,dtype='float32'),1)
    if a.objective=='two_thirds':
        with rasterio.open(candidate/'landscape.tif','r+') as f:
            fuel=f.read(4);yy,xx=np.indices(fuel.shape);fuel[((xx//8+yy//8)%2)==1]=104 if a.variant else 101;f.write(fuel,4)
    text=(source/'elmfire.data').read_text().replace(str(source),str(candidate));text=change(text,'SIMULATION_TSTOP',1800.0)
    text=text.replace("DT_METEOROLOGY                 = 3600.0", "DT_METEOROLOGY                 = 3600.0\nWS_IN_KPH = .TRUE.\nWS_AT_10M = .TRUE.")
    if a.objective=='compute':text=change(text,'TARGET_CFL',[.1,.2][a.variant])
    (candidate/'elmfire.data').write_text(text)
    case['argv'][1]='{engine_root}/'+relative+'/elmfire.data'
    case['datasets'][0]['files']=[relative+'/'+f.name for f in sorted(candidate.iterdir()) if f.suffix in ('.tif','.data')]
    case['parameter_inventory']['coverage']='declared-only; not a complete effective inventory'
    case['data_coverage']='declared-only'
    receipt=candidate/'commons-input-receipt.json';receipt.write_text(json.dumps(shared['receipt'],indent=2)+'\n')
    case['datasets'].append(dict(dataset_id='gridmet-exploration-weather',version='2020-08-14-to-16',role='model-input',files=[relative+'/commons-input-receipt.json']))
    case['exploration']=dict(objective=a.objective,variant=a.variant,wind_m_s=wind,moisture_percent=moisture,shared_input_sha256=hashlib.sha256(a.shared.read_bytes()).hexdigest(),officially_rankable=False)
    (candidate/'case.json').write_text(json.dumps(case,indent=2)+'\n');print(candidate/'case.json')


if __name__=='__main__':main()
