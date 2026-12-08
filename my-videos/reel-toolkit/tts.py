import wave, numpy as np, json, sys
from piper import PiperVoice, SynthesisConfig
VOICE=sys.argv[1]; LS=float(sys.argv[2])
V=PiperVoice.load(VOICE)
lines=[l.strip() for l in open('lines.txt') if l.strip()]
sr=V.config.sample_rate; out=[np.zeros(int(0.06*sr))]; starts=[]; ends=[]; t=0.06
for k,l in enumerate(lines):
    with wave.open(f'l{k}.wav','wb') as wf: V.synthesize_wav(l,wf,syn_config=SynthesisConfig(length_scale=LS,noise_scale=0.62,noise_w_scale=0.75))
    w=wave.open(f'l{k}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+900]
    starts.append(round(t,3)); out.append(a); t+=len(a)/sr; ends.append(round(t,3))
    gap=0.3 if k in (0,1) else 0.42
    out.append(np.zeros(int(gap*sr))); t+=gap
v=np.concatenate(out)
w=wave.open('voice_raw.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((v/np.abs(v).max()*0.9*32767).astype(np.int16).tobytes()); w.close()
json.dump({'starts':starts,'ends':ends,'end':round(t+0.25,3)},open('t0.json','w'))
print(starts,round(t,2))
