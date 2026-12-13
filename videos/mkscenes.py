import subprocess,json,sys,os
d=sys.argv[1]; S=json.load(open(f'{d}/scenes.json')); PW,PH=1080,1100
os.makedirs(f'{d}/work',exist_ok=True)
for i,(a,b,c,off,cx) in enumerate(S):
    dur=round(b-a,3); src=f'{d}/stock/{c}.mp4'
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')[:2])
    if cx is None or h>w: panel=f'scale={PW}:-2,crop={PW}:{PH}'
    else:
        cw=round(h*PW/PH); x=int(max(0,min(w-cw,w*cx-cw/2)))
        panel=f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.5'
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},setsar=1[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-stream_loop','3','-ss',str(off),'-t',str(dur),'-i',src,
                    '-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast',f'{d}/work/sc_{i:02d}.mp4'],check=True)
open(f'{d}/work/list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i',f'{d}/work/list.txt','-c','copy',f'{d}/work/bg.mp4'],check=True)
print(d,'bg ok',subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/work/bg.mp4'],capture_output=True,text=True).stdout.strip())
