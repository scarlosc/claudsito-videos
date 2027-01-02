import sys,os,pickle; R='/home/claude/claudsito-videos/motor'; sys.path[:0]=[R,'.']
import voces,viva,sherpa_onnx as so,numpy as np; from scipy.signal import resample_poly; from guion import G
A=os.path.expanduser('~/asr/sherpa-onnx-whisper-small/small-'); r=so.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='es',task='transcribe',num_threads=2)
def oye(a): s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4000),resample_poly(a,160,441),np.zeros(8000)]).astype(np.float32)); r.decode_stream(s); return s.result.text
voces.PERS['dilema']=(5,1.13,1); V={}; t=.05; I={}
for k,q,x,p in G:
    V[k]=voces.calida(viva.viva(voces.toma(q,x,10,oye),1.25,1.08)); I[k]=t; d=len(V[k])/44100; print(k,round(t,2),round(t+d,2),oye(V[k]),flush=True); t+=d+p
print('fin',t); pickle.dump((V,I,t),open('voz.pkl','wb'))
