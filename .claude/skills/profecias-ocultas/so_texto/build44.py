# Video 44 (Reel DgnU52fobV4, arquivos do Epstein x Gates x "pandemia planejada"): prep = encurta pausas + tempos das cenas; mix = voz + trilha baixa com ducking + SFX
import os, sys, json, re, subprocess, unicodedata
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v45'))
SR = 48000
ANCH = ['como a gente', 'essa pergunta', 'e segundo', 'fevereiro', 'e o epstein responde', 'detalhe', 'e mesmo assim',
        'em junho', 'e o banco', 'depois', 'agora a parte', 'o vídeo que', 'nenhum', 'aí a checagem', 'a mentira protege',
        'jesus', 'falaram', 'e sobre os pobres', 'abram', 'e você', 'segue']
OUTRO = 2.8

def norm(w):
    w = unicodedata.normalize('NFC', w.lower())
    return re.sub(r'[^\wáéíóúâêôãõçà]', '', w)

def prep():
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'voz.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(a, np.float32).reshape(-1, 2).copy()
    W = json.load(open('words_voz.json'))
    cuts = []
    for i in range(len(W) - 1):
        g0, g1 = W[i]['e'] + 0.10, W[i + 1]['s'] - 0.10
        gap = W[i + 1]['s'] - W[i]['e']
        if gap > 0.50 and g1 - g0 > 0.1:
            seg = x[int(g0 * SR):int(g1 * SR)]
            rms = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)
            if rms < -42:
                cut = min(gap - 0.40, g1 - g0); c0 = (g0 + g1) / 2 - cut / 2
                cuts.append((c0, c0 + cut))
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
    def shift(t): return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)
    W2 = [dict(w, s=round(shift(w['s']), 3), e=round(shift(w['e']), 3)) for w in W]
    json.dump(W2, open('words_t.json', 'w'), ensure_ascii=False)
    nw = [norm(w['w']) for w in W2]; idx = []; j = 0
    for an in ANCH:
        toks = [norm(t) for t in an.split()]
        while j < len(nw):
            if all(j + q < len(nw) and nw[j + q] == toks[q] for q in range(len(toks))): break
            j += 1
        assert j < len(nw), an
        idx.append(j); j += 1
    t0 = [0.0] + [max(W2[i]['s'] - 0.12, 0) for i in idx[1:]]
    vend = W2[-1]['e']
    END = round(vend + 0.5 + OUTRO, 2)          # ultima cena (segue) = cartao Siga
    t1 = t0[1:] + [END]
    T = dict(t0=[round(v, 3) for v in t0], t1=[round(v, 3) for v in t1], idx=idx, END=END, vend=round(vend, 2),
             cuts=len(cuts), removed=round(sum(c1 - c0 for c0, c1 in cuts), 2))
    json.dump(T, open('tempos.json', 'w'))
    print('cortes', T['cuts'], 'removido', T['removed'], 's | voz', vend, '| END', END, '| wps', round(len(W2) / vend, 2))
    for k, an in enumerate(ANCH): print(f'{k:2d} {t0[k]:6.2f}-{t1[k]:6.2f} {an}')



def mix():
    """Voz na frente; trilha nova BAIXA (dynaudnorm x 0,13 + ducking pela voz); SFX discretos por cena; -14 LUFS."""
    T = json.load(open('tempos.json')); t0 = T['t0']
    W = json.load(open('words_t.json'))
    END = T['vend'] + 2.4
    TAP = 2.35
    # (inicio em s, arquivo, ganho, trecho a:b ou None)
    WI = lambda i: W[i]['s']
    SFX = [(0.0, 'boom', 0.33, (0.0, 2.4)),                    # gancho: impacto no quadro 0
           (t0[1] - 0.3, 'papeis', 2.4, (0.0, 2.6)),            # arquivos
           (t0[3], 'email', 0.85, None),                        # abre o e-mail
           (t0[4], 'email', 0.55, None),                        # resposta
           (t0[5] - 0.07, 'mugshot', 0.85, None),               # foto da ficha policial
           (t0[6], 'sussurros', 2.0, (0.0, 4.0)),               # encontros a portas fechadas
           (t0[7] - 0.3, 'silencio', 3.5, (0.0, 3.0)),          # Congresso: murmurio e silencio
           (t0[9] - 0.37, 'cofre', 1.5, None),                  # cofre do banco
           (WI(136) - 0.01, 'carimbo', 1.4, None),              # SEM ADMITIR CULPA
           (WI(161) - 0.03, 'carimbo', 1.8, None),              # FALSO
           (t0[14] - 1.77, 'riser', 1.4, (0.0, 1.85)),          # virada
           (t0[14], 'boom', 0.42, (0.0, 3.0)),
           (WI(201) - 0.6, 'papeis', 2.0, (0.0, 3.0)),          # sobre os telhados
           (WI(239) - 0.05, 'boom', 0.2, (0.0, 2.0)),           # 14:31
           (t0[20] + TAP, 'toque', 0.6, None)]
    inp = ['-i', 'voz_t.wav', '-i', 'musica.mp3']
    fc = ['[0:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[v][vsc]',
          f'[1:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{END:.2f},dynaudnorm=f=750:g=41:m=10,volume=0.13,'
          f'afade=t=in:d=0.4,afade=t=out:st={END - 1.6:.2f}:d=1.6[mb]',
          '[mb][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=450[duck]']
    mixl = ['[v]', '[duck]']
    for k, (st, f, g, tr) in enumerate(SFX):
        inp += ['-i', f'sfx/{f}.mp3']; ii = len(inp) // 2 - 1
        ms = int(max(0.0, st) * 1000)
        trim = f'atrim={tr[0]}:{tr[1]},asetpts=N/SR/TB,afade=t=out:st={tr[1] - tr[0] - 0.5:.2f}:d=0.5,' if tr else ''
        fc.append(f'[{ii}:a]aformat=sample_rates=44100:channel_layouts=stereo,{trim}volume={g},adelay={ms}|{ms}[s{k}]')
        mixl.append(f'[s{k}]')
    fc.append(''.join(mixl) + f'amix=inputs={len(mixl)}:normalize=0:duration=longest,atrim=0:{END:.2f},apad=whole_dur={END:.2f},'
              'loudnorm=I=-14:TP=-2:LRA=11[a]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[a]',
                    '-ar', '48000', '-t', f'{END:.2f}', 'mix.wav'], check=True)
    # 2a passada: loudnorm de uma passada ficou em -15,5 LUFS; mede e corrige para -14 com limite de pico
    js = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', 'mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                         '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(js[js.rindex('{'):js.rindex('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'mix.wav', '-af', ln, '-ar', '48000', 'mix2.wav'], check=True)
    os.replace('mix2.wav', 'mix.wav')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'base.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', 'final_siga.mp4'], check=True)
    print('ok', END)

if __name__ == '__main__':
    {'prep': prep, 'mix': mix}[sys.argv[1]]()
