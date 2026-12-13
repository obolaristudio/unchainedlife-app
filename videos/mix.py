import subprocess,json,sys,os
d=sys.argv[1]; T=90.0
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'; S=B+'/sfx/'; C=B+'/sfx-cc0/'
SPEC=json.load(open(f'{d}/spec.json')); SC=json.load(open(f'{d}/scenes.json'))
KIT={
 'adipotida':{'music':'music/587.mp3','impact':E+'impact_classic.wav','riser':E+'riser_tension.wav',
   'whoosh_blk':E+'whoosh_big_gust.wav','whoosh_sc':E+'whoosh_big_cape.wav','tick':C+'typewriter_ding_01.wav','pop':S+'pop.mp3'},
 'enfuvirtida':{'music':'music/682.mp3','impact':E+'impact_deep.wav','riser':E+'riser_rush.wav',
   'whoosh_blk':E+'whoosh_big_jet.wav','whoosh_sc':E+'whoosh_big_swell.wav','tick':S+'ding.mp3','pop':S+'pop.mp3'},
}[d]
ev=[]
for a,b,*_ in SC[1:]: ev.append((KIT['whoosh_sc'],max(a-0.07,0),0.26))
for h in SPEC['hd'][1:]: ev.append((KIT['whoosh_blk'],max(h['a']-0.10,0),0.34))
for sel,t in SPEC['slide']+SPEC['pop']: ev.append((KIT['pop'],t,0.30))
for s in SPEC['stamp']:
    ev.append((KIT['riser'],max(s['a']-1.1,0),0.30)); ev.append((KIT['impact'],s['a'],0.62))
for c in SPEC.get('count',[]): ev.append((KIT['tick'],c['t']+c['dur'],0.34))
for g in SPEC.get('seq',[]):
    for i in range(0,g['n'],3): ev.append((KIT['tick'],round(g['t']+i*g['step'],2),0.16))
ev.append((KIT['impact'],0.0,0.5))
ev=[e for e in ev if e[1]<T-0.3]
cmd=['ffmpeg','-v','error','-y','-i',f'{d}/work/comp.mp4','-i',f'{d}/in/voz.wav','-i',KIT['music']]
fl=['[1:a]aresample=48000,volume=1.0,asplit[v][vk]',
    f"[2:a]aresample=48000,atrim=0:{T},volume=0.085,afade=t=in:d=1.5,afade=t=out:st={T-2.5}:d=2.5[m0]",
    '[m0][vk]sidechaincompress=threshold=0.05:ratio=9:attack=12:release=320[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.0:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',f'{d}/reel.mp4']
subprocess.run(cmd,check=True)
print(d,'mix ok ·',len(ev),'efeitos sonoros ·',subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/reel.mp4'],capture_output=True,text=True).stdout.strip())
