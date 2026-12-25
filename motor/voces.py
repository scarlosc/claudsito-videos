"""Voces en espanol con Supertonic 3 (licencia MIT) via sherpa-onnx. El modelo va fuera del repo:
mkdir -p ~/voz && cd ~/voz && curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj
pip install --break-system-packages sherpa-onnx      (variable VOZ = carpeta del modelo si es otra)
Narradores: narrador1..narrador4 (los mismos numeros que probo el dueno)."""
import numpy as np, os
from scipy.signal import resample_poly
_N='sherpa-onnx-supertonic-3-tts-int8-2026-05-11'
DIR=os.environ.get('VOZ') or next((p for p in(f'/home/claude/voz/{_N}',os.path.expanduser(f'~/voz/{_N}')) if os.path.isdir(p)),''); _t=None
# hablante, velocidad, tono (>1 mas agudo)
PERS={'narrador1':(8,1.0,1),'narrador2':(5,1.0,1),'narrador3':(1,1.0,1),'narrador4':(2,1.0,1),
      'dilema':(5,1.03,1),   # voz 2: grave y expresiva, para los dilemas A/B en segunda persona
      'filosofo':(5,.95,1),   # la misma voz 2, mas pausada, para los videos que hacen pensar
      'abuela':(4,1.0,1.0),
      'abuelo':(9,.95,.86),
      'primo':(9,.98,1.28),
      'claudsito':(7,1.0,1.3),'tia':(3,1.0,1.06),'tio':(9,.98,.94)}
def di(quien,texto):
    "devuelve audio a 44100 Hz, sin silencios en los extremos"
    global _t; import sherpa_onnx as so
    if _t is None:
        d=DIR+'/'; m=so.OfflineTtsModelConfig(num_threads=2)
        m.supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin')
        _t=so.OfflineTts(so.OfflineTtsConfig(model=m))
    sid,vel,tono=PERS[quien]; g=so.GenerationConfig(); g.sid=sid; g.num_steps=24; g.speed=vel/tono; g.extra={'lang':'es'}
    a=_t.generate(texto,g); x=resample_poly(np.array(a.samples,dtype=float),int(round(44100/tono/10)),a.sample_rate//10)
    i=np.where(np.abs(x)>.012)[0]; x=x[max(0,i[0]-600):i[-1]+2500]; n=400
    x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    return x/np.sqrt((x**2).mean())*.13

def _tono(x,sr=44100):
    "variacion de la entonacion en semitonos (mas alto = menos plano)"
    y=resample_poly(x,160,441); n=640; o=[]
    for i in range(0,len(y)-n,320):
        w=y[i:i+n]
        if np.sqrt((w**2).mean())<.03: continue
        w=w-w.mean(); a=np.correlate(w,w,'full')[n-1:]; k=45+a[45:228].argmax()
        if a[k]>.7*a[0]: o.append(16000/k)
    if len(o)<8: return 0
    st=12*np.log2(np.array(o)/np.median(o)); st=st[np.abs(st)<11]; return float(np.std(st))
def toma(quien,texto,n=8,revisa=None):
    """graba n tomas y se queda con la de entonacion mas viva entre las de duracion normal.
    revisa: funcion opcional (audio)->texto para descartar tomas mal pronunciadas"""
    import re,unicodedata
    lim=lambda s: re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).split()
    T=[di(quien,texto) for _ in range(n)]; m=np.median([len(a) for a in T]); C=[a for a in T if abs(len(a)/m-1)<.14] or T
    C.sort(key=lambda a:-min(_tono(a),5.2))
    if revisa:
        ob=lim(texto); best=None
        for a in C:
            oi=lim(revisa(a)); ok=sum(w in oi for w in ob)/max(1,len(ob))
            if ok>=.85: return a
            if best is None or ok>best[0]: best=(ok,a)
        return best[1]
    return C[0]
def calida(x):
    "cuerpo y brillo suaves, compresion ligera; sin eco"
    from scipy.signal import butter,sosfilt
    lo=sosfilt(butter(1,190,'low',fs=44100,output='sos'),x); pr=sosfilt(butter(1,[2600,5200],'band',fs=44100,output='sos'),x); hs=sosfilt(butter(2,70,'high',fs=44100,output='sos'),x+.32*lo+.18*pr)
    e=np.sqrt(np.convolve(hs**2,np.ones(1323)/1323,'same'))+1e-4; g=np.clip((.13/e)**.32,.55,1.7); y=hs*g; return y/np.sqrt((y**2).mean())*.135
