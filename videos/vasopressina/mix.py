import sys,json,subprocess,numpy as np,importlib.util
name,music=sys.argv[1],sys.argv[2]; K=1.03; SR=44100
spec=importlib.util.spec_from_file_location('c',f'/tmp/w/{name}/cfg.py'); C=importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
def load(f):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
B='/home/user/unchainedlife-app/brand/sfx/'
sx={k:load(B+k+'.mp3') for k in ['whoosh','pop','impact','ding']}
T=C.T; tr=np.zeros(int((T+1)*SR),np.float32)
def put(k,t,v):
    a=sx[k]*v; i=int(t*SR); n=min(len(a),len(tr)-i)
    if n>0: tr[i:i+n]+=a[:n]
S=json.load(open(f'/tmp/w/{name}/scenes_s.json'))
for sc in S[1:]: put('whoosh',max(0,sc[0]-0.12),0.18)
put('impact',0.0,0.45)
for a,b,inner,kind,top in C.EL:
    t=a/K
    if kind=='stamp': put('impact',t,0.5)
    elif kind in('pill','pop','drop'): put('pop',t,0.28)
for sel,a,to,d in C.COUNT: put('ding',a/K+d,0.35)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'/tmp/w/{name}/sfx.wav'],input=tr.tobytes(),check=True)
v=f'/tmp/w/a/{name}_f.wav'
fc=(f"[0:a]aformat=sample_rates={SR}:channel_layouts=stereo,asplit[v][vk];"
    f"[1:a]aformat=sample_rates={SR}:channel_layouts=stereo,atrim=0:{T},volume=0.16,afade=t=in:d=1.5,afade=t=out:st={T-2.5}:d=2.5[m];"
    f"[m][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];"
    f"[2:a]aformat=sample_rates={SR}:channel_layouts=stereo[s];"
    f"[v][md][s]amix=inputs=3:normalize=0,atrim=0:{T},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',v,'-i',music,'-i',f'/tmp/w/{name}/sfx.wav','-filter_complex',fc,'-map','[out]','-ar',str(SR),f'/tmp/w/{name}/mix.wav'],check=True)
print('mix ok')
