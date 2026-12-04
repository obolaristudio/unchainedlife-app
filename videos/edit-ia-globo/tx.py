import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-map","0:a:0","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
audio = np.frombuffer(raw,np.int16).astype(np.float32)/32768
m = WhisperModel("small", device="cpu", compute_type="int8")
segs,_ = m.transcribe(audio, language="pt", word_timestamps=True)
words=[]
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}")
    for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)})
json.dump(words,open(out,"w"),ensure_ascii=False,indent=0)
