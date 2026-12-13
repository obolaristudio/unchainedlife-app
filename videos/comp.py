import subprocess,sys
d=sys.argv[1]; T=90.0
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{d}/work/bg.mp4','-c:v','libvpx-vp9','-an','-t',str(T),'-f','null','-'],check=False)
cmd=['ffmpeg','-v','error','-y','-i',f'{d}/work/bg.mp4','-c:v','libvpx-vp9','-i',f'{d}/work/ov.webm',
     '-filter_complex','[0:v]trim=0:%.2f,setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1[b];[1:v]fps=30,scale=1080:1920,setsar=1[o];[b][o]overlay=0:0:format=auto,format=yuv420p[v]'%T,
     '-map','[v]','-an','-c:v','libx264','-crf','18','-preset','medium','-profile:v','high','-pix_fmt','yuv420p','-r','30','-t',str(T),f'{d}/work/comp.mp4']
subprocess.run(cmd,check=True)
print(d,'comp ok',subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size','-of','csv=p=0',f'{d}/work/comp.mp4'],capture_output=True,text=True).stdout.strip())
