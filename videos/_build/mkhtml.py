import json,re,html,sys,os
d=sys.argv[1]; os.chdir(d)
cfg=json.load(open('cfg.json')); T=cfg['T']; rep=cfg.get('rep',{}); repts=cfg.get('repts',{}); KEY=set(cfg.get('keys',[]))
W=json.load(open('vwords.json'))
words=[]
skip=0
for i,w in enumerate(W):
    if skip: skip-=1; continue
    t=w['w']
    key=('%g'%w['s'])
    if key in repts: t=repts[key]
    else:
        for k,v in rep.items():
            if t==k: t=v
    if t.strip()=='' : continue
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"].strip(".,?!:") in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.3,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
H=cfg['heads']
heads=''.join(f'<div id="h{i}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}"><div class="m">{m}</div>{("<div class=\"s\">"+s+"</div>") if s else ""}</div>' for i,(a,b,m,s) in enumerate(H))
st=cfg.get('stamps',[])
stamps=''.join(f'<div id="st{i}" class="clip stamp" data-start="{t}" data-duration="{dur}" style="top:{top}px"><span>{tx}</span></div>' for i,(t,dur,tx,top) in enumerate(st))
cta=cfg.get('cta',[T-4.2,'Comenta aqui 👇'])
doc=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/>
<script src="/home/user/unchainedlife-app/videos/_build/gsap.min.js"></script><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
#root{{position:relative;width:1080px;height:1920px;font-family:"DejaVu Sans","Liberation Sans",sans-serif;color:#fff;overflow:hidden}}
#frame{{position:absolute;inset:26px;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;background:linear-gradient(180deg,#0E0E0E 0,#0E0E0E 230px,rgba(14,14,14,0) 430px)}}
#bsh{{position:absolute;left:0;top:1430px;width:1080px;height:490px;background:linear-gradient(180deg,rgba(14,14,14,0),rgba(14,14,14,.92) 150px)}}
#tag{{position:absolute;top:74px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:25px;letter-spacing:7px}}
#tag .d{{width:17px;height:17px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;left:46px;right:46px;top:132px;height:240px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .m{{font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-2px;text-shadow:0 5px 20px rgba(0,0,0,.85)}}
.hd .s{{font-weight:700;font-size:36px;color:#F2EFE6;margin-top:14px;text-shadow:0 3px 12px rgba(0,0,0,.85)}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.hd .m b{{background:#CBEF4B;color:#141414;padding:2px 16px;border-radius:12px;box-shadow:6px 6px 0 #141414}}
.cap{{position:absolute;left:58px;right:58px;top:1560px;text-align:center;font-weight:800;font-size:62px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.9)}}
.cap .k{{color:#CBEF4B}}
.stamp{{position:absolute;left:0;right:0;text-align:center}}
.stamp span{{display:inline-block;border:7px solid #CBEF4B;color:#141414;background:#CBEF4B;font-weight:800;font-size:58px;padding:12px 34px;border-radius:18px;transform:rotate(-4deg);box-shadow:8px 8px 0 #141414}}
#flash{{position:absolute;inset:0;background:#EAFFB8;opacity:0}}
#cta{{position:absolute;left:0;right:0;top:1300px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:60px;padding:18px 44px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.55)}}
#foot{{position:absolute;top:1812px;left:0;right:0;text-align:center;font-weight:700;font-size:19px;letter-spacing:2px;color:rgba(255,255,255,.8)}}
</style></head><body><div id="root">
<div id="tsh"></div><div id="bsh"></div>
{heads}
{stamps}
{chr(10).join(caps)}
<div id="cta" class="clip" data-start="{cta[0]}" data-duration="{round(T-cta[0],2)}"><span>{cta[1]}</span></div>
<div id="flash"></div>
<div id="frame"></div>
<div id="tag"><span class="d"></span>OBOLARI ACADEMY<span class="c">· {cfg['serie']}</span></div>
<div id="foot">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const T={T};
document.querySelectorAll('.clip').forEach(e=>{{e.style.opacity=0;}});
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
document.querySelectorAll('.clip').forEach(e=>{{
  const a=parseFloat(e.dataset.start), d=parseFloat(e.dataset.duration);
  tl.set(e,{{opacity:1}},a); tl.set(e,{{opacity:0}},Math.min(a+d,T-0.001));
}});
'''
for i,(a,b,m,s) in enumerate(H):
    doc+=f'tl.fromTo("#h{i} .m",{{y:34,opacity:0,scale:1.18}},{{y:0,opacity:1,scale:1,duration:0.32,ease:"power3.out"}},{a});\n'
    doc+=f'tl.fromTo("#flash",{{opacity:0.30}},{{opacity:0,duration:0.2}},{a});\n'
for i,(t,dur,tx,top) in enumerate(st):
    doc+=f'tl.fromTo("#st{i} span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{t});\n'
    doc+=f'tl.fromTo("#flash",{{opacity:0.6}},{{opacity:0,duration:0.28}},{t});\n'
doc+=f'tl.fromTo("#cta span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"}},{cta[0]});\n'
doc+=f'tl.to("#cta span",{{scale:1.06,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"}},{cta[0]+0.5});\n'
doc+='\n'.join(js)
doc+=f'''
tl.set("#flash",{{opacity:0}},{T});
window.TL=tl; window.DUR={T};
</script></body></html>'''
open('overlay.html','w').write(doc)
print('html ok groups',len(groups))
