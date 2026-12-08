import numpy as np, wave, json
from scipy.signal import butter, sosfilt
T=json.load(open('timing.json')); S=T['starts']; W=T['words']; sr=48000; end=T['end']; n=int(end*sr)
rng=np.random.default_rng(7)
def tt(L): return np.arange(int(L*sr))/sr
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=sr,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,btype='low',fs=sr,output='sos'),x)
fx=np.zeros(n)
def add(t,s,g=1.0):
    i=int(max(0,t)*sr); e=min(n,i+len(s)); fx[i:e]+=s[:e-i]*g
def swoosh(L=0.45,up=True):
    t=tt(L); x=rng.standard_normal(len(t)); out=np.zeros_like(x); seg=int(0.01*sr)
    for k in range(0,len(x),seg):
        fr=k/len(x); fc=(400+5000*fr) if up else (5400-5000*fr)
        out[k:k+seg]=bp(x[k:k+seg+400],max(60,fc*0.6),min(20000,fc*1.4))[:len(out[k:k+seg])]
    return out*np.sin(np.pi*t/L)**1.5*0.5
def impact():
    t=tt(0.9); f=90*np.exp(-t*6)+38; return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*4.5)+lp(rng.standard_normal(len(t)),2500)*np.exp(-t*18)*0.6
def riser(L=1.2):
    t=tt(L); x=rng.standard_normal(len(t)); out=np.zeros_like(x); seg=int(0.02*sr)
    for k in range(0,len(x),seg):
        fc=300+6000*(k/len(x))**2; out[k:k+seg]=bp(x[k:k+seg+800],fc*0.7,min(20000,fc*1.3))[:len(out[k:k+seg])]
    return (out*0.5+np.sin(2*np.pi*np.cumsum(200+800*(t/L)**2)/sr)*0.15)*(t/L)**2
def sparkle():
    out=np.zeros(int(1.0*sr))
    for k in range(9):
        f=rng.uniform(2200,5200); st=rng.uniform(0,0.45); t=tt(0.35)
        s=np.sin(2*np.pi*f*t)*np.exp(-t*14)*rng.uniform(.12,.3); i=int(st*sr); out[i:i+len(s)]+=s[:len(out)-i]
    return out
def pop(f=700):
    t=tt(0.12); return np.sin(2*np.pi*(f+1800*np.exp(-t*55))*t)*np.exp(-t*32)*0.55
def click():
    t=tt(0.025); return rng.standard_normal(len(t))*np.exp(-t*400)*0.4
def key():
    t=tt(0.04); return bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*160)*0.5
def ding(f1=1318,f2=1976):
    t=tt(0.9); return (np.sin(2*np.pi*f1*t)+0.5*np.sin(2*np.pi*f2*t))*np.exp(-t*5)*0.32
def bloop(f=520):
    t=tt(0.18); return np.sin(2*np.pi*(f+500*t/0.18)*t)*np.exp(-t*18)*0.5
def buzz():
    t=tt(0.32); return np.sign(np.sin(2*np.pi*140*t))*0.18*np.exp(-t*5)+bp(rng.standard_normal(len(t)),200,900)*0.1
def ping():
    t=tt(1.2); return np.sin(2*np.pi*880*t)*np.exp(-t*3.5)*0.25+np.sin(2*np.pi*1760*t)*np.exp(-t*6)*0.1
def wt(word,i):
    lo=S[i]-0.15; hi=S[i+1] if i+1<len(S) else 1e9
    for a_,b_,w in W:
        if lo<=a_<hi and w.lower().strip('.,?').replace("'s","").startswith(word): return a_
    return S[i]
# hook: typing the question, send, thinking
add(0.0,impact(),0.45)
for x in np.arange(0.15,1.45,0.07): add(x+rng.uniform(-0.01,0.01),key(),0.9)
add(1.55,bloop(600),0.8); add(1.65,swoosh(0.3,True),0.3)
for x in (1.8,2.2,2.6): add(x,tick if False else pop(1200),0.18)
# answer list pops, not-mentioned buzz
for k in range(3): add(S[1]+0.15+k*0.22,pop(900+k*150),0.45)
add(wt('answer',1)+0.1,buzz(),0.9); add(wt('answer',1)+0.1,impact(),0.5)
add(wt('competitor',1),ding(),0.35)
# section transitions
for i in range(2,10): add(S[i]-0.22,swoosh(0.42,True),0.5); add(S[i]+0.02,click(),0.45)
add(S[2]+0.1,impact(),0.5); add(S[2]+0.15,ping(),0.7); add(S[2]+0.9,ping(),0.4)
# step1: bot bumps wall, then allowed
add(wt('block',3)-0.3,buzz(),0.5)
add(wt('block',3)+0.35,ding(1568,2349),0.5); add(wt('block',3)+0.4,swoosh(0.6,True),0.5); add(wt('block',3)+1.35,sparkle(),0.7); add(wt('block',3)+1.35,pop(1500),0.5)
# step2: cards, mismatch fixed
for k in range(3): add(S[4]+0.1+k*0.15,pop(800+k*120),0.45)
add(wt('everywhere',4),ding(),0.45); add(wt('everywhere',4)+0.2,sparkle(),0.6)
# step3: highlighter swipes
add(wt('what',5),swoosh(0.25,True),0.45); add(wt('what',5),pop(1000),0.4)
add(wt('where',5),swoosh(0.25,True),0.45); add(wt('where',5),pop(1300),0.4)
# step4: stars + review pops
for k in range(5): add(wt('reviews',6)+k*0.1,pop(1000+k*160),0.4)
add(wt('reviews',6)+0.4,bloop(700),0.5); add(wt('reviews',6)+0.8,bloop(800),0.5); add(wt('mentions',6)+0.1,ding(),0.4); add(wt('reviews',6)+0.5,sparkle(),0.6)
# llms: nice to have pop, not magic down-swoosh
add(wt('nice',7),pop(1200),0.6); add(wt('but',7),swoosh(0.5,False),0.45); add(wt('magic',7),buzz(),0.35)
add(S[8]+0.1,pop(1000),0.4)
# payoff: you're #1
add(S[9]-0.9,riser(0.85),0.4); add(S[9]+0.2,impact(),0.6); add(S[9]+0.25,ding(),0.5); add(S[9]+0.3,sparkle(),0.9)
add(T['end']-0.5,riser(0.5),0.4)
fx=fx/np.abs(fx).max()*0.9
w=wave.open('fx.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((fx*32767).astype(np.int16).tobytes()); w.close(); print('fx ok')
