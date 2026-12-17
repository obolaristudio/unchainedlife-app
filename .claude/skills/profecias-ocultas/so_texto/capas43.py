# Capas do video 43 (Musk "Deus digital"): vermelho e preto, Musk em foto real CC (Gage Skidmore).
import base64, os, io
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v44')
os.makedirs(f'{D}/capas', exist_ok=True)

def b64(path, w=1300):
    im = Image.open(path).convert('RGB'); im.thumbnail((w, 4000))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=90)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

CLOSE = b64(f'{D}/real/ElonMusk54820081119cropped.jpg')
SUIT = b64(f'{D}/real/ElonMusk54817940189.jpg')

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Inter';background:#000;position:relative}
.ph{position:absolute;left:0;top:0;width:1080px;background-repeat:no-repeat}
.fade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 14%,rgba(0,0,0,0) 38%,rgba(0,0,0,.88) 58%,#000 72%)}
.red{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,rgba(255,20,20,0) 40%,rgba(160,0,0,.45) 100%)}
.wrap{position:absolute;left:56px;right:56px;text-align:center}
.tag{display:inline-block;background:#E01E1E;color:#fff;font-weight:900;font-size:40px;letter-spacing:3px;padding:12px 28px;border-radius:8px;margin-bottom:28px;text-transform:uppercase;box-shadow:0 0 40px rgba(255,30,30,.55)}
h1{color:#fff;font-weight:900;line-height:.98;letter-spacing:-3px;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.95)}
h1 .r{color:#FF2D2D;text-shadow:0 0 44px rgba(255,30,30,.7),0 6px 30px rgba(0,0,0,.9)}
.sub{color:#eee;font-weight:800;font-size:46px;margin-top:30px;text-transform:uppercase;letter-spacing:.5px;text-shadow:0 4px 20px #000}
.sub b{color:#FF2D2D}
.q{font-family:'Inter';font-weight:900;color:#FF2D2D}
.cred{position:absolute;right:24px;top:24px;color:rgba(255,255,255,.55);font-size:20px;font-weight:600}
.name{position:absolute;left:56px;font-weight:900;font-size:44px;color:#fff;letter-spacing:2px;text-shadow:0 4px 18px #000}
.name span{color:#FF2D2D}
"""

def page(body):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

# 1) citacao + rosto (pessoa + revelacao + rosto proximo)
c1 = page(f"""
<div class="ph" style="height:1420px;background-image:url({CLOSE});background-size:1080px auto;background-position:center 0"></div>
<div class="red"></div><div class="fade"></div>
<div class="cred">Foto: Gage Skidmore, CC BY-SA 4.0</div>
<div class="wrap" style="top:1010px">
  <div class="tag">Elon Musk disse</div>
  <h1 style="font-size:118px">“Vamos ter um <span class="r">Deus digital</span>”</h1>
  <div class="sub" style="font-size:42px">Um profeta descreveu <b>esse deus</b></div>
</div>""")

# 2) fabricando um deus (curiosidade forte)
c2 = page(f"""
<div class="ph" style="height:1600px;background-image:url({SUIT});background-size:1080px auto;background-position:center -60px"></div>
<div class="red"></div><div class="fade"></div>
<div class="cred">Foto: Gage Skidmore, CC BY-SA 4.0</div>
<div class="wrap" style="top:1060px">
  <div class="tag">Habacuque 2:19</div>
  <h1 style="font-size:132px">Estão <span class="r">fabricando</span> um deus</h1>
  <div class="sub">E Elon Musk já deu o <b>nome</b></div>
</div>""")

# 3) identificacao "voce"
c3 = page(f"""
<div class="ph" style="height:1420px;background-image:url({CLOSE});background-size:1080px auto;background-position:center 0;filter:grayscale(.35) contrast(1.1)"></div>
<div class="red" style="background:radial-gradient(ellipse at 50% 35%,rgba(255,20,20,0) 35%,rgba(170,0,0,.6) 100%)"></div><div class="fade"></div>
<div class="cred">Foto: Gage Skidmore, CC BY-SA 4.0</div>
<div class="wrap" style="top:1000px">
  <div class="tag">Deus digital</div>
  <h1 style="font-size:104px">Você já perguntou à <span class="r">máquina</span> antes de <span class="r">Deus</span>?</h1>
</div>""")

for n, h in [('capa1', c1), ('capa2', c2), ('capa3', c3)]:
    open(f'{D}/capas/{n}.html', 'w').write(h)
print('ok')
