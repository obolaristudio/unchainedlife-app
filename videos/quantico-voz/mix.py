# Mixagem: voz + trilha baixinha com ducking + SFX (whoosh nas trocas, pop nos rótulos, impacto nos carimbos).
import subprocess, numpy as np
from scenes import S
T = 159.9; SR = 44100; ROOT = '/home/user/unchainedlife-app/brand/'
def load(p):
    r = subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
N = int(T*SR); out = np.zeros((N,2),np.float32)
voz = load('assets/voz.wav'); out[:len(voz)] += voz[:N]
# trilha Mixkit 625, ~-17 dB, com ducking pela envoltória da voz
mus = load('hf/assets/m625.mp3')[int(8*SR):int(8*SR)+N]
env = np.abs(voz[:,0]); k = int(0.25*SR)
env = np.convolve(env, np.ones(k)/k, 'same'); env = np.pad(env,(0,max(0,N-len(env))))[:N]
duck = np.where(env>0.02, 0.10, 0.16).astype(np.float32)
duck = np.convolve(duck, np.ones(k)/k, 'same').astype(np.float32)
fade = np.ones(N,np.float32); f = int(1.5*SR); fade[:f]=np.linspace(0,1,f); fade[-f:]=np.linspace(1,0,f)
out[:len(mus)] += mus*(duck*fade)[:len(mus),None]
def put(p,t,g):
    s = load(p)*g; i = int(t*SR); e = min(N,i+len(s)); out[i:e] += s[:e-i]
wh = [ROOT+'sfx-earshot/whoosh_fast_crisp.wav', ROOT+'sfx-earshot/whoosh_big_gust.wav']
for n,(a,*_) in enumerate(S[1:]): put(wh[n%2], max(0,a-0.15), 0.16)
put(ROOT+'sfx-earshot/impact_deep.wav', 0.0, 0.45)
for t in [13.0,46.6,73.95,80.3,137.75]: put(ROOT+'sfx-earshot/impact_deep.wav', t, 0.30)
for t in [59.2,66.7,82.4,111.6,146.6,4.2,117.4]: put(ROOT+'sfx/pop.mp3', t, 0.35)
for t in [95.4,149.7,102.0]: put(ROOT+'sfx/ding.mp3', t, 0.30)
for t in [25.2,29.0,68.6,104.2]: put(ROOT+'sfx-earshot/riser_rush.wav', t, 0.18)
pk = np.abs(out).max(); out *= min(1.0, 0.89/pk)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar',str(SR),'hf/assets/mix.wav'],input=out.tobytes(),check=True)
print('mix ok')
