import subprocess
S='sfx/'
ev=[('hit_warm',0.0,.55),('whoosh_a',9.36,.33),('chime',11.82,.44),('whoosh_b',13.16,.31),('whoosh_a',19.60,.31),
('pop_low',22.28,.38),('pop_low',24.00,.36),('whoosh_b',29.36,.31),('type',34.62,.42),('chime',36.90,.40),
('rev_riser',37.3,.34),('hit_warm',38.46,.60),('whoosh_a',39.42,.31),('pop_low',43.58,.36),('whoosh_b',47.80,.31),
('whoosh_a',55.36,.31),('pop_low',57.68,.36),('pop_low',57.92,.34),('pop_low',58.20,.32),('pop_low',58.50,.30),
('whoosh_b',60.80,.31),('pop_low',65.20,.36),('pop_low',67.30,.34),('pop_low',69.90,.34),('whoosh_a',72.60,.31),
('pop_low',74.38,.36),('pop_low',75.80,.34),('rev_whoosh',85.3,.34),('hit_warm',86.10,.56),('whoosh_b',87.00,.31),
('type',95.26,.40),('rev_riser',95.4,.30),('chime',97.90,.44),('hit_warm',99.80,.54),('whoosh_a',101.44,.31),
('whoosh_b',104.28,.31),('pop_low',110.04,.38),('chime',113.20,.42)]
T=118.28
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','voz.wav','-i','music.mp3']
fl=['[1:a]aresample=48000,volume=1.0,asplit[v][vk]',
    f'[2:a]aresample=48000,atrim=0:{T},volume=0.090,afade=t=in:d=1.5,afade=t=out:st={T-2.5}:d=2.5[m0]',
    '[m0][vk]sidechaincompress=threshold=0.05:ratio=7:attack=20:release=420:makeup=1[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',S+f+'.wav']; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reel.mp4']
subprocess.run(cmd,check=True)
cmd2=['ffmpeg','-v','error','-y']; fl2=[];lab2=[]
for i,(f,t,vol) in enumerate(ev):
    cmd2+=['-i',S+f+'.wav']
    fl2.append(f'[{i}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab2.append(f'[s{i}]')
fl2.append(''.join(lab2)+f'amix=inputs={len(lab2)}:normalize=0,apad,atrim=0:{T}[a]')
cmd2+=['-filter_complex',';'.join(fl2),'-map','[a]','sfx_track.wav']
subprocess.run(cmd2,check=True); print('mixed')
