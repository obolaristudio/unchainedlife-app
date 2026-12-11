import json,subprocess,sys,os
d=sys.argv[1]; os.chdir(d)
cfg=json.load(open('cfg.json')); T=cfg['T']; S=cfg['scenes']; H=cfg['heads']; ST=cfg.get('stamps',[])
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'
KIT=json.load(open('kit.json'))
ev=[]
for i,sc in enumerate(S[1:],1): ev.append((KIT['whoosh'][i%len(KIT['whoosh'])], max(sc[0]-0.07,0), 0.34))
for a,b,m,s in H[1:]: ev.append((KIT['pop'], max(a-0.05,0), 0.38))
ev.append((KIT['impact'], 0.0, 0.55))
for t,dur,tx,top in ST:
    ev.append((KIT['riser'], max(t-1.4,0), 0.28)); ev.append((KIT['hit'], t, 0.6))
ev.append((KIT['ding'], cfg['cta'][0], 0.45))
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','voz.wav','-i','music.mp3']
fl=['[1:a]aresample=48000,volume=1.0[v]',
    f'[2:a]aresample=48000,aloop=loop=2:size=2e9,atrim=0:{T},volume=0.085,afade=t=in:d=1.2,afade=t=out:st={T-2.5}:d=2.5[m0]',
    '[v]asplit=2[vv][vd]','[m0][vd]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=320[m]']
lab=['[vv]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reel.mp4']
subprocess.run(cmd,check=True); print('mixed',len(ev),'sfx')
