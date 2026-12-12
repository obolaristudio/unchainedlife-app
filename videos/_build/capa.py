# -*- coding: utf-8 -*-
import sys
from PIL import Image, ImageDraw, ImageFont
out, tag, l1, l2, hi = sys.argv[1:7]
W,H=1080,1350
CREAM=(242,239,230); BLACK=(20,20,20); LIME=(203,239,75); GRAPH=(43,43,43); GREY=(85,85,85); RED=(217,80,63)
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FM='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
for x in range(0,W,54): d.line([(x,0),(x,H)],fill=(230,227,218),width=1)
for y in range(0,H,54): d.line([(0,y),(W,y)],fill=(230,227,218),width=1)
d.line([(96,0),(96,H)],fill=RED,width=3)
for i in range(6): d.ellipse([40,150+i*185,70,180+i*185],outline=GREY,width=4)
d.rectangle([0,0,W,86],fill=GRAPH)
fm=ImageFont.truetype(FM,26)
d.ellipse([34,34,54,54],fill=LIME)
d.text((68,32),"OBOLARI ACADEMY",font=fm,fill=(255,255,255))
d.text((W-34-d.textlength(tag,font=fm),32),tag,font=fm,fill=LIME)
f1=ImageFont.truetype(F,96); f2=ImageFont.truetype(F,96); f3=ImageFont.truetype(FB,40)
y=300
for line in (l1,l2):
    if not line.strip(): y+=110; continue
    d.text((130,y),line,font=f1,fill=BLACK); y+=120
# destaque em caixa lime
bw=d.textlength(hi,font=f1)
bx,by=130,y+40
d.rectangle([bx+10,by+12,bx+bw+56,by+128],fill=BLACK)
d.rectangle([bx,by,bx+bw+46,by+116],fill=LIME,outline=BLACK,width=5)
d.text((bx+24,by+2),hi,font=f1,fill=BLACK)
d.rectangle([130,H-230,W-100,H-130],fill=(251,250,246),outline=BLACK,width=4)
d.line([(142,H-222),(142,H-138)],fill=RED,width=8)
d.text((168,H-205),"Conteúdo educativo. Não é recomendação",font=f3,fill=BLACK)
d.text((168,H-165),"médica nem sugestão de uso.",font=f3,fill=BLACK)
im.save(out,quality=92)
print('ok',out)
