# Encerramento simples (padrao desde o video 42, pedido do Maxwell em 03/12/2026):
# fundo de UMA cor (vermelho #C62828), "Siga @obolari_teorias", botao "Seguir" que vira "Seguindo ✓".
# So pede para seguir. Sem olho vermelho, sem "compartilhe", sem voz. 2,8 s.
# Uso: python3 outro_simples.py VIDEO_ENTRADA.mp4 SAIDA.mp4 [TOQUE.mp3]
#   VIDEO_ENTRADA: 1080x1920, 30 fps, com audio (a trilha ja deve terminar em fade).
#   TOQUE: som de toque/botao NOVO do video (regra: nunca repetir sons). Sem ele, o cartao fica sem som.
import sys, math, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR, TAP = 1080, 1920, 30, 2.8, 1.15
BG = (198, 40, 40)
FI = '/usr/share/fonts/opentype/inter/'
F0 = ImageFont.truetype(FI + 'Inter-SemiBold.otf', 38)
F1 = ImageFont.truetype(FI + 'Inter-ExtraBold.otf', 64)
F2 = ImageFont.truetype(FI + 'Inter-Bold.otf', 46)

def eo(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def frame(tl):
    fr = Image.new('RGBA', (W, H), (*BG, 255)); d = ImageDraw.Draw(fr)
    a = eo(tl / 0.3); dy = 30 * (1 - a)
    d.text((540, 800 + dy), 'Gostou? Então', font=F0, fill=(255, 255, 255, int(220 * a)), anchor='mm')
    d.text((540, 880 + dy), 'Siga @obolari_teorias', font=F1, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    ab = eo((tl - 0.25) / 0.3)
    if ab > 0:
        press = 1 - 0.07 * math.sin(math.pi * min(max((tl - TAP + 0.08) / 0.2, 0), 1))
        bw, bh = int(380 * press), int(104 * press); cx, cy = 540, 1040 + 20 * (1 - ab)
        box = [cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2]
        if tl < TAP + 0.05:
            d.rounded_rectangle(box, bh // 2, fill=(255, 255, 255, int(255 * ab)))
            d.text((cx, cy + 2), 'Seguir', font=F2, fill=(*BG, int(255 * ab)), anchor='mm')
        else:
            d.rounded_rectangle(box, bh // 2, outline=(255, 255, 255, 255), width=5)
            d.text((cx, cy + 2), 'Seguindo ✓', font=F2, fill=(255, 255, 255, 255), anchor='mm')
        rt = (tl - TAP) / 0.45
        if 0 <= rt <= 1:
            r = 30 + 110 * eo(rt); ov = Image.new('RGBA', fr.size, (0, 0, 0, 0))
            ImageDraw.Draw(ov).ellipse([cx + 90 - r, cy - r, cx + 90 + r, cy + r], fill=(255, 255, 255, int(110 * (1 - rt))))
            fr.alpha_composite(ov)
    return fr.convert('RGB').tobytes()

def main():
    src, out = sys.argv[1], sys.argv[2]; tap = sys.argv[3] if len(sys.argv) > 3 else None
    tmp = tempfile.mkdtemp(); card = os.path.join(tmp, 'card.mp4')
    aud = ['-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=48000:cl=stereo']
    if tap: aud = ['-i', tap]
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          *aud, '-filter_complex', f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(TAP*1000)}|{int(TAP*1000)},apad,atrim=0:{DUR}[a]' if tap else '[1:a]anull[a]',
                          '-map', '0:v', '-map', '[a]', '-t', str(DUR), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', card],
                         stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS))
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-i', card, '-filter_complex',
                    '[0:v]fps=30,format=yuv420p[v0];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];'
                    '[1:v]format=yuv420p[v1];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
                    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', out], check=True)
    print('ok', out)

if __name__ == '__main__':
    main()
