"""Original procedural sound assets, deterministic, no external samples. Run at project root."""
from pathlib import Path
import json, re, wave
import numpy as np
RATE=22050
rng=np.random.default_rng(1515)
root=Path('work'); project=root/'TheLastCompiler2D.yyp'; data=json.loads(re.sub(r',\s*([}\]])',r'\1',project.read_text()))
def save(key,signal):
    name='snd_tlc_'+key; folder=root/'sounds'/name;folder.mkdir(parents=True,exist_ok=True)
    signal=signal-np.mean(signal)
    fade=min(220,len(signal)//4);signal[:fade]*=np.linspace(0,1,fade);signal[-fade:]*=np.linspace(1,0,fade)
    signal=signal/max(1,np.max(np.abs(signal))/.65)
    with wave.open(str(folder/(name+'.wav')),'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(RATE);f.writeframes((signal*32767).astype('<i2').tobytes())
    yy={'$GMSound':'','%Name':name,'resourceType':'GMSound','resourceVersion':'2.0','name':name,
        'audioGroupId':{'name':'audiogroup_default','path':'audiogroups/audiogroup_default'},
        'bitDepth':1,'bitRate':128,'compression':0,'conversionMode':0,'duration':len(signal)/RATE,
        'parent':{'name':'TheLastCompiler2D','path':'TheLastCompiler2D.yyp'},'preload':False,
        'sampleRate':RATE,'soundFile':name+'.wav','type':0,'volume':1.0}
    (folder/(name+'.yy')).write_text(json.dumps(yy,indent=2)+'\n')
    ref={'id':{'name':name,'path':f'sounds/{name}/{name}.yy'}}
    if not any(r['id']['name']==name for r in data['resources']):data['resources'].append(ref)
def t(duration):return np.arange(round(RATE*duration))/RATE
for key,dur,freq,decay,noisiness in [('paso',.16,95,32,.35),('pistola',.28,100,24,.7),('escopeta',.55,62,12,.8),('magnum',.45,75,15,.65),('cuchillo',.18,430,22,.3),('puerta',.34,130,13,.24),('herida',.32,68,15,.32)]:
    x=t(dur);s=(np.sin(2*np.pi*(freq*x+30*x*np.exp(-x*25)))+rng.normal(0,noisiness,len(x)))*np.exp(-x*decay)*.45;save(key,s)
for key,notes in [('hack_ok',[660,880,1100]),('recoger',[520,780]),('guardado',[440,660,880]),('error',[180,130]),('alarma',[620,420,620,420]),('recarga',[1800,1100]),('jefe',[90,65])]:
    chunks=[]
    for freq in notes:
        x=t(.12 if key!='jefe' else .24);s=np.sin(2*np.pi*freq*x)*np.sin(np.pi*x/(len(x)/RATE))**2*.26
        chunks.extend([s,np.zeros(round(RATE*.035))])
    save(key,np.concatenate(chunks))
x=t(8)
# Integer cycles over eight seconds; soft amplitude modulation and no sample seam jump.
save('ambiente',(.12*np.sin(2*np.pi*55*x)+.07*np.sin(2*np.pi*82.5*x)+.035*np.sin(2*np.pi*110.125*x))*(.7+.3*np.cos(2*np.pi*x/8)))
# 0.64: puerta secreta (sala de profesores): retumbe grave de piedra y un acorde menor que se abre.
x=t(2.2)
golpe=np.sin(2*np.pi*(46*x+6*np.sin(2*np.pi*3*x)))*np.exp(-x*1.6)*.5
acorde=sum(np.sin(2*np.pi*f*x)*np.clip((x-d)*8,0,1)*np.exp(-np.clip(x-d,0,None)*1.2)*.16 for f,d in [(220,.35),(261.63,.55),(329.63,.75),(440,.95)])
save('secreto',golpe+acorde)
project.write_text(json.dumps(data,indent=2)+'\n')
