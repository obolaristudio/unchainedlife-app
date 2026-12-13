import subprocess
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'; T=80.6
HO=[0.3,6.28,9.46,21.3,25.98,33.3,36.56,46.9,54.5,59.6,67.3,70.82]
BRL=[19.0,31.1,44.3,52.3,56.7,64.7]
ev=[]
for t in HO:
    if all(abs(t-b)>0.3 for b in BRL): ev.append(('sfx/holo.wav',t,.5))
for t in BRL: ev.append((E+'whoosh_fast_crisp.wav',max(t-0.08,0),.55))
for t in [6.28,9.46,17.68,25.98,36.56,50.54,63.04,70.82,77.88]: ev.append((E+'whoosh_fast_heavy.wav',max(t-0.1,0),.3))
for t in [1.28,4.94,6.72,12.18,14.68,21.4,21.5,21.6,26.4,35.36,42.26,47.6,49.44,54.94,55.9,61.72,67.42,71.88,75.12,76.84]: ev.append((B+'/sfx/pop.mp3',t,.35))
ev+=[('sfx/tick.wav',41.56+i*0.08,.35) for i in range(7)]
ev+=[(E+'impact_punch.wav',52.98,.6),(E+'impact_punch.wav',57.78,.5),('sfx/buzz.wav',2.46,.4),('sfx/buzz.wav',13.34,.4),('sfx/buzz.wav',67.9,.4),
     ('sfx/sweep.wav',22.36,.4),(E+'impact_deep.wav',6.72,.5),(E+'riser_build.wav',76.4,.3),(B+'/sfx/ding.mp3',78.0,.5)]
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','../cbl_in/voz.wav','-i','m614.mp3']
fl=['[1:a]aresample=48000,volume=1.0[v]',f'[2:a]aresample=48000,atrim=0:{T},volume=0.10,afade=t=in:d=1,afade=t=out:st={T-2}:d=2[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reel.mp4']
subprocess.run(cmd,check=True);print('mixed',len(ev))
