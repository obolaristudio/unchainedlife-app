# Gerador compartilhado dos Reels "história de peptídeo" (03/12/2026).
# Uso: cada pasta tem cfg.py com SCRIPT, SCENES, OVERLAYS, SFX, MUSIC; rodar `python3 ../_hist_lib.py` dentro da pasta.
import json, re, html, difflib, subprocess, os, sys, importlib.util
HERE = os.getcwd(); ROOT = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cfg', os.path.join(HERE, 'cfg.py')); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
W = json.load(open('vwords.json'))
T = round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voz.wav'],capture_output=True,text=True).stdout)+0.6, 2)

# ---------- legenda: alinhar palavras do whisper ao texto do roteiro ----------
norm = lambda s: re.sub(r'[^\wà-ú0-9]', '', s.lower())
sw = C.SCRIPT.split(); a = [norm(x) for x in W and [w['w'] for w in W]]; b = [norm(x) for x in sw]
words = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == 'equal' or (op == 'replace' and i2-i1 == j2-j1):
        for k in range(j2-j1): words.append({'w': sw[j1+k], 's': W[i1+k]['s']})
    elif op in ('replace', 'insert'):
        s0 = W[i1]['s'] if i1 < len(W) else W[-1]['e']; s1 = W[i2-1]['e'] if i2 > i1 else s0+0.3*(j2-j1)
        for k in range(j2-j1): words.append({'w': sw[j1+k], 's': round(s0+(s1-s0)*k/max(1, j2-j1), 2)})
groups = []; cur = []
for w in words:
    cur.append(w)
    if len(cur) == 3 or re.search(r'[,.?!:]$', w['w']): groups.append(cur); cur = []
if cur: groups.append(cur)
KEY = set(C.KEY)
caps = []; js = []
for gi, g in enumerate(groups):
    s = g[0]['s']; e = groups[gi+1][0]['s'] if gi+1 < len(groups) else T-0.1
    spans = ''.join(f'<span class="{"k" if norm(w["w"]) in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j, w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{s:.2f}" data-duration="{max(0.1,e-s):.2f}">{spans}</div>')
    for j, w in enumerate(g):
        js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.3,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
        if norm(w['w']) in KEY: js.append(f'tl.fromTo("#c{gi}_{j}",{{scale:1.35}},{{scale:1,duration:0.25,ease:"back.out(3)"}},{w["s"]:.2f});')

# ---------- overlays ----------
def clip(id, s, e, cls, inner, style=''):
    return f'<div id="{id}" class="clip {cls}" data-start="{s}" data-duration="{round(e-s,2)}" style="{style}">{inner}</div>'
