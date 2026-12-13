import subprocess,re
exec(open('tighten.py').read().split('for name,tempo')[0])
TARGET=90.0; CAP=1.20
for name in ['adipotida','enfuvirtida']:
    n,d0,d1=tighten(f'{name}/in/voz_raw.mp3',f'{name}/in/_probe.wav',gap=0.15)
    t=min(CAP,max(1.0,d1/TARGET))
    n,d0,d2=tighten(f'{name}/in/voz_raw.mp3',f'{name}/in/voz.wav',gap=0.15,tempo=round(t,4))
    print(f'{name}: {n} seg · bruto {d0:.2f}s · sem pausas longas {d1:.2f}s · atempo {t:.3f} -> FINAL {d2:.2f}s')
