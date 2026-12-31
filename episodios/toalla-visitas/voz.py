"graba y comprueba las voces: transcribe cada linea y elige una toma que se entienda completa"
import sys,os,pickle; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../../motor',D]
import voces,sherpa_onnx as so,numpy as np; from scipy.signal import resample_poly; from guion import H,C
A=os.path.expanduser('~/asr/sherpa-onnx-whisper-small/small-'); r=so.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='es',task='transcribe',num_threads=4)
def oye(a):
    s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4000),resample_poly(a,160,441),np.zeros(8000)]).astype(np.float32)); r.decode_stream(s); return s.result.text
V={}
for k,L in [*[('h'+v,H[v][0]) for v in H],*[(g[0],g) for g in C]]:
    q,x=L[1],L[2]; V[k]=voces.calida(voces.toma('dilema' if q=='narrador' else q,x,8,oye)); print(k,round(len(V[k])/44100,2),'|',x,'|',oye(V[k]),flush=True)
pickle.dump(V,open('/tmp/voz_toalla.pkl','wb'))
