import subprocess,json,sys,os
name=sys.argv[1]; K=1.03
S=json.load(open(f'/tmp/w/{name}/scenes.json')); T=float(sys.argv[2]); PW,PH=1080,1100
S=[[round(a/K,2),round(b/K,2),c,o,cx] for a,b,c,o,cx in S]; S[-1][1]=T
json.dump(S,open(f'/tmp/w/{name}/scenes_s.json','w'))
os.chdir(f'/tmp/w/{name}')
def one(i):
    a,b,c,off,cx=S[i]; d=round(b-a,3); src=f'/tmp/w/stock/{c}.mp4'
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(','))
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    off=min(off,max(0,dur-d-0.1))
    loop=['-stream_loop','-1'] if dur<d+off+0.1 else []
    if h>w: panel=f'scale={PW}:-2,crop={PW}:{PH}'
    else:
        cw=round(h*PW/PH); x=int(max(0,min(w-cw,w*cx-cw/2)))
        panel=f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.5'
    # slow zoom drift + entry zoom 1.12->1
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},setsar=1,zoompan=z='if(lt(on,8),1.12-0.015*on,1+0.0006*(on-8))':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={PW}x{PH}:fps=30[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.2:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    subprocess.run(['ffmpeg','-loglevel','error','-y',*loop,'-ss',str(off),'-t',str(d),'-i',src,'-filter_complex',fc,'-an','-r','30','-c:v','libx264','-crf','17','-preset','veryfast',f'sc_{i:02d}.mp4'],check=True)
from concurrent.futures import ThreadPoolExecutor
list(ThreadPoolExecutor(6).map(one,range(len(S))))
open('list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','list.txt','-c','copy','bg.mp4'],check=True)
print('ok',subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','bg.mp4'],capture_output=True,text=True).stdout)
