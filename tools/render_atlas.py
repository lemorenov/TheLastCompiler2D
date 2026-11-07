"""Schematic plans from audited collision geometry; not engine screenshots."""
from PIL import Image,ImageDraw,ImageFont
import json
from pathlib import Path
D=Path(__file__).resolve().parent.parent/'docs'
plans=json.loads((D/'plano_manifest.json').read_text());geo=json.loads((D/'geometria_detallada.json').read_text())
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f=ImageFont.truetype(font,12);small=ImageFont.truetype(font,9);big=ImageFont.truetype(font,19)
atlas=Image.new('RGB',(1360,2220),'#131f28');a=ImageDraw.Draw(atlas)
a.text((24,16),'THE LAST COMPILER — FASE 1 / DISTRIBUCION Y COLISIONES',font=big,fill='white')
a.text((24,46),'Planos esquematicos del proyecto. No son capturas de GameMaker. Escala jugable, no plano constructivo.',font=f,fill='#b4c9cf')
for index,(name,plan) in enumerate(plans.items()):
 im=Image.new('RGB',(640,392),'#e7e7de');d=ImageDraw.Draw(im)
 d.rectangle((0,0,640,34),fill='#243b46');d.text((12,8),plan['title'],font=f,fill='white')
 oy=36
 for l,t,r,b in geo[name]['solids']:d.rectangle((l,t+oy,r,b+oy),fill='#535c62')
 for x,y,w,h,kind in plan['f']:
  d.rectangle((x,y+oy,x+w-1,y+h-1+oy),fill={'mesa':'#aa855d','archivo':'#8d766b','servidor':'#50778a','consola':'#638c8c','banco':'#709b8f','mostrador':'#ae9569','pilar':'#6e7478'}[kind],outline='#263b41')
 for x,y,label in plan['zones']:d.text((x,y+oy-6),label,font=small,fill='#162c37')
 for key,x,y in geo[name]['targets']:
  color='#c69b24' if key.startswith('momo') else '#386eaf'
  d.ellipse((x-3,y+oy-3,x+3,y+oy+3),fill=color)
 x,y=geo[name]['start'];d.ellipse((x-5,y+oy-5,x+5,y+oy+5),fill='#19a87b',outline='black')
 im.save(D/(name+'.png'))
 xx=24+(index%2)*664;yy=82+(index//2)*420
 atlas.paste(im,(xx,yy))
a.text((24,2194),'Gris: colision | Madera/azul/verde: mobiliario solido | Azul: interactivo | Dorado: Momo | Verde: entrada de prueba',font=f,fill='white')
atlas.save(D/'ATLAS_DISTRIBUCION.png')
