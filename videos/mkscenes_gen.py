import json, subprocess, sys, os
D=sys.argv[1]; MIN=float(sys.argv[2]) if len(sys.argv)>2 else 3.0
os.chdir(D)
W=json.load(open('vwords.json')); T=round(W[-1]['e']+0.9,2)
clips=sorted(os.listdir('stock'))
clips=[c[:-4] for c in clips if c.endswith('.mp4')]
order=json.load(open('clip_order.json'))
# candidate cut points = word starts
cands=[w['s'] for w in W]
n=len(order)
# build n scenes of roughly equal length snapped to nearest word start
bounds=[0.0]
for i in range(1,n):
    tgt=T*i/n
    bounds.append(min(cands,key=lambda x:abs(x-tgt)))
bounds=sorted(set(bounds)); 
while len(bounds)<n: bounds.append(T-0.5)
bounds=bounds[:n]
S=[]
for i,c in enumerate(order):
    a=bounds[i]; b=bounds[i+1] if i+1<n else T
    S.append([round(a,2),round(b,2),c])
json.dump(S,open('scenes.json','w'))
PW,PH=1080,1100
for i,(a,b,c) in enumerate(S):
    d=round(b-a,3); src=f'stock/{c}.mp4'
    info=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split('\n')
    w,h=map(int,info[0].split(',')[:2]); dur=float(info[-1])
    off=round(max(0.0,min(dur-d-0.1, dur*0.12)),2)
    if h>w: panel=f'scale={PW}:-2,crop={PW}:{PH}'
    else:
        cw=round(h*PW/PH); x=int(max(0,min(w-cw,w*0.5-cw/2)))
        panel=f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.5'
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},setsar=1[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    r=subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(off),'-t',str(d),'-i',src,'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast',f'sc_{i:02d}.mp4'])
    if r.returncode: print('FAIL',c); sys.exit(1)
open('list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','list.txt','-c','copy','bg.mp4'],check=True)
print('scenes',len(S),'T',T)
