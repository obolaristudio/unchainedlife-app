import subprocess,sys
S='sfx/'
ev=[('hit_low',0.0,.55),('whoosh_a',5.46,.34),('whoosh_b',9.40,.32),('tick',12.62,.45),('pop_hi',14.12,.40),
('pop_hi',17.30,.36),('pop_hi',17.52,.34),('pop_hi',17.78,.32),('pop_hi',18.04,.30),
('whoosh_a',20.84,.32),('pop_hi',24.56,.38),('pop_hi',26.10,.36),('hit_low',27.16,.58),('whoosh_b',29.52,.32),
('tick',34.48,.42),('whoosh_a',43.56,.34),('riser',52.72,.30),('bell_low',54.96,.48),('hit_low',54.96,.30),
('rev_swell',56.6,.34),('hit_low',57.36,.60),('whoosh_b',58.66,.32),('whoosh_a',64.58,.32),('pop_hi',67.50,.36),
('whoosh_b',71.70,.32),('pop_hi',73.64,.36),('pop_hi',75.30,.34),('whoosh_a',79.06,.32),('hit_low',80.76,.50),
('whoosh_b',83.26,.32),('pop_hi',85.22,.36),('pop_hi',86.50,.34),('whoosh_a',94.16,.32),
('bell_low',97.94,.46),('hit_low',97.94,.40),('whoosh_b',99.40,.32),('pop_hi',102.92,.40),('tick',106.74,.38)]
T=112.1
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
# SFX-only WAV for delivery
cmd2=['ffmpeg','-v','error','-y']
fl2=[];lab2=[]
for i,(f,t,vol) in enumerate(ev):
    cmd2+=['-i',S+f+'.wav']
    fl2.append(f'[{i}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab2.append(f'[s{i}]')
fl2.append(''.join(lab2)+f'amix=inputs={len(lab2)}:normalize=0,apad,atrim=0:{T}[a]')
cmd2+=['-filter_complex',';'.join(fl2),'-map','[a]','sfx_track.wav']
subprocess.run(cmd2,check=True)
print('mixed')
