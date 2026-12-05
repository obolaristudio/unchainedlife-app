import subprocess
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'
ev=[('sfx/holo.wav',0.9,.6),(E+'whoosh_fast_crisp.wav',3.55,.5),(E+'riser_tension.wav',3.0,.35),(E+'impact_deep.wav',5.8,.6),
('sfx/holo.wav',10.3,.6)]+[('sfx/tick.wav',14.9+i*0.1,.4) for i in range(9)]+[(B+'/sfx/pop.mp3',16.4,.35),
('sfx/holo.wav',20.0,.6),('sfx/blip.wav',22.8,.5),(E+'whoosh_big_cape.wav',23.85,.45),(B+'/sfx-cc0/typewriter_ding_01.wav',24.7,.45),
('sfx/holo.wav',30.6,.6),(B+'/sfx/pop.mp3',31.6,.4),('sfx/buzz.wav',32.9,.6),('sfx/holo.wav',34.1,.5),('sfx/sweep.wav',34.3,.5),
(E+'whoosh_big_gust.wav',37.35,.45),('sfx/holo.wav',46.4,.6),(E+'impact_punch.wav',49.1,.6),(E+'whoosh_fast_heavy.wav',52.25,.45),
('sfx/holo.wav',57.9,.6),(E+'riser_build.wav',61.75,.35),(B+'/sfx/ding.mp3',63.5,.5)]
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','../tesa_in/voz.wav','-i','m614.mp3']
fl=['[1:a]volume=1.0[v]','[2:a]atrim=0:67.7,volume=0.11,afade=t=in:d=1,afade=t=out:st=65.7:d=2[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reel.mp4']
subprocess.run(cmd,check=True);print('mixed')
