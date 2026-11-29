import sys,json,subprocess
d,mus,T=sys.argv[1],sys.argv[2],float(sys.argv[3])
cfg=json.load(open(f'{d}/sfx.json'))
B='/home/user/unchainedlife-app/brand/'
SF={'whoosh':B+'sfx/whoosh.mp3','impact':B+'sfx/impact.mp3','pop':B+'sfx/pop.mp3','ding':B+'sfx/ding.mp3','hit':B+'sfx-earshot/impact_punch.wav'}
VOL={'whoosh':0.18,'impact':0.5,'pop':0.3,'ding':0.35,'hit':0.45}
ins=['-i',f'{d}/voz.wav','-i',mus]; fc=[]; labs=[]
for k,(name,t) in enumerate(cfg):
    ins+=['-i',SF[name]]; ms=int(t*1000)
    fc.append(f'[{k+2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={VOL[name]},adelay={ms}|{ms}[s{k}]'); labs.append(f'[s{k}]')
fc.append('[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit[v1][v2]')
fc.append(f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},volume=0.16,afade=t=in:d=1.5,afade=t=out:st={T-3}:d=3[m]')
fc.append('[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md]')
fc.append(f'[v1][md]{"".join(labs)}amix=inputs={2+len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[a]','-ar','48000',f'{d}/mix.wav'],check=True)
# sfx-only track
fc2=[x.replace(f'[{0}:a]','[0:a]') for x in fc[:len(cfg)]]
print('mix ok')
