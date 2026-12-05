import numpy as np, wave, json
from scipy.signal import butter, sosfilt
from pedalboard import Pedalboard, Reverb, Delay, Compressor, LowpassFilter, HighpassFilter, Chorus, Limiter, Gain
T=json.load(open('timing.json')); S=T['starts']; sr=48000; END=T['end']+0.6; n=int(END*sr)
BPM=110; beat=60/BPM; rng=np.random.default_rng(11)
def tt(L): return np.arange(int(L*sr))/sr
def hp(x,f): return sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
def bpf(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def mtof(m): return 440*2**((m-69)/12)
def saw(f,L,h=10):
    t=tt(L); return sum(((-1)**(k+1))*np.sin(2*np.pi*f*k*t)/k for k in range(1,h+1))*(2/np.pi)
def adsr(L,a=0.01,d=0.1,s=0.7,r=0.2):
    N=int(L*sr); e=np.ones(N)*s; A=int(a*sr); D=int(d*sr); R=int(r*sr)
    e[:A]=np.linspace(0,1,A); e[A:A+D]=np.linspace(1,s,len(e[A:A+D])); e[-R:]*=np.linspace(1,0,R); return e
tracks={k:np.zeros(n) for k in ['kick','clap','hat','bass','pad','pluck']}
def put(tr,t,s,g=1):
    i=int(t*sr); e=min(n,i+len(s));
    if i<n: tracks[tr][i:e]+=s[:e-i]*g
def kick():
    t=tt(0.4); f=45+110*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*7)+np.exp(-t*400)*rng.standard_normal(len(t))*0.1
def clap():
    t=tt(0.25); x=rng.standard_normal(len(t)); env=np.exp(-t*22)
    for d in (0.0,0.012,0.024): env+=np.where(t>d,np.exp(-(t-d)*120),0)*0.6
    return bpf(x,900,3500)*env*0.6
def hat(open_=False):
    t=tt(0.18 if open_ else 0.05); return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*(18 if open_ else 90))*0.35
CH=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
ROOT=[45,41,48,43]
# sections: energy per time
def section(t):
    if t<S[1]-0.05: return 'intro'
    if S[2]-0.05<=t<S[3]-0.05: return 'dip'
    if t>=S[9]-0.05: return 'outro'
    return 'full'
nb=int(END/beat)+1
for b in range(nb):
    t0=b*beat; sec=section(t0); bar=(b//4)%4; pos=b%4
    if sec in('full',):
        put('kick',t0,kick(),1.0)
        if pos in (1,3): put('clap',t0,clap(),0.9)
    if sec=='intro' and pos==0 and t0>S[1]-2*beat*4: pass
    # hats 8ths
    if sec in('full','intro','dip'):
        for h in range(2):
            g=0.6 if h else 0.35
            if sec=='intro': g*=0.5
            if sec=='dip': g*=0.3
            put('hat',t0+h*beat/2,hat(open_=(h==1 and sec=='full')),g)
    # bass 8ths
    if sec in('full','dip'):
        for h in range(2):
            f=mtof(ROOT[bar]+(12 if (h==1 and pos%2==1) else 0)); L=beat/2*0.9
            s=(np.sin(2*np.pi*f*tt(L))*0.8+saw(f,L,4)*0.3)*adsr(L,0.005,0.08,0.6,0.05)
            put('bass',t0+h*beat/2,s,0.55 if sec=='full' else 0.25)
    # pad per bar
    if pos==0:
        L=beat*4+0.3
        s=sum(saw(mtof(m)*d,L,6) for m in CH[bar] for d in (0.997,1.003))*adsr(L,0.25,0.3,0.8,0.4)/6
        put('pad',t0,s,0.35 if sec!='outro' else 0.45)
    # pluck arp 16ths
    if sec in('full','intro'):
        notes=CH[bar]+[CH[bar][0]+12]
        for q in range(4):
            m=notes[(pos*4+q)%4]+12; L=0.22; f=mtof(m)
            s=(saw(f,L,8)*0.6+np.sin(2*np.pi*f*tt(L))*0.4)*np.exp(-tt(L)*14)
            put('pluck',t0+q*beat/4,s,0.32 if sec=='full' else 0.2)
# final chord hit at outro
L=3.0; put('pad',S[9]-0.05,sum(saw(mtof(m),L,6) for m in CH[2]+[60])*adsr(L,0.01,0.6,0.5,1.2)/4,0.6); put('kick',S[9]-0.05,kick(),1.0)
# FX per track
def fxb(x,board): return board(x.astype(np.float32).reshape(1,-1),sr).reshape(-1)
tracks['pad']=fxb(tracks['pad'],Pedalboard([LowpassFilter(2400),Chorus(rate_hz=0.6,depth=0.25,mix=0.4),Reverb(room_size=0.6,wet_level=0.35,dry_level=0.7)]))
tracks['pluck']=fxb(tracks['pluck'],Pedalboard([LowpassFilter(5000),Delay(delay_seconds=beat*0.75,feedback=0.3,mix=0.25),Reverb(room_size=0.4,wet_level=0.25,dry_level=0.8)]))
tracks['bass']=fxb(tracks['bass'],Pedalboard([LowpassFilter(900),Compressor(threshold_db=-18,ratio=4)]))
tracks['clap']=fxb(tracks['clap'],Pedalboard([Reverb(room_size=0.3,wet_level=0.2,dry_level=0.9)]))
# sidechain pump from kick on pad/bass/pluck
kenv=np.zeros(n); 
for b in range(nb):
    t0=b*beat
    if section(t0)=='full':
        i=int(t0*sr); L=int(beat*sr); e=1-0.5*np.exp(-np.arange(L)/sr*9); kenv[i:i+L]=np.minimum(kenv[i:i+L] if kenv[i:i+L].any() else 1,e[:len(kenv[i:i+L])])
kenv[kenv==0]=1
for k in ('pad','bass','pluck'): tracks[k]*=kenv
mix=tracks['kick']*0.9+tracks['clap']*0.55+tracks['hat']*0.5+tracks['bass']*0.9+tracks['pad']*0.8+tracks['pluck']*0.7
# filter automation: intro opens up, dip muffled
t=np.arange(n)/sr
low=sosfilt(butter(2,700,'low',fs=sr,output='sos'),mix)
w=np.ones(n)
w[t<S[1]]=np.clip((t[t<S[1]])/S[1],0,1)*0.75   # intro gradually opens
dip=(t>=S[2]-0.05)&(t<S[3]-0.05); w[dip]=0.0
mix=low*(1-w)+mix*w
# fade out end
fo=t>END-1.5; mix[fo]*=np.linspace(1,0,fo.sum())
mix=fxb(mix,Pedalboard([HighpassFilter(30),Compressor(threshold_db=-14,ratio=2.5,attack_ms=10,release_ms=120),Limiter(threshold_db=-1)]))
mix=mix/np.abs(mix).max()*0.9
wv=wave.open('music.wav','w'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((mix*32767).astype(np.int16).tobytes()); wv.close()
print('music',round(n/sr,2))
