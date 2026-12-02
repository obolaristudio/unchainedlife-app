import json,subprocess,sys,importlib.util
d,music,moff,imp,whs,pop,riser,riser_at=sys.argv[1:9]
sp=importlib.util.spec_from_file_location('c',f'{d}/spec.py'); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
S=json.load(open(f'{d}/scenes.json')); T=C.T
B='/home/user/unchainedlife-app/brand/'
cues=[(0.0,B+imp,0.55)]+[(s[0],B+whs,0.22) for s in S[1:]]+[(t,B+pop,0.35) for _,t in C.SL]+[(t,B+imp,0.5) for t in C.IMPACTS]
rd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',B+riser],capture_output=True,text=True).stdout)
cues.append((max(0,float(riser_at)-rd),B+riser,0.3))
inp=['-i',f'{d}/voz.wav','-ss',moff,'-i',music]
fl=[]; 
for i,(t,f,v) in enumerate(cues):
    inp+=['-i',f]; fl.append(f'[{i+2}:a]aresample=44100,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{i}]')
n=len(cues)
fc=';'.join(fl)+';'+''.join(f'[s{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0[sfx];'
fc+=f'[1:a]aresample=44100,volume=0.16,atrim=0:{T},afade=t=in:d=1,afade=t=out:st={T-2.5}:d=2.5[m];[0:a]aresample=44100,asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];'
fc+=f'[v1][md][sfx]amix=inputs=3:normalize=0,atrim=0:{T},loudnorm=I=-14:TP=-1:LRA=11[out]'
subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex',fc,'-map','[out]','-ar','48000',f'{d}/mix.wav'],check=True)
fc2=';'.join(fl)+';'+''.join(f'[s{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0[out]'
subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex',fc2,'-map','[out]',f'{d}/sfx.wav'],check=True)
json.dump([{'t':t,'arquivo':f.replace(B,'brand/'),'vol':v} for t,f,v in cues],open(f'{d}/cues.json','w'),indent=0)
print('mix ok',n)
