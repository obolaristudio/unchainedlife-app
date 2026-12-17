# Video 42: mixagem (sem voz) + mux. Musica nova ate 48 s, piano novo no fechamento, 10 SFX novos.
import os, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v42'))
END = 62.0
# onset medido de cada SFX (s) -> o som bate no quadro exato
ON = {'clink': 0.30, 'pour': 0.35, 'heart': 0.0, 'printer': 0.10, 'kaching': 0.18, 'whoosh': 0.10,
      'pop': 0.0, 'impact': 0.0, 'riser': 0.0, 'tap': 0.0}
SFX = [  # (tempo no video, arquivo, volume)
 (0.05, 'pour', 4.0), (0.12, 'pop', 0.30), (2.6, 'whoosh', 0.32), (4.4, 'impact', 0.30), (4.45, 'clink', 0.85),
 (6.0, 'heart', 0.75), (9.2, 'whoosh', 0.35), (9.35, 'riser', 0.40), (11.5, 'impact', 0.55),
 (13.8, 'whoosh', 0.32), (16.45, 'pop', 0.32), (18.8, 'whoosh', 0.32), (21.45, 'pop', 0.32), (24.4, 'heart', 0.5),
 (27.0, 'whoosh', 0.32), (29.45, 'clink', 0.55), (31.8, 'impact', 0.60), (31.9, 'printer', 1.8),
 (34.45, 'pop', 0.36), (37.05, 'pop', 0.36), (39.65, 'pop', 0.36), (42.25, 'pop', 0.36),
 (44.85, 'printer', 2.2), (47.0, 'kaching', 2.6), (47.0, 'impact', 0.35),
 (48.0, 'whoosh', 0.25), (50.8, 'whoosh', 0.2), (54.8, 'whoosh', 0.2), (59.2, 'whoosh', 0.3), (60.35, 'tap', 0.75),
]
inp = ['-i', 'musica.mp3', '-i', 'piano.mp3', '-i', 'piano.mp3']
fc = [
 # trilha principal: 0-49.6 s, nivelada (o comeco vem baixo), sai em fade sob o piano
 "[0:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:49.6,dynaudnorm=f=750:g=41:m=10,volume=0.40,volume=volume='if(lt(t,15.4),2.5,if(lt(t,15.9),2.5-1.5*(t-15.4)/0.5,1))':eval=frame,acompressor=threshold=0.06:ratio=4:attack=5:release=120:makeup=2,afade=t=out:st=48.0:d=1.6[m]",
 # piano A: 0-7.4 s a partir de 48.0
 '[1:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:7.4,asetpts=N/SR/TB,volume=0.36,afade=t=in:d=0.8,afade=t=out:st=6.6:d=0.8,adelay=48000|48000[pa]',
 # piano B: retoma a frase em 0.8 s no corte para Efesios (54.8), fade final
 '[2:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0.8:8.6,asetpts=N/SR/TB,volume=0.36,afade=t=in:d=0.5,afade=t=out:st=6.0:d=1.2,adelay=54600|54600[pb]',
]
mix = ['[m]', '[pa]', '[pb]']
for k, (t, f, v) in enumerate(SFX):
    inp += ['-i', f'sfx/{f}.mp3']; idx = k + 3
    st = max(0.0, t - ON[f]); ms = int(st * 1000)
    fc.append(f'[{idx}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={v},adelay={ms}|{ms}[s{k}]')
    mix.append(f'[s{k}]')
fc.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{END},apad=whole_dur={END},'
          f'afade=t=out:st={END-0.5}:d=0.5[a]')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[a]',
                '-ar', '48000', '-t', f'{END}', 'premix.wav'], check=True)
# ganho fixo para -14 LUFS + limitador (o loudnorm dinamico achatava o gancho)
import re
r = subprocess.run(['ffmpeg', '-i', 'premix.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[0-9.]+) LUFS', r)[-1]); g = -14.0 - I
print('premix LUFS', I, 'ganho', round(g, 2))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'premix.wav', '-af',
                f'volume={g:.2f}dB,alimiter=limit=0.74:attack=3:release=60:level=false', '-ar', '48000', 'mix.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'base.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', 'final_siga.mp4'], check=True)
print('ok', END)
