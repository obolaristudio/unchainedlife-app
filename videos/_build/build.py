# -*- coding: utf-8 -*-
"""Montador de Reel (Obolari Academy) - ffmpeg + libass, sem browser.
Uso: python3 build.py <pasta-do-video>
Espera na pasta: voz.wav, vwords.json, plan.py (SCENES, HEADS, PILLS, SERIE, FLASHES)
"""
import json, os, subprocess, sys, importlib.util, math

D = os.path.abspath(sys.argv[1])
STOCK = '/home/user/unchainedlife-app/videos/_stock2026-12-12'
SFX = '/home/user/unchainedlife-app/brand/sfx-earshot'
SFX2 = '/home/user/unchainedlife-app/brand/sfx'
spec = importlib.util.spec_from_file_location('plan', os.path.join(D, 'plan.py'))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)

W = json.load(open(os.path.join(D, 'vwords.json')))
T = P.T
PW, PH, PY_ = 1080, 1100, 420

def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: print(' '.join(a[:8]), '\n', r.stderr[-1500:]); raise SystemExit(1)
    return r.stdout

# ---------- 1. fundo ----------
def build_bg():
    parts = []
    for i, (a, b, cid, off, cx) in enumerate(P.SCENES):
        d = round(b - a, 3); src = f'{STOCK}/{cid}.mp4'
        w, h = map(int, run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src]).strip().split(','))
        if h > w:
            panel = f'scale={PW}:-2,crop={PW}:{PH}'
        else:
            cw = round(h * PW / PH); x = int(max(0, min(w - cw, w * cx - cw / 2)))
            panel = f'crop={cw}:{h}:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.5'
        # deriva lenta de zoom dentro da cena (1.00 -> 1.06)
        fr = max(2, int(d * 30))
        zoom = f"zoompan=z='min(zoom+0.00035,1.07)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={PW}x{PH}:fps=30"
        fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];"
              f"[a]{panel},{zoom},setsar=1[p];"
              f"[b]scale=-2:1920,crop=1080:1920,boxblur=28:3,eq=brightness=-0.22:saturation=0.75,setsar=1[bg];"
              f"[bg][p]overlay=0:{PY_},format=yuv420p")
        out = f'{D}/sc_{i:02d}.mp4'
        run(['ffmpeg','-loglevel','error','-y','-ss',str(off),'-t',str(d),'-i',src,'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast',out])
        parts.append(out)
    open(f'{D}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{D}/list.txt','-c','copy',f'{D}/bg.mp4'])

# ---------- 2. legendas + cards (ASS) ----------
LIME='&H004BEFCB'; BLACK='&H00141414'; CREAM='&H00E6EFF2'; OFFW='&H00F6FAFB'
BLUE='&H00FF7B3D'; RED='&H003539E5'; WHITE='&H00FFFFFF'; GRAPH='&H002B2B2B'
def esc(s): return s.replace('{','(').replace('}',')').replace('\n','\\N')

