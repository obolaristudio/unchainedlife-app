SERIE = 'PEPTÍDEOS · VANCOMICINA'
SCRIPT = '''Em 1952, um missionário na ilha de Bornéu, no meio da selva, mandou um punhado de terra para um laboratório nos Estados Unidos. Dentro dessa terra estava um dos antibióticos mais importantes da história. O laboratório era da Eli Lilly. A equipe do químico Edmund Kornfeld achou nessa terra uma bactéria que fabricava uma arma contra outras bactérias. Deram a ela o nome de vancomicina. O nome lembra "vencer", em inglês. E aqui vem a surpresa. A vancomicina é um peptídeo. Uma corrente de sete aminoácidos, com açúcares grudados, como um colar com pingentes. Como ela age? Toda bactéria constrói uma parede em volta de si, peça por peça, como um muro de Lego. A vancomicina gruda na ponta das peças. E o muro não fecha. Sem parede, a bactéria não se sustenta. Nos anos 50, a penicilina estava perdendo força contra uma bactéria perigosa, o estafilococo. Por isso, em 1958, a FDA aprovou a vancomicina em tempo recorde. Quase setenta anos depois, ela continua nos hospitais. Está na lista de medicamentos essenciais da Organização Mundial da Saúde. No Brasil, tem registro na Anvisa e está na lista de remédios essenciais do SUS. Os médicos guardam a vancomicina para infecções graves, para ela não perder a força. E pensar que tudo começou com um punhado de terra. Conteúdo educativo. Não é recomendação médica nem sugestão de uso. Manda pra quem ama uma boa história. E comenta: qual peptídeo eu explico no próximo?'''
KEY = ['1952','bornéu','selva','terra','antibióticos','vancomicina','vencer','surpresa','peptídeo','sete','pingentes','parede','lego','fecha','1958','recorde','setenta','hospitais','anvisa','sus','graves']
SCENES = [[0,'47099',0.5],[2.1,'49333',1],[5.4,'21049',1],[8.9,'45360',1],[13.4,'47584',1],[15.7,'6572',1],[19.0,'3777',1],[22.6,'45699',1],
 [27.4,'3955',0.5],[31.0,'4712',1],[36.4,'20874',1],[42.6,'42175',1],[46.5,'20875',1],[49.0,'3959',1],[54.5,'28898',1],[60.7,'4766',1],
 [64.3,'23069',1],[68.4,'42107',1],[73.6,'17526',1],[78.3,'47063',1],[81.2,'5040',1]]
PUNCH = [0.1, 10.2, 28.6, 44.5, 57.4, 60.8, 79.8]
OVERLAYS = [
 dict(k='hd',id='h0',s=0,e=8.9,m='Um punhado de <span>terra</span><br>mudou a medicina 🌱',sub='ilha de Bornéu, 1952'),
 dict(k='count',id='cn0',s=0.3,e=2.1,a=1900,b=1952,d=1.4,top=1120),
 dict(k='hd',id='h1',s=8.9,e=22.5,m='Dentro dela:<br>um <span>antibiótico</span> 🦠'),
 dict(k='pill',id='p1',s=13.4,e=15.6,h='🏭 laboratório da <b>Eli Lilly</b>, nos EUA'),
 dict(k='pill',id='p2',s=15.7,e=22.5,h='🔬 uma bactéria da terra fabricava uma <b>arma</b> contra outras'),
 dict(k='hd',id='h2',s=22.6,e=27.4,m='<span>Vancomicina</span>',sub='o nome lembra "vanquish": vencer, em inglês'),
 dict(k='stamp',id='st1',s=27.4,e=28.5,h='SURPRESA:',c='lime',freeze=True),
 dict(k='hd',id='h3',s=28.5,e=36.4,m='Ela é um<br><span>peptídeo</span> 🧬'),
 dict(k='beads',id='bd',s=31.0,e=36.4,n=7,step=0.16,cap='<b>7</b> aminoácidos + açúcares = colar com pingentes'),
 dict(k='hd',id='h4',s=36.4,e=49.0,m='Como ela age? 🧱',sub='a bactéria monta uma <span>parede</span>, peça por peça'),
 dict(k='drop',id='dr1',s=42.6,e=46.4,h='🧱 muro de Lego',top=1150),
 dict(k='stamp',id='st2',s=44.5,e=46.4,h='O MURO<br><b>NÃO FECHA</b>',c='red'),
 dict(k='pill',id='p3',s=46.5,e=49.0,h='sem parede, a bactéria <b>não se sustenta</b>',c='v'),
 dict(k='hd',id='h5',s=49.0,e=60.7,m='Anos 50: a penicilina<br>perdendo <span>força</span>',sub='contra o estafilococo'),
 dict(k='count',id='cn1',s=55.3,e=60.6,a=1952,b=1958,d=1.8,cap='🇺🇸 FDA aprova em tempo recorde'),
 dict(k='hd',id='h6',s=60.7,e=78.3,m='Status pelo mundo 🌎'),
 dict(k='count',id='cn2',s=60.8,e=64.2,a=0,b=70,d=1.5,pre='~',suf=' anos',cap='🏥 ainda nos hospitais'),
 dict(k='pill',id='p4',s=64.3,e=68.3,h='🌍 lista de essenciais da <b>OMS</b>'),
 dict(k='pill',id='p5',s=68.4,e=73.5,h='🇧🇷 registro na <b>Anvisa</b> · lista de essenciais do <b>SUS</b>'),
 dict(k='pill',id='p6',s=73.6,e=78.3,h='👨‍⚕️ guardada para <b>infecções graves</b>',c='v'),
 dict(k='hd',id='h7',s=78.3,e=85.7,m='Tudo começou com<br>um punhado de <span>terra</span> 🌱'),
 dict(k='hd',id='h8',s=85.7,e=200,m='Qual peptídeo eu<br>explico no <span>próximo</span>? 💬'),
 dict(k='cta',id='cta',s=85.8,e=200,h='Manda pra alguém 📤'),
]
SFX = [(0.0,'cut_hit_punch.wav',0.55),(2.0,'impact_deep.wav',0.25),(10.1,'mallet_celesta.wav',0.3),(22.6,'mallet_celesta.wav',0.35),(27.3,'reverse_swell_cymbal.wav',0.4),
 (27.4,'cut_hit_punch.wav',0.4),(31.1,'knock_wood.wav',0.35),(42.6,'knock_wood.wav',0.4),(44.5,'cut_hit_punch.wav',0.45),(55.5,'knock_wood.wav',0.3),(57.4,'mallet_celesta.wav',0.3),
 (60.8,'knock_wood.wav',0.3),(79.8,'mallet_celesta.wav',0.3),(85.8,'knock_wood.wav',0.35)] + [(t-0.2,'whoosh_big_gust.wav',0.14) for t in [8.9,22.6,36.4,49.0,60.7,68.4,78.3]]
MUSIC = ('music_188.mp3', 5)
