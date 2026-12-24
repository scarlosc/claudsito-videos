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
      'dilema':(1,1.06,1),   # voz 3 a ritmo rapido, para los dilemas A/B en segunda persona
      'abuela':(4,1.0,1.0),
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
