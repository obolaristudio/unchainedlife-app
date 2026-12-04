# Fundo do Reel: painel central nítido (1080x1100, y=420) + mesmo material desfocado ao fundo.
# (inicio, fonte, offset_no_clipe, centro_x_do_recorte | None=clipe vertical | 'img'=imagem com zoom lento)
import subprocess, json
T = 160.0
S = [
 (0.00,'46627',1.0,0.5),(3.72,'22790',4.0,0.5),(9.00,'46991',1.0,0.5),(12.10,'31774',1.0,0.5),
 (16.34,'23282',1.0,0.5),(20.02,'img1',0,'img'),(22.32,'28450',3.0,0.5),(24.86,'img2',0,'img'),
 (28.70,'32910',1.0,0.5),(32.20,'img3',0,'img'),(34.12,'47267',2.0,0.5),(36.92,'2381',2.0,None),
 (40.76,'45676',2.0,0.5),(44.16,'4111',1.0,0.5),(46.24,'51609',2.0,0.5),(48.18,'7870',1.0,0.5),
 (51.96,'31100',3.0,0.5),(56.34,'18307',0.5,None),(61.10,'img4',0,'img'),(68.40,'31126',2.0,0.5),
 (71.00,'10417',1.0,None),(73.92,'22168',1.0,0.5),(79.96,'41649',0.5,0.5),(82.16,'img5',0,'img'),
 (85.90,'19349',1.0,0.5),(89.80,'47266',2.0,0.5),(95.14,'47008',1.0,0.5),(96.82,'2501',1.0,0.5),
 (98.22,'49379',1.0,0.5),(101.86,'47014',2.0,0.5),(103.84,'9757',2.0,0.5),(111.42,'47320',1.0,0.5),
 (113.08,'47799',1.0,0.5),(117.12,'45772',1.0,0.5),(123.98,'47089',2.0,0.5),(127.20,'47267',9.0,0.3),
 (134.22,'24033',2.0,0.5),(138.74,'31590',1.0,0.5),(141.64,'47016',2.0,0.5),(143.96,'46981',2.0,0.5),
 (146.24,'47238',1.0,0.5),(150.62,'14886',2.0,0.5),(152.54,'39774',1.0,0.5),(156.32,'img1',0,'img'),
]
PW, PH = 1080, 1100
def run(a): subprocess.run(a, check=True)
if __name__ == '__main__':
    for i,(a,src,off,cx) in enumerate(S):
        b = S[i+1][0] if i+1 < len(S) else T
        d = round(b-a, 3); out = f'sc_{i:02d}.mp4'
        if cx == 'img':
            n = int(d*30)+2
            fc = (f"[0:v]scale=2160:2160,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1100:fps=30,setsar=1,split[p][q];"
                  f"[q]scale=1920:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8,setsar=1[bg];"
                  f"[bg][p]overlay=0:420,format=yuv420p")
            run(['ffmpeg','-loglevel','error','-y','-loop','1','-i',f'img/{src}.png','-filter_complex',fc,'-t',str(d),'-an','-c:v','libx264','-crf','17','-preset','veryfast',out])
            continue
        if cx is None:
            panel = f'scale={PW}:-2,crop={PW}:{PH}'
        else:
            cw = round(720*PW/PH); x = int(max(0, min(1280-cw, 1280*cx-cw/2)))
            panel = f'crop={cw}:720:{x}:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.6'
        fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];[a]{panel},setsar=1[p];"
              f"[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8,setsar=1[bg];"
              f"[bg][p]overlay=0:420,format=yuv420p")
        # clipes curtos entram em loop para cobrir a cena
        run(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-ss',str(off),'-i',f'stock/{src}.mp4','-t',str(d),'-filter_complex',fc,'-an','-c:v','libx264','-crf','17','-preset','veryfast',out])
    open('list.txt','w').write(''.join(f"file 'sc_{i:02d}.mp4'\n" for i in range(len(S))))
    run(['ffmpeg','-loglevel','error','-y','-f','concat','-i','list.txt','-c','copy','hf/assets/bg.mp4'])
    json.dump(S, open('scenes.json','w'))
    print('ok', len(S), 'cenas')