els = []
for o in C.OVERLAYS:
    k = o['k']; i = o['id']; s = o['s']; e = o['e']
    if k == 'hd':
        els.append(clip(i, s, e, 'hd', f'<div class="m">{o["m"]}</div>' + (f'<div class="s">{o["sub"]}</div>' if o.get('sub') else '')))
        js.append(f'tl.fromTo("#{i}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{s});')
    elif k == 'pill':
        els.append(clip(i, s, e, 'ov', f'<span class="pill {o.get("c","")}">{o["h"]}</span>', f'top:{o.get("top",1180)}px'))
        js.append(f'tl.fromTo("#{i} .pill",{{opacity:0,x:220}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{s});')
    elif k == 'drop':  # objeto que cai do topo (surpresa)
        els.append(clip(i, s, e, 'ov', f'<span class="chip">{o["h"]}</span>', f'top:{o.get("top",1100)}px'))
        js.append(f'tl.fromTo("#{i} .chip",{{opacity:0,y:-900,rotation:-20}},{{opacity:1,y:0,rotation:0,duration:0.6,ease:"bounce.out"}},{s});')
    elif k == 'stamp':
        els.append(clip(i, s, e, 'stamp', f'<span class="{o.get("c","lime")}">{o["h"]}</span>'))
        js.append(f'tl.fromTo("#{i} span",{{scale:3,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-4,duration:0.24,ease:"power3.in"}},{s});')
        js.append(f'tl.fromTo("#flash",{{opacity:0.7}},{{opacity:0,duration:0.3,immediateRender:false}},{s+0.17});')
        js.append(f'tl.fromTo("#stage",{{x:0}},{{x:-22,duration:0.04,yoyo:true,repeat:3,immediateRender:false}},{s+0.22});')
        if o.get('freeze'):
            js.append(f'tl.fromTo("#bg",{{filter:"grayscale(0) brightness(1)"}},{{filter:"grayscale(1) brightness(0.5)",duration:0.12,immediateRender:false}},{s});')
            js.append(f'tl.to("#bg",{{filter:"grayscale(0) brightness(1)",duration:0.3}},{e-0.05});')
    elif k == 'count':
        els.append(clip(i, s, e, 'ov', f'<div class="big">{o.get("pre","")}<span id="{i}n" class="n">{o["a"]}</span>{o.get("suf","")}</div>' + (f'<span class="pill">{o["cap"]}</span>' if o.get('cap') else ''), f'top:{o.get("top",1080)}px'))
        js.append(f'tl.fromTo("#{i}",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"}},{s});')
        js.append(f'tl.fromTo("#{i}n",{{textContent:{o["a"]}}},{{textContent:{o["b"]},duration:{o.get("d",1.6)},ease:"power2.out",snap:{{textContent:1}}}},{s+0.2});')
    elif k == 'beads':
        cols = ['#E53935','#F4C430','#CBEF4B','#4FC3F7','#B388FF','#FF8A65','#81C784','#F06292','#4DD0E1']
        n = o['n']; inner = ''.join(f'<i id="{i}b{j}" style="background:{cols[j%9]}"></i>' for j in range(n))
        els.append(clip(i, s, e, 'ov', f'<div class="beads">{inner}</div>' + (f'<div style="margin-top:14px"><span class="pill">{o["cap"]}</span></div>' if o.get('cap') else ''), f'top:{o.get("top",1120)}px'))
        for j in range(n): js.append(f'tl.fromTo("#{i}b{j}",{{scale:0}},{{scale:1,duration:0.18,ease:"back.out(3)"}},{s+0.1+j*o.get("step",0.14):.2f});')
    elif k == 'cta':
        els.append(clip(i, s, e, 'cta', f'<span>{o["h"]}</span>'))
        js.append(f'tl.fromTo("#{i} span",{{scale:0.5,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"}},{s});')
        js.append(f'tl.to("#{i} span",{{scale:1.06,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"}},{s+0.5});')
# transições: zoom de entrada a cada corte + flash leve; punch-in nas palavras de impacto
for sc in C.SCENES[1:]:
    t = sc[0]
    js.append(f'tl.fromTo("#bgw",{{scale:1.18,filter:"blur(5px)"}},{{scale:1,filter:"blur(0px)",duration:0.42,ease:"power3.out",immediateRender:false}},{t});')
    js.append(f'tl.fromTo("#flash",{{opacity:0.18}},{{opacity:0,duration:0.16,immediateRender:false}},{t});')
for t in C.PUNCH:
    js.append(f'tl.fromTo("#stage",{{scale:1}},{{scale:1.09,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{t});')

H = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/Bric.woff2") format("woff2");font-weight:200 800}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}}
#stage{{position:absolute;inset:0;z-index:1;transform-origin:50% 50%}}
#bgw{{position:absolute;inset:0;transform-origin:50% 50%}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(0,0,0,.55)}} #bsh{{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(0,0,0,.6)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:26px;letter-spacing:8px}}
#tag .d{{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:40px;right:40px;top:150px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:700;font-size:40px;color:#F2EFE6;margin-top:8px}}
.hd .m{{font-weight:800;font-size:78px;line-height:1.02;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:60px;right:60px;top:1560px;text-align:center;font-weight:800;font-size:60px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.cap span{{display:inline-block}} .cap .k{{color:#141414;background:#CBEF4B;padding:0 10px;border-radius:10px}}
.ov{{position:absolute;z-index:5;left:50px;right:50px;text-align:center}}
.pill{{display:inline-block;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-weight:800;font-size:44px;padding:12px 28px;border-radius:18px}}
.pill b{{color:#CBEF4B}} .pill.v{{border-color:#B388FF}} .pill.v b{{color:#B388FF}} .pill.r{{border-color:#E53935}} .pill.r b{{color:#FF6F60}}
.chip{{display:inline-block;background:#F2EFE6;color:#141414;border:5px solid #141414;box-shadow:10px 10px 0 #141414;font-weight:800;font-size:70px;padding:14px 34px;border-radius:22px}}
.big{{font-weight:800;font-size:170px;line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.7)}} .big .n{{color:#CBEF4B}}
.beads{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;background:rgba(14,14,14,.82);padding:20px;border-radius:24px;max-width:880px;margin:0 auto}} .beads i{{display:block;width:74px;height:74px;border-radius:50%;box-shadow:inset -7px -7px 0 rgba(0,0,0,.22)}}
.stamp{{position:absolute;z-index:7;left:0;right:0;top:800px;text-align:center}}
.stamp .lime{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:120px;padding:8px 44px;border-radius:24px;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
.stamp .red{{display:inline-block;border:8px solid #E53935;color:#fff;background:rgba(14,14,14,.9);font-weight:800;font-size:84px;padding:10px 34px;border-radius:20px}} .stamp .red b{{color:#FF6F60}}
#flash{{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}}
.cta{{position:absolute;z-index:6;left:0;right:0;top:1230px;text-align:center}}
.cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:62px;padding:18px 44px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<div id="stage"><div id="bgw"><video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video></div></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{chr(10).join(els)}
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· {C.SERIE}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);tl.set("#bgw",{{scale:1,filter:"blur(0px)"}},0);tl.set("#stage",{{scale:1,x:0}},0);tl.set("#bg",{{filter:"grayscale(0) brightness(1)"}},0);
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
os.makedirs('hf/assets', exist_ok=True)
open('hf/index.html', 'w').write(H)
json.dump({'T': T}, open('meta.json', 'w'))
print('html ok', T, len(groups), 'grupos de legenda')

if 'bg' in sys.argv:
    PW, PH = 1080, 1100; ST = os.path.join(ROOT, 'stock')
    S = C.SCENES + [[T, None]]
    for i in range(len(C.SCENES)):
        a, c, off = C.SCENES[i][0], C.SCENES[i][1], (C.SCENES[i][2] if len(C.SCENES[i]) > 2 else 0.5)
        d = round(S[i+1][0]-a, 3); src = f'{ST}/{c}.mp4'
        dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
        off = min(off, max(0, dur-d-0.05)); loop = ['-stream_loop','-1'] if dur < d+off else []
        fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]scale={PW}:{PH}:force_original_aspect_ratio=increase,crop={PW}:{PH},setsar=1[p];"
              f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.2:saturation=0.8,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
        subprocess.run(['ffmpeg','-loglevel','error','-y',*loop,'-ss',str(off),'-t',str(d),'-i',src,'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-r','30',f'sc_{i:02d}.mp4'],check=True)
    open('list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(C.SCENES))))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','list.txt','-c','copy','hf/assets/bg.mp4'],check=True)
    subprocess.run(['cp', os.path.join(ROOT,'fonts','Bric.woff2'), 'hf/assets/'])
    print('bg ok')

if 'audio' in sys.argv:
    K = os.path.join(ROOT, 'sfxkit'); ins = ['-i','voz.wav','-ss',str(C.MUSIC[1]),'-i',os.path.join(ROOT,'stock',C.MUSIC[0])]
    parts = []; mix = []
    for n, (t, f, v) in enumerate(C.SFX):
        ins += ['-i', os.path.join(K, f)]; ms = int(t*1000)
        parts.append(f'[{n+2}:a]adelay={ms}|{ms},volume={v}[s{n}]'); mix.append(f'[s{n}]')
    fc = (f'[0:a]apad=whole_dur={T}[v];[v]asplit[v1][v2];'
          f'[1:a]atrim=0:{T},afade=t=in:d=1.5,afade=t=out:st={T-2.5}:d=2.5,volume=0.22[m];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];'
          + ';'.join(parts) + f';[v1][md]{"".join(mix)}amix=inputs={len(mix)+2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',fc,'-map','[out]','-ar','48000','-t',str(T),'mix.wav'],check=True)
    print('audio ok')
