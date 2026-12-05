import subprocess
B='/home/user/unchainedlife-app/brand'; E=B+'/sfx-earshot/'
ev=[('sfx/chime3.wav',0.1,.55),(E+'impact_classic.wav',0.0,.45),
('sfx/hon.wav',7.8,.5),('sfx/scan.wav',9.4,.4),('sfx/tk.wav',10.0,.6),('sfx/tk.wav',12.1,.6),('sfx/tk.wav',13.8,.6),(E+'impact_punch.wav',14.6,.4),
(E+'whoosh_big_jet.wav',17.8,.4),('sfx/scan.wav',19.7,.4),('sfx/hon.wav',25.3,.45),('sfx/hon.wav',28.9,.45),
(E+'riser_rush.wav',34.0,.35),('sfx/chime3.wav',35.7,.5),(E+'impact_deep.wav',37.3,.55),
(E+'whoosh_big_swell.wav',44.4,.4),('sfx/scan.wav',51.7,.4),('sfx/warn.wav',57.2,.55)]+[('sfx/tk.wav',t,.5) for t in (60.1,60.8,61.5,62.7)]+[
(E+'impact_classic.wav',66.8,.6),('sfx/hon.wav',69.4,.45),('sfx/warn.wav',70.5,.35),('sfx/warn.wav',71.4,.35),
(E+'whoosh_fast_heavy.wav',77.1,.4),(B+'/sfx/pop.mp3',79.4,.5)]
cmd=['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','../v2_in/voz.wav','-i','../tesa_hf/m597.mp3']
fl=['[1:a]volume=1.0[v]','[2:a]atrim=0:84.5,volume=0.10,afade=t=in:d=1,afade=t=out:st=82.5:d=2[m]']
lab=['[v]','[m]']
for i,(f,t,vol) in enumerate(ev):
    cmd+=['-i',f]; n=i+3
    fl.append(f'[{n}:a]aresample=48000,volume={vol},adelay={int(t*1000)}:all=1[s{i}]'); lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reel.mp4']
subprocess.run(cmd,check=True);print('mixed')
