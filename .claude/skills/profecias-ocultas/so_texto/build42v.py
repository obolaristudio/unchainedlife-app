# Video 42 COM A VOZ do Maxwell: (prep) encurta pausas longas da narracao e calcula os tempos das cenas;
# (mix) voz na frente, trilha BAIXA com ducking, piano no fechamento, SFX mais baixos.
import os, sys, json, re, subprocess, unicodedata
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v42'))
SR = 48000
ANCH = ['qual', 'não é uma', 'é um copo', 'o álcool mata', 'mais do que', 'e mais de', 'mas por que', 'o álcool é',
        'o seu fígado', 'o resto', 'e afr*', 'a timidez', 'mas a conta', 'o corpo', 'causa pelo', 'no fígado',
        'e o cérebro', 'dose segura', 'a coragem', 'está escrito', 'e em', 'segue']
TAP = 1.15

def norm(w):
    w = unicodedata.normalize('NFC', w.lower())
    return re.sub(r'[^\wáéíóúâêôãõç]', '', w)

def prep():
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'voz.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True).stdout
    x = np.frombuffer(a, np.float32).reshape(-1, 2).copy()
    W = json.load(open('words.json'))
    cuts = []  # (inicio, fim) em s, regioes de silencio removidas
    for i in range(len(W) - 1):
        g0, g1 = W[i]['e'] + 0.10, W[i + 1]['s'] - 0.10
        gap = W[i + 1]['s'] - W[i]['e']
        if gap > 0.42 and g1 - g0 > 0.1:
            seg = x[int(g0 * SR):int(g1 * SR)]
            rms = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)
            if rms < -42:
                cut = min(gap - 0.36, g1 - g0); c0 = (g0 + g1) / 2 - cut / 2
                cuts.append((c0, c0 + cut))
    # monta o audio sem os trechos cortados (crossfade de 10 ms)
    out = []; pos = 0; fade = int(0.01 * SR)
    for c0, c1 in cuts:
        out.append(x[int(pos * SR):int(c0 * SR)]); pos = c1
    out.append(x[int(pos * SR):])
    y = out[0]
    for seg in out[1:]:
        r = np.linspace(0, 1, fade)[:, None]
        y = np.concatenate([y[:-fade], y[-fade:] * (1 - r) + seg[:fade] * r, seg[fade:]])
    y.astype(np.float32).tofile('voz_t.f32')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'voz_t.f32', 'voz_t.wav'], check=True)
    os.remove('voz_t.f32')
    def shift(t):
        return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)
    W2 = [dict(w, s=shift(w['s']), e=shift(w['e'])) for w in W]
    json.dump(W2, open('words_t.json', 'w'), ensure_ascii=False)
    # ancoras das cenas
    nw = [norm(w['w']) for w in W2]; idx = []; j = 0
    for an in ANCH:
        toks = [norm(t) for t in an.split()]
        while j < len(nw):
            if all(j + q < len(nw) and (nw[j + q].startswith(toks[q]) if an.split()[q].endswith('*') else nw[j + q] == toks[q]) for q in range(len(toks))): break
            j += 1
        assert j < len(nw), an
        idx.append(j); j += 1
    t0 = [0.0] + [max(W2[i]['s'] - 0.15, 0) for i in idx[1:]]
    vend = W2[-1]['e']
    END = round(max(t0[-1] + 2.8, vend + 1.0), 2)
    t1 = t0[1:] + [END]
    sp = []
    for k in range(len(idx)):
        last = (idx[k + 1] - 1) if k + 1 < len(idx) else len(W2) - 1
        sp.append(round(W2[last]['e'] - W2[idx[k]]['s'], 2))
    quem = next(i for i in range(idx[17], idx[18]) if nw[i] == 'quem')
    T = dict(t0=[round(v, 3) for v in t0], t1=[round(v, 3) for v in t1], sp=sp, END=END,
             stamp=round(W2[quem]['s'] - t0[17], 3), cuts=len(cuts), removed=round(sum(c1 - c0 for c0, c1 in cuts), 2))
    json.dump(T, open('tempos.json', 'w'))
    print('cortes', T['cuts'], 'removido', T['removed'], 's | END', END)
    for k, an in enumerate(ANCH): print(f'{k:2d} {t0[k]:6.2f} sp={sp[k]:4.2f} {an}')

