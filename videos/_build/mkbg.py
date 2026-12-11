import json,subprocess,sys,os
d=sys.argv[1]; os.chdir(d)
cfg=json.load(open('cfg.json')); S=cfg['scenes']; T=cfg['T']
PW,PH=1080,1100
for i,sc in enumerate(S):
    a=sc[0]; b=S[i+1][0] if i+1<len(S) else T
    dur=round(b-a,3); src=f"stock/{sc[1]}.mp4"; off=sc[2]
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')[:2])
    if h>w: panel=f'scale={PW}:-2,crop={PW}:{PH}'
    else:
        cw=round(h*PW/PH); x=int(max(0,min(w-cw,(w-cw)/2)))
        panel=f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.4'
    z=1.0+0.07*(i%2); zz='zoompan=z=\'min(zoom+0.0012,1.12)\':d=1:x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':s=%dx%d:fps=30'%(PW,PH)
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},{zz},eq=saturation=1.08:contrast=1.04,setsar=1[p];"
        f"[b]scale=-2:1920,crop=1080:1920,boxblur=28:3,eq=brightness=-0.22:saturation=0.75,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(off),'-t',str(dur),'-stream_loop','2','-i',src,'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-r','30',f'sc_{i:02d}.mp4'],check=True)
    print('scene',i,dur,sc[1],flush=True)
open('list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','list.txt','-c','copy','bg.mp4'],check=True)
print('bg ok')
