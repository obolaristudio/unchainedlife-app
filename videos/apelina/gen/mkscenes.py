import subprocess,json,sys,os
d=sys.argv[1]; S=json.load(open(f'{d}/scenes.json')); PW,PH=1080,1100
os.makedirs(f'{d}/sc',exist_ok=True)
for i,(a,b,c,off) in enumerate(S):
    dur=round(b-a,3); src=f'stock_tmp/{c}.mp4'
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(','))
    if h>w: panel=f'scale={PW}:-2,crop={PW}:{PH}'
    else:
        cw=round(h*PW/PH); x=int((w-cw)/2)
        panel=f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.5'
    # slow zoom drift inside scene
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},zoompan=z='min(1+0.0009*on,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={PW}x{PH}:fps=30,setsar=1[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.2:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-ss',str(off),'-t',str(dur),'-i',src,'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-r','30',f'{d}/sc/sc_{i:02d}.mp4'],check=True)
open(f'{d}/sc/list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i',f'{d}/sc/list.txt','-c','copy',f'{d}/hf/assets/bg.mp4'],check=True)
print('ok',d)