def mix():
    T = json.load(open('tempos.json')); t0 = T['t0']; END = T['END']
    amp = t0[18]  # entra o piano na cena da ampulheta
    seg2 = amp + 1.4 - 47.4
    SFX = [(0, 0.05, 'pour', 2.4), (1, 0, 'whoosh', 0.2), (2, 0, 'impact', 0.18), (2, 0.05, 'clink', 0.55), (3, 0, 'heart', 0.45),
           (4, 0, 'whoosh', 0.22), (4, 0.1, 'riser', 0.22), (4, 2.2, 'impact', 0.3), (5, 0, 'whoosh', 0.2), (6, 0, 'pop', 0.18),
           (7, 0, 'whoosh', 0.2), (8, 0, 'pop', 0.18), (9, 0, 'heart', 0.32), (10, 0, 'whoosh', 0.2), (11, 0.05, 'clink', 0.38),
           (12, 0, 'impact', 0.35), (12, 0.1, 'printer', 1.0), (13, 0, 'pop', 0.22), (14, 0, 'pop', 0.22), (15, 0, 'pop', 0.22),
           (16, 0, 'pop', 0.22), (17, 0, 'printer', 1.2), (17, T['stamp'], 'kaching', 1.5), (17, T['stamp'], 'impact', 0.22),
           (18, 0, 'whoosh', 0.16), (19, 0, 'whoosh', 0.14), (20, 0, 'whoosh', 0.14), (21, 0, 'whoosh', 0.18), (21, TAP, 'tap', 0.55)]
    ON = {'clink': 0.30, 'pour': 0.35, 'heart': 0.0, 'printer': 0.10, 'kaching': 0.18, 'whoosh': 0.10,
          'pop': 0.0, 'impact': 0.0, 'riser': 0.0, 'tap': 0.0}
    inp = ['-i', 'voz_t.wav', '-i', 'musica.mp3', '-i', 'musica.mp3']
    fc = ['[0:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[v][vsc]',
          # trilha principal 0-48 s + continua com o trecho 16 s em diante (a original tem silencio aos 52 s)
          '[1:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:48,afade=t=out:st=47.4:d=0.6[m1]',
          f'[2:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=16:{16 + seg2:.2f},asetpts=N/SR/TB,afade=t=in:d=0.6,'
          f'afade=t=out:st={seg2 - 1.4:.2f}:d=1.4,adelay=47400|47400[m2]',
          '[m1][m2]amix=inputs=2:normalize=0:duration=longest,dynaudnorm=f=750:g=41:m=10,volume=0.13[mb]']
    # piano em frases de 6,6 s a partir da ampulheta, ultima com o final natural
    pn = []; st = amp; j = 0
    while st < END:
        last = st + 14.2 >= END
        a0 = 0.0 if j == 0 else 0.8; a1 = 15.0 if last else a0 + 7.4
        inp += ['-i', 'piano.mp3']; ii = len(inp) // 2 - 1; ms = int(st * 1000)
        fo = f',afade=t=out:st={a1 - a0 - 0.8:.2f}:d=0.8' if not last else ''
        fc.append(f'[{ii}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim={a0}:{a1},asetpts=N/SR/TB,volume=0.30,'
                  f'afade=t=in:d={0.8 if j == 0 else 0.5}{fo},adelay={ms}|{ms}[p{j}]')
        pn.append(f'[p{j}]'); j += 1; st += 6.6
        if last: break
    fc.append('[mb]' + ''.join(pn) + f'amix=inputs={1 + len(pn)}:normalize=0:duration=longest,atrim=0:{END},'
              f'afade=t=out:st={END - 1.2}:d=1.2[bus]')
    fc.append('[bus][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=450,asplit=2[duck][duckm]')
    mixl = ['[v]', '[duck]']
    for k, (sc, off, f, vol) in enumerate(SFX):
        inp += ['-i', f'sfx/{f}.mp3']; ii = len(inp) // 2 - 1
        ms = int(max(0.0, t0[sc] + off - ON[f]) * 1000)
        fc.append(f'[{ii}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[s{k}]')
        mixl.append(f'[s{k}]')
    fc.append(''.join(mixl) + f'amix=inputs={len(mixl)}:normalize=0:duration=longest,atrim=0:{END},apad=whole_dur={END},'
              'loudnorm=I=-14:TP=-2:LRA=11[a]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[a]',
                    '-ar', '48000', '-t', f'{END}', 'mix_voz.wav', '-map', '[duckm]', '-ar', '48000', 'trilha_ducked.wav'], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'base_voz.mp4', '-i', 'mix_voz.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', 'final_siga.mp4'], check=True)
    print('ok', END)

if __name__ == '__main__':
    {'prep': prep, 'mix': mix}[sys.argv[1]]()
