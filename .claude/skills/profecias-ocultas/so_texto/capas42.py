import sys, base64, os
S = sys.argv[1]
os.makedirs(S + '/capas', exist_ok=True)
def b64(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Inter';background:#000;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.dk{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25) 0%,rgba(0,0,0,.15) 30%,rgba(0,0,0,.55) 52%,rgba(0,0,0,.9) 68%,rgba(0,0,0,.95) 100%)}
.vig{position:absolute;inset:0;box-shadow:inset 0 0 240px 40px rgba(0,0,0,.7)}
.wrap{position:absolute;left:60px;right:60px;text-align:center}
.tag{display:inline-block;background:#E53935;color:#fff;font-weight:900;font-size:38px;letter-spacing:3px;padding:12px 26px;border-radius:6px;margin-bottom:28px;text-transform:uppercase}
h1{color:#fff;font-weight:900;font-size:104px;line-height:1.0;letter-spacing:-3px;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.95)}
h1 .r{color:#FF2D2D;text-shadow:0 0 40px rgba(255,30,30,.6),0 6px 30px rgba(0,0,0,.9)}
.sub{color:#eee;font-weight:800;font-size:42px;margin-top:28px;text-transform:uppercase;letter-spacing:1px;text-shadow:0 4px 20px #000}
.sub b{color:#FF2D2D}
"""
caps = [
 ("capa1", "brinde.png", '<div class="tag">Só uma cervejinha?</div><h1>O que esse<br><span class="r">copo</span> faz<br>com você</h1><div class="sub">e ninguém te <b>conta</b></div>',
  '<style>.bg{transform:translateY(-200px) scale(1.02)}.wrap{top:1010px}</style>'),
 ("capa2", "copo.png", '<div class="tag">OMS 2024</div><h1>A coisa mais<br><span class="r">perigosa</span><br>do mundo</h1><div class="sub">não é arma. <b>nem bomba.</b></div>',
  '<style>.bg{transform:translateY(-250px)}.wrap{top:1010px}</style>'),
 ("capa3", "globo.png", '<div class="tag">Mortes por ano</div><h1><span class="r">2,6 milhões</span><br>por causa<br>do álcool</h1><div class="sub">mais que <b>guerras e trânsito</b> somados</div>',
  '<style>.bg{transform:translateY(-230px)}.wrap{top:1010px}</style>'),
]
for name, img, txt, extra in caps:
    html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg" style="background-image:url({b64(S + "/img/" + img)})"></div><div class="dk"></div><div class="vig"></div>{extra}<div class="wrap">{txt}</div></body></html>'
    open(f"{S}/capas/{name}.html", "w").write(html)
print('ok')
