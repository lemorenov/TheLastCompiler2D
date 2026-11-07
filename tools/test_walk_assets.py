"""Asset integrity and mechanical registration, not a claim of animation quality."""
from pathlib import Path
from PIL import Image
import json
R=Path(__file__).resolve().parents[1];P=R/'work';report=json.loads((R/'docs/alignment_054.json').read_text());checks=0
for who,info in report.items():
 w,h=(48,48) if who=='mutante' else (24,32)
 for f in info['frames']:
  x,y=f['offset'];sw,sh=f['size'];assert x>=0 and y>=0 and x+sw<=w and y+sh<=h-1,(who,f);checks+=1
 for direction in ['down','left','right','up']:
  prefix='alan_walk' if who=='original' else who;n=f'spr_{prefix}_{direction}';d=json.loads((P/f'sprites/{n}/{n}.yy').read_text())
  assert len(d['frames'])==4 and d['sequence']['length']==4
  assert (d['sequence']['xorigin'],d['sequence']['yorigin'])==(w//2,h-1)
  for f in d['frames']:
   im=Image.open(P/f'sprites/{n}/{f["name"]}.png').convert('RGBA');assert im.size==(w,h)
   # Canvas edge stays transparent; floor is one pixel above the bottom origin.
   a=im.getchannel('A');assert a.crop((0,h-1,w,h)).getbbox() is None
   layer=list((P/f'sprites/{n}/layers/{f["name"]}').glob('*.png'));assert len(layer)==1
   assert im.tobytes()==Image.open(layer[0]).convert('RGBA').tobytes();checks+=1
print(json.dumps({'checks':checks,'actors':list(report),'limits':'No automatic semantic test for direction or foot anatomy; contact sheet reviewed separately.'}))
