import subprocess,json,sys,os
d=sys.argv[1]; S=json.load(open(f'{d}/scenes.json')); PW,PH=1080,1100
os.makedirs(f'{d}/sc',exist_ok=True)
for i,(a,b,c,off,cx) in enumerate(S):
    dur=round(b-a,3); src=f'stock/{c}.mp4'
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')[:2])
    cw=round(h*PW/PH); x=int(max(0,min(w-cw,w*cx-cw/2)))
    if cw>w:
        ch=round(w*PH/PW); cr=f'crop={w}:{ch}:0:{(h-ch)//2}'
    else: cr=f'crop={cw}:{h}:{x}:0'
    if os.path.exists(f'{d}/sc/sc_{i:02d}.mp4') and os.path.getsize(f'{d}/sc/sc_{i:02d}.mp4')>1000: continue
    panel=f'{cr},scale={PW*1.12:.0f}:{PH*1.12:.0f}:flags=lanczos,zoompan=z=\'1+0.06*on/{int(dur*30)}\':d=1:s={PW}x{PH}:fps=30,unsharp=5:5:0.4'
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},eq=saturation=1.08:contrast=1.04,setsar=1[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(off),'-t',str(dur),'-i',src,'-filter_complex',fc,'-an','-r','30','-c:v','libx264','-crf','17','-preset','veryfast',f'{d}/sc/sc_{i:02d}.mp4'],check=True)
open(f'{d}/list.txt','w').write(''.join(f"file 'sc/sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i',f'{d}/list.txt','-c','copy',f'{d}/bg.mp4'],check=True)
print(d,'ok')
