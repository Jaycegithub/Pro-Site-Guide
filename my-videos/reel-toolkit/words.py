import json, wave, numpy as np
from faster_whisper import WhisperModel
w=wave.open('voice.wav'); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
a16=a[::3].copy()
m=WhisperModel('small.en',device='cpu',compute_type='int8')
segs,_=m.transcribe(a16,word_timestamps=True,language='en',initial_prompt='ChatGPT. ProSiteGuide. prositeguide.com. llms.txt.')
W=[[round(x.start,2),round(x.end,2),x.word.strip()] for s in segs for x in s.words]
T=json.load(open('t0.json')); T['words']=W
T['env']=[min(1,round(float(np.sqrt(np.mean(a[k:k+1600]**2))*6),3)) for k in range(0,len(a),1600)]
json.dump(T,open('timing.json','w')); print(' '.join(x[2] for x in W))
