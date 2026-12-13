import json,subprocess,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
def load(p):
    o=p+'.16k.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ar','16000','-ac','1','-c:a','pcm_s16le',o],check=True)
    with wave.open(o) as w: raw=w.readframes(w.getnframes())
    return np.frombuffer(raw,dtype=np.int16).astype(np.float32)/32768.0
for name in ['adipotida','enfuvirtida']:
    a=load(f'{name}/in/voz.wav')
    segs,info=m.transcribe(a,language='pt',word_timestamps=True,vad_filter=False,beam_size=5)
    W=[];txt=[]
    for s in segs:
        txt.append(s.text)
        for w in s.words:
            t=w.word.strip()
            if t: W.append({'w':t,'s':round(w.start,2),'e':round(w.end,2)})
    json.dump(W,open(f'{name}/in/vwords.json','w'),ensure_ascii=False)
    open(f'{name}/in/transcricao.txt','w',encoding='utf-8').write(''.join(txt))
    print(name,'palavras:',len(W),'fim:',W[-1]['e'])
