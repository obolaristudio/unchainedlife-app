import subprocess,glob,os,sys
d=sys.argv[1]
fs=sorted(glob.glob(f'{d}/stock/*.mp4'))
os.makedirs(f'{d}/th',exist_ok=True)
for f in fs:
    i=os.path.basename(f)[:-4]
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',f,'-vframes','1','-vf',f"scale=320:-2,drawtext=text='{i}':x=6:y=6:fontsize=30:fontcolor=yellow:box=1:boxcolor=black@0.7",f'{d}/th/{i}.png'],check=False)
ths=sorted(glob.glob(f'{d}/th/*.png'))
subprocess.run(['ffmpeg','-v','error','-y','-pattern_type','glob','-i',f'{d}/th/*.png','-vf','tile=5x5:padding=4','-frames:v','1',f'{d}/contact.png'],check=True)
print(d,'clips',len(fs))
