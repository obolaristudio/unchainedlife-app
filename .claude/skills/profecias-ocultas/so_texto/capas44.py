# Capas do video 44 (arquivos do Epstein x Bill Gates): vermelho e preto, fotos reais com licenca livre.
# Epstein: Estado da Florida (dominio publico); Gates: Mueller/MSC, CC BY 3.0 DE.
import base64, os, io
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v45')
os.makedirs(f'{D}/capas', exist_ok=True)

def b64(path, w=1300):
    im = Image.open(path).convert('RGB'); im.thumbnail((w, 4000))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=90)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

EP = b64(f'{D}/real/epstein.jpg')
GA = b64(f'{D}/real/gates.jpg')

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Inter';background:#000;position:relative}
.ph{position:absolute;background-repeat:no-repeat;background-size:cover}
.fade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 13%,rgba(0,0,0,0) 40%,rgba(0,0,0,.9) 60%,#000 72%)}
.red{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,rgba(255,20,20,0) 38%,rgba(160,0,0,.5) 100%)}
.wrap{position:absolute;left:50px;right:50px;text-align:center}
.tag{display:inline-block;background:#E01E1E;color:#fff;font-weight:900;font-size:38px;letter-spacing:3px;padding:12px 26px;border-radius:8px;margin-bottom:26px;text-transform:uppercase;box-shadow:0 0 40px rgba(255,30,30,.55)}
h1{color:#fff;font-weight:900;line-height:.98;letter-spacing:-3px;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.95)}
h1 .r{color:#FF2D2D;text-shadow:0 0 44px rgba(255,30,30,.7),0 6px 30px rgba(0,0,0,.9)}
.sub{color:#eee;font-weight:800;font-size:44px;margin-top:28px;text-transform:uppercase;letter-spacing:.5px;text-shadow:0 4px 20px #000}
.sub b{color:#FF2D2D}
.cred{position:absolute;right:24px;top:250px;color:rgba(255,255,255,.6);font-size:20px;font-weight:600;text-align:right}
.lab{position:absolute;top:1035px;font-weight:900;font-size:34px;color:#fff;letter-spacing:2px;background:#E01E1E;padding:6px 18px;border-radius:6px}
.bar{position:absolute;top:240px;bottom:0;left:538px;width:4px;background:#E01E1E;height:820px}
.stamp{position:absolute;font-weight:900;color:#FF2D2D;border:10px solid #FF2D2D;border-radius:14px;padding:4px 26px;transform:rotate(-9deg);background:rgba(0,0,0,.55);letter-spacing:2px}
"""

def page(body):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

# 1) a pergunta + os dois rostos (mesmo quadro do gancho)
c1 = page(f"""
<div class="ph" style="left:0;top:240px;width:538px;height:820px;background-image:url({EP});background-position:center 30%"></div>
<div class="ph" style="left:542px;top:240px;width:538px;height:820px;background-image:url({GA});background-position:center 20%"></div>
<div class="bar"></div>
<div class="red"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.92) 58%,#000 66%)"></div>
<div class="lab" style="left:40px">EPSTEIN</div><div class="lab" style="right:40px">BILL GATES</div>
<div class="cred">Fotos: Estado da Flórida (dom. público)<br>Mueller/MSC, CC BY 3.0 DE</div>
<div class="wrap" style="top:1130px">
  <div class="tag">Arquivos do Epstein</div>
  <h1 style="font-size:118px">“Como se livrar dos <span class="r">pobres</span>?”</h1>
  <div class="sub">A pergunta feita a <b>Bill Gates</b></div>
</div>""")

# 2) identificacao: "voce"
c2 = page(f"""
<div class="ph" style="left:0;top:0;width:1080px;height:1380px;background-image:url({EP});background-position:center 22%;filter:grayscale(.25) contrast(1.1)"></div>
<div class="red" style="background:radial-gradient(ellipse at 50% 35%,rgba(255,20,20,0) 35%,rgba(170,0,0,.6) 100%)"></div><div class="fade"></div>
<div class="cred">Foto: Estado da Flórida, dom. público</div>
<div class="wrap" style="top:1010px">
  <div class="tag">E-mail de 2011 • Epstein</div>
  <h1 style="font-size:122px">O <span class="r">pobre</span> dessa pergunta é <span class="r">você</span></h1>
  <div class="sub">“Como se livrar dos <b>pobres</b>?”</div>
</div>""")

# 3) a tese: a mentira protege
c3 = page(f"""
<div class="ph" style="left:0;top:0;width:1080px;height:1420px;background-image:url({GA});background-position:center 18%"></div>
<div class="red"></div><div class="fade"></div>
<div class="cred">Foto: Mueller/MSC, CC BY 3.0 DE</div>
<div class="stamp" style="left:560px;top:820px;font-size:96px">FALSO</div>
<div class="wrap" style="top:1060px">
  <div class="tag">“Pandemia planejada”?</div>
  <h1 style="font-size:116px">A <span class="r">mentira</span> que protege a <span class="r">elite</span></h1>
  <div class="sub">O viral é falso. <b>Os e-mails, não.</b></div>
</div>""")

for n, h in [('capa1', c1), ('capa2', c2), ('capa3', c3)]:
    open(f'{D}/capas/{n}.html', 'w').write(h)
print('ok')
