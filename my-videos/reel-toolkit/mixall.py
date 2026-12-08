import numpy as np, wave, json
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
T=json.load(open('timing.json')); sr=48000; n=int(T['end']*sr)
def fit(a): return np.pad(a,(0,max(0,n-len(a))))[:n]
v=fit(rd('voice.wav')); fx=fit(rd('fx.wav')); mu=fit(rd('music.wav'))
venv=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); act=np.minimum(1,venv/0.03)
act=np.convolve(act,np.ones(9600)/9600,'same')
mix=v*1.0+fx*0.42*(1-0.3*act)+mu*0.30*10**(-(7*act)/20)
mix=mix/np.abs(mix).max()*0.95
w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close(); print('mix ok')