def ass():
    L=[]
    L.append("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n")
    L.append("[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding")
    L.append(f"Style: Bar,DejaVu Sans Mono,26,{LIME},{LIME},{BLACK},&H00000000,-1,0,0,0,100,100,6,0,1,0,0,8,40,40,70,1")
    L.append(f"Style: Foot,DejaVu Sans Mono,21,&H00BFBFBF,&H00BFBFBF,{BLACK},&H00000000,0,0,0,0,100,100,4,0,1,2,0,2,40,40,96,1")
    L.append(f"Style: Tag,DejaVu Sans Mono,30,{BLACK},{BLACK},{LIME},{LIME},-1,0,0,0,100,100,8,0,3,10,0,8,40,40,170,1")
    L.append(f"Style: Head,Inter,74,{BLACK},{BLACK},{CREAM},{CREAM},-1,0,0,0,100,100,0,0,3,16,0,8,70,70,235,1")
    L.append(f"Style: Pill,Inter,44,{BLACK},{BLACK},{LIME},{LIME},-1,0,0,0,100,100,0,0,3,14,0,2,80,80,640,1")
    L.append(f"Style: Big,Inter,150,{WHITE},{WHITE},{BLACK},&H00000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,700,1")
    L.append(f"Style: Cap,Inter,56,{BLACK},{BLACK},{OFFW},{OFFW},-1,0,0,0,100,100,0,0,3,14,0,2,70,70,300,1")
    L.append(f"Style: Fx,Inter,20,{WHITE},{WHITE},{WHITE},{WHITE},0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1")
    L.append("\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text")
    def tc(t):
        t=max(0,t); h=int(t//3600); m=int(t%3600//60); s=t%60
        return f"{h}:{m:02d}:{s:05.2f}"
    def ev(st,a,b,txt,layer=0,extra=''):
        L.append(f"Dialogue: {layer},{tc(a)},{tc(b)},{st},,0,0,0,,{extra}{txt}")
    # barra topo + rodape fixos
    ev('Bar',0,T,f"{{\\c{LIME}}}●{{\\c&H00FFFFFF&}} OBOLARI ACADEMY   {{\\c{LIME}}}· {esc(P.SERIE)}")
    ev('Foot',0,T,"@OBOLARI_ACADEMY  ·  CONTEÚDO EDUCATIVO  ·  NÃO É RECOMENDAÇÃO MÉDICA")
    # flashes de corte
    for t in P.FLASHES:
        ev('Fx',t,t+0.18,"{\\p1\\bord0\\shad0\\1a&H9A&\\fad(0,170)}m 0 0 l 1080 0 l 1080 1920 l 0 1920{\\p0}",layer=5)
    # headlines
    for (a,b,txt,tag) in P.HEADS:
        if tag: ev('Tag',a,b,esc(tag),layer=3,extra="{\\fad(120,120)}")
        ev('Head',a,b,esc(txt),layer=3,extra="{\\fad(140,140)}")
    # pills / numeros
    for item in P.PILLS:
        a,b,txt,style = item[0],item[1],item[2],item[3]
        mv = item[4] if len(item)>4 else 640
        ev(style,a,b,esc(txt),layer=4,extra="{\\fad(130,130)}"); L[-1]=L[-1].replace(',0,0,0,,',f',0,0,{mv},,')
    # legendas palavra a palavra
    import re
    REP=getattr(P,'REP',{})
    MERGES=getattr(P,'MERGES',[])
    # junta tokens que o whisper separou (ex.: 'Cagri'+'Lintida' -> 'cagrilintida')
    for seq,rep in MERGES:
        i=0
        while i<=len(W)-len(seq):
            if all(W[i+k]['w']==seq[k] for k in range(len(seq))):
                W[i]={'w':rep,'s':W[i]['s'],'e':W[i+len(seq)-1]['e']}
                del W[i+1:i+len(seq)]
            i+=1
    for w in W:
        w['w']=REP.get(w['w'],w['w'])
    groups=[];cur=[]
    for w in W:
        cur.append(w)
        if len(cur)>=4 or re.search(r'[,.?!:;]$',w['w']): groups.append(cur);cur=[]
    if cur: groups.append(cur)
    for gi,g in enumerate(groups):
        ga=g[0]['s']; gb=groups[gi+1][0]['s'] if gi+1<len(groups) else min(T,g[-1]['e']+0.45)
        for k,w in enumerate(g):
            a=w['s'] if k else ga
            b=g[k+1]['s'] if k+1<len(g) else gb
            if b-a<0.04: continue
            parts=[]
            for j,x in enumerate(g):
                t=esc(x['w'])
                parts.append(f"{{\\c{BLUE}\\fscx112\\fscy112}}{t}{{\\c{BLACK}\\fscx100\\fscy100}}" if j==k else t)
            ev('Cap',a,b,' '.join(parts),layer=6)
    open(f'{D}/subs.ass','w').write('\n'.join(L)+'\n')

# ---------- 3. SFX (kit novo por processamento) ----------
def sfx():
    os.makedirs(f'{D}/sfx',exist_ok=True)
    recipe = {
      'whoosh': (f'{SFX}/whoosh_fast_crisp.wav', 'asetrate=48000*0.84,aresample=48000,atempo=1.05,highpass=f=260,volume=0.42'),
      'whoosh2':(f'{SFX}/whoosh_big_gust.wav',  'areverse,asetrate=48000*1.18,aresample=48000,volume=0.34'),
      'hit':    (f'{SFX}/impact_classic.wav',   'asetrate=48000*0.78,aresample=48000,lowpass=f=2200,volume=0.5'),
      'swell':  (f'{SFX}/riser_build.wav',      'areverse,asetrate=48000*0.92,aresample=48000,volume=0.34'),
      'pop':    (f'{SFX2}/pop.mp3',             'asetrate=44100*1.22,aresample=48000,volume=0.3'),
      'ding':   (f'{SFX2}/ding.mp3',            'asetrate=44100*0.88,aresample=48000,volume=0.3'),
    }
    for k,(src,f) in recipe.items():
        run(['ffmpeg','-loglevel','error','-y','-i',src,'-af',f,'-ar','48000','-ac','1',f'{D}/sfx/{k}.wav'])

# ---------- 4. mix ----------
def mix():
    ins=['-i',f'{D}/voz.wav']
    fl=[]; n=1
    cues=P.CUES
    for (t,name) in cues:
        ins+=['-i',f'{D}/sfx/{name}.wav']
        fl.append(f"[{n}:a]adelay={int(t*1000)}|{int(t*1000)},apad[s{n}]"); n+=1
    music=f'{D}/music.mp3'
    has_music=os.path.exists(music)
    if has_music:
        ins+=['-i',music]; mi=n
        fl.append(f"[{mi}:a]aloop=loop=-1:size=2e9,atrim=0:{T},volume=0.10,afade=t=in:st=0:d=2,afade=t=out:st={T-3:.2f}:d=3,aresample=48000[mu]")
    sm='[0:a]'+''.join(f'[s{i}]' for i in range(1,n))
    fl.append(f"{sm}amix=inputs={n}:duration=longest:normalize=0,alimiter=limit=0.95[vs]")
    if has_music:
        fl.append("[mu][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=12:release=320[muc]")
        fl.append("[vs][muc]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
    else:
        fl.append("[vs]loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
    run(['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fl),'-map','[ao]','-t',str(T),'-ar','48000','-ac','2',f'{D}/audio.wav'])

# ---------- 5. render ----------
def render():
    vf=f"subtitles={D}/subs.ass:fontsdir=/usr/share/fonts"
    run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/bg.mp4','-i',f'{D}/audio.wav','-vf',vf,
         '-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-r','30',
         '-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(T),f'{D}/reel.mp4'])

if __name__=='__main__':
    step=sys.argv[2] if len(sys.argv)>2 else 'all'
    if step in ('all','bg'): build_bg(); print('bg ok',flush=True)
    if step in ('all','ass'): ass(); print('ass ok',flush=True)
    if step in ('all','sfx'): sfx(); print('sfx ok',flush=True)
    if step in ('all','mix'): mix(); print('mix ok',flush=True)
    if step in ('all','render'): render(); print('render ok',flush=True)
