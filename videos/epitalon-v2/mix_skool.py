import subprocess,json
J=json.load(open('map.json')); T=J['T']; Mp=J['M']
M=lambda t: Mp[str(t)]
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'
HO=[0.3,5.2,15.5,28.36,37.04,42.72,53.96,66.14,73.58,85.22,92.88]
BRL=[2.2,9.2,16.0,44.6,51.3,62.2,69.0,73.6,94.0]
ev=[]
for t in HO:
    if all(abs(M(t)-M(b))>0.3 for b in BRL): ev.append(('sfx/holo.wav',M(t),.5))
for t in BRL: ev.append((E+'whoosh_fast_crisp.wav',max(M(t)-0.08,0),.55))
for t in [15.5,28.36,37.04,42.72,66.14,85.22,92.88,100.76]: ev.append((E+'whoosh_fast_heavy.wav',max(M(t)-0.1,0),.3))
ev+= [('sfx/tick.wav',M(1.2)+i*0.1,.35) for i in range(9)]
for t in [5.32,11.86,12.86,13.72,14.5,31.1,31.88,32.74,34.0,41.4,41.9,47.0,76.8,77.3,77.8,88.14,89.9,93.2]: ev.append((B+'/sfx/pop.mp3',M(t),.35))
ev+=[(E+'impact_punch.wav',M(55.2),.6),(E+'impact_punch.wav',M(82.1),.6),('sfx/buzz.wav',M(57.6),.45),(E+'impact_deep.wav',M(6.88),.5),
     (E+'riser_build.wav',M(99.4),.3),(B+'/sfx/ding.mp3',M(100.9),.5),('sfx/sweep.wav',M(49.6),.4)]
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','voz.wav','-i','m614.mp3']
fl=['[1:a]aresample=48000,volume=1.0[v]',f'[2:a]aresample=48000,atrim=0:{T},volume=0.09,afade=t=in:d=1,afade=t=out:st={T-2}:d=2[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','aula.mp4']
subprocess.run(cmd,check=True);print('mixed',len(ev))
