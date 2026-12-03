SERIE = 'PEPTÍDEOS · TEPROTIDA'
SCRIPT = '''Um dos remédios de pressão mais conhecidos do mundo começou no veneno de uma cobra brasileira. A jararaca. Em 1965, em Ribeirão Preto, o cientista brasileiro Sérgio Ferreira estudava esse veneno. E achou nele pequenas correntes de aminoácidos, como as contas de um colar. Peptídeos. Esses peptídeos faziam algo curioso. Travavam uma enzima do nosso corpo, a ECA. A ECA fabrica uma substância que aperta os vasos, como quem aperta uma mangueira. Com a ECA travada, os vasos relaxam. E a pressão cai. Espera, que a história fica melhor. Em Londres, no laboratório de John Vane, que depois ganhou o Prêmio Nobel, o efeito foi confirmado. Então, cientistas da farmacêutica Squibb copiaram um desses peptídeos da cobra: a teprotida, com nove aminoácidos. Em testes com pessoas, ela baixou a pressão. O problema? Só funcionava na veia. Aí eles desenharam uma molécula menor, inspirada no peptídeo da jararaca, que podia virar comprimido. Nasceu o captopril. Nos Estados Unidos, a FDA aprovou o captopril em 1981. No Brasil, ele tem registro na Anvisa e está na lista de remédios essenciais do SUS. A teprotida em si nunca virou remédio de farmácia. Ela foi a ponte. E dessa ponte nasceu uma família inteira de remédios de pressão. Tudo começou com uma cobra brasileira e um cientista brasileiro. Conteúdo educativo. Não é recomendação médica nem sugestão de uso. Qual remédio você quer saber de onde veio? Comenta aqui.'''
KEY = ['pressão','cobra','brasileira','jararaca','1965','ferreira','peptídeos','eca','relaxam','cai','londres','nobel','teprotida','nove','veia','comprimido','captopril','1981','anvisa','sus','ponte','família','brasileiro']
# [início, id Mixkit, offset]
SCENES = [[0,'48471',1],[2.4,'35977',1],[5.5,'45187',1],[6.6,'28417',0.5],[9.7,'47780',1],[13.0,'33268',1],[16.0,'3839',0.5],[18.4,'23618',1],
 [23.7,'22473',1],[28.2,'12530',1],[32.0,'28370',1],[33.9,'4079',0.5],[37.9,'23032',1],[40.2,'4750',1],[44.5,'4619',1],[47.0,'6622',1],
 [50.5,'47782',1],[52.2,'34643',1],[57.9,'1776',0.5],[59.8,'5769',1],[64.6,'42080',1],[69.9,'28419',1],[74.3,'35887',0.5],[78.2,'49554',1],[82.0,'8812',1]]
PUNCH = [5.6, 17.4, 30.6, 44.6, 57.9, 61.9, 73.1]
OVERLAYS = [
 dict(k='hd',id='h0',s=0,e=6.6,m='O remédio de pressão<br>que veio de uma<br><span>cobra brasileira</span> 🐍'),
 dict(k='hd',id='h1',s=6.6,e=18.4,m='Ribeirão Preto,<br><span>1965</span> 🇧🇷',sub='o cientista Sérgio Ferreira'),
 dict(k='pill',id='p1',s=9.8,e=16.0,h='🔬 estudando o veneno da <b>jararaca</b>'),
 dict(k='beads',id='bd',s=16.0,e=18.4,n=9,step=0.12,cap='🧬 <b>peptídeos</b> = contas de um colar'),
 dict(k='hd',id='h2',s=18.4,e=32.0,m='Eles travam<br>a <span>ECA</span> 🔒',sub='uma enzima do nosso corpo'),
 dict(k='pill',id='p2',s=23.8,e=28.2,h='🫱 a ECA <b>aperta</b> os vasos, como uma mangueira'),
 dict(k='pill',id='p3',s=28.2,e=32.0,h='🔓 ECA travada → vasos <b>relaxam</b> → pressão <b>cai</b>',c='v'),
 dict(k='stamp',id='st1',s=32.0,e=33.9,h='ESPERA…',c='lime',freeze=True),
 dict(k='hd',id='h3',s=33.9,e=40.1,m='Londres 🇬🇧',sub='laboratório de John Vane · <span>Prêmio Nobel</span> depois'),
 dict(k='hd',id='h4',s=40.1,e=52.1,m='<span>Teprotida</span>',sub='o peptídeo da cobra, copiado em laboratório'),
 dict(k='beads',id='bd2',s=45.5,e=47.0,n=9,step=0.1,cap='<b>9</b> aminoácidos'),
 dict(k='pill',id='p4',s=47.0,e=49.7,h='📉 em testes com pessoas: <b>baixou a pressão</b>'),
 dict(k='stamp',id='st2',s=49.7,e=52.1,h='O PROBLEMA?<br><b>só na veia</b>',c='red',freeze=True),
 dict(k='hd',id='h5',s=52.1,e=59.8,m='Uma molécula menor<br>que vira <span>comprimido</span> 💊'),
 dict(k='drop',id='dr1',s=57.9,e=59.8,h='💊 CAPTOPRIL'),
 dict(k='hd',id='h6',s=59.8,e=74.2,m='Status pelo mundo 🌎'),
 dict(k='count',id='cn1',s=60.0,e=64.5,a=1965,b=1981,d=2.4,pre='',cap='🇺🇸 FDA aprovou o captopril'),
 dict(k='pill',id='p5',s=64.6,e=69.8,h='🇧🇷 registro na <b>Anvisa</b> · lista de essenciais do <b>SUS</b>'),
 dict(k='pill',id='p6',s=69.9,e=74.2,h='🌉 a teprotida não virou remédio: foi a <b>ponte</b>',c='v'),
 dict(k='hd',id='h7',s=74.2,e=82.0,m='Uma família inteira<br>de <span>remédios de pressão</span>',sub='os inibidores da ECA'),
 dict(k='hd',id='h8',s=82.0,e=200,m='Qual remédio você quer<br>saber <span>de onde veio</span>? 💬'),
 dict(k='cta',id='cta',s=86.1,e=200,h='Comenta aqui 👇'),
]
SFX = [(0.0,'pro_sub_drop_low.wav',0.55),(5.55,'glitch_hit.wav',0.3),(16.05,'pro_tap_soft.wav',0.35),(17.4,'pluck_kalimba.wav',0.3),
 (32.0,'downlifter_tape.wav',0.45),(32.0,'glitch_hit.wav',0.35),(49.7,'glitch_hit.wav',0.4),(57.9,'pluck_kalimba.wav',0.4),(60.0,'pro_tap_soft.wav',0.35),
 (73.0,'pluck_kalimba.wav',0.28),(86.1,'pro_tap_soft.wav',0.35)] + [(t-0.15,'whoosh_fast_whip.wav',0.16) for t in [6.6,18.4,33.9,40.2,52.2,59.8,64.6,74.3,82.0]]
MUSIC = ('music_625.mp3', 8)
