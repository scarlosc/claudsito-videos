"""Voces en espanol con Kokoro (Apache 2.0). Modelo fuera del repo; se descarga una vez:
https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin}
pip install kokoro-onnx soundfile"""
import numpy as np, os
from scipy.signal import resample_poly
DIR=os.environ.get('KOKORO','/home/claude/voz'); _k=None
# voz, velocidad, tono (>1 mas agudo)
PERS={'narrador':('em_alex',1.0,.97),'claudsito':('em_alex',.92,1.28),'tia':('ef_dora',.98,1.10),'tio':('em_santa',.95,.88)}
def di(quien,texto):
    "devuelve audio a 44100 Hz, sin silencios en los extremos"
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro; _k=Kokoro(DIR+'/kokoro-v1.0.onnx',DIR+'/voices-v1.0.bin')
    v,vel,tono=PERS[quien]; x,sr=_k.create(texto,voice=v,speed=vel/tono if tono>1 else vel,lang='es-419')
    x=resample_poly(x,int(round(44100/tono/10)),sr//10).astype(float)
    a=np.where(np.abs(x)>.012)[0]; x=x[max(0,a[0]-600):a[-1]+2500]; n=400
    x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    return x/np.sqrt((x**2).mean())*.13
