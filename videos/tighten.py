import subprocess,re,sys,os,json
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip())
def tighten(src,out,gap=0.20,thresh='-34dB',minsil=0.22,tempo=1.0):
    r=subprocess.run(['ffmpeg','-v','info','-i',src,'-af',f'silencedetect=noise={thresh}:d={minsil}','-f','null','-'],capture_output=True,text=True).stderr
    sil=[(float(a),float(b)) for a,b in zip(re.findall(r'silence_start: ([\d.]+)',r),re.findall(r'silence_end: ([\d.]+)',r))]
    D=dur(src)
    # speech segments = complement of silences
    segs=[];prev=0.0
    for a,b in sil:
        if a-prev>0.05: segs.append((prev,a))
        prev=b
    if D-prev>0.05: segs.append((prev,D))
    # pad each segment slightly so consonants survive
    pad=0.05
    segs=[(max(0,a-pad),min(D,b+pad)) for a,b in segs]
    parts=[];fl=[]
    for i,(a,b) in enumerate(segs):
        fl.append(f'[0:a]atrim={a:.3f}:{b:.3f},aformat=sample_rates=48000:channel_layouts=mono,asetpts=N/SR/TB[s{i}]')
        parts.append(f'[s{i}]')
        if i<len(segs)-1:
            fl.append(f'aevalsrc=0:d={gap}:s=48000:c=mono,aformat=sample_rates=48000:channel_layouts=mono[g{i}]')
            parts.append(f'[g{i}]')
    fl.append(''.join(parts)+f'concat=n={len(parts)}:v=0:a=1[c]')
    last='[c]'
    if tempo!=1.0:
        fl.append(f'{last}atempo={tempo}[t]'); last='[t]'
    fl.append(f'{last}aresample=48000,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11[a]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(fl),'-map','[a]','-ar','48000','-ac','1',out],check=True)
    return len(segs),D,dur(out)
for name,tempo in [('adipotida',1.0),('enfuvirtida',1.0)]:
    n,d0,d1=tighten(f'{name}/in/voz_raw.mp3',f'{name}/in/voz.wav',tempo=tempo)
    print(f'{name}: {n} segmentos, {d0:.2f}s -> {d1:.2f}s')
