# original score, built in code: 160 bpm, every gate lands on a bar line
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt
SR=48000; DUR=25.; N=int(SR*DUR); T=np.arange(N)/SR; L=np.zeros(N); R=np.zeros(N); rg=np.random.default_rng(4); B=.375; G=[5.2,6.7,8.2,11.,12.5,14.]
f=lambda m:440*2**((m-69)/12)
def add(x,t,g=1,pan=0,duck=False):
    i=int(t*SR); 
    if i<0 or i>=N: return
    x=x[:N-i]*g; L[i:i+len(x)]+=x*np.cos((pan+1)*np.pi/4)*1.2; R[i:i+len(x)]+=x*np.sin((pan+1)*np.pi/4)*1.2
flt=lambda x,c,k='low',o=2:sosfilt(butter(o,np.clip(np.array(c)/(SR/2),1e-4,.99),k,output='sos'),x)
def saw(fr,d,det=(0,)):
    t=np.arange(int(d*SR))/SR; o=0
    for c in det:
        w=fr*2**(c/1200); k=int(min(40,15000/w)); p=rg.random()*6; o=o+sum(np.sin(2*np.pi*w*n*t+p*n)/n for n in range(1,k+1))
    return o/len(det)
env=lambda n,a,d:np.minimum(np.arange(n)/SR/a,1)*np.exp(-np.arange(n)/SR/d)
def kick(): t=np.arange(int(.34*SR))/SR; return np.sin(2*np.pi*(46*t+(150/28)*(1-np.exp(-28*t))))*np.exp(-t*9)+.25*np.exp(-t*400)*rg.standard_normal(len(t))
def hat(d=.035): n=int(.12*SR); return flt(rg.standard_normal(n),8000,'high')*np.exp(-np.arange(n)/SR/d)
def snare(): n=int(.3*SR); t=np.arange(n)/SR; return flt(rg.standard_normal(n),[900,9000],'band')*np.exp(-t*14)*.8+np.sin(2*np.pi*185*t)*np.exp(-t*24)*.5
def boom(d=1.6): n=int(d*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(34*t+(70/9)*(1-np.exp(-9*t))))*np.exp(-t*2.6)+flt(rg.standard_normal(n),900)*np.exp(-t*6)*.5
def whoosh(d,c0,c1,pw=2.):
    n=int(d*SR); x=rg.standard_normal(n); o=np.zeros(n); m=40
    for i in range(m):
        a,b=i*n//m,(i+1)*n//m; a0=max(0,a-1200); c=c0*(c1/c0)**(i/m); y=flt(x[a0:b],[c*.6,min(c*1.6,20000)],'band'); o[a:b]=y[a-a0:]
    return o*np.linspace(0,1,n)**pw
def pluck(m,d=.28): x=saw(f(m),d,(-6,6)); n=len(x); return flt(x,5200)*env(n,.003,d*.35)
roots=[45,45,41,43]; bar=lambda k:.7+1.5*k        # A A F G
chord={45:(57,60,64,71),41:(53,57,60,67),43:(55,59,62,69)}
# intro: quiet digital ticks and a rise through the zero
for k in range(int(3/ (B/2))): add(np.sin(2*np.pi*f([81,88,84,93][k%4])*np.arange(2400)/SR)*np.exp(-np.arange(2400)/420),k*B/2,.05+.05*k/16,rg.uniform(-.7,.7))
add(whoosh(2.35,180,7500,2.6),.68,.5); x=saw(f(33),3.1,(-7,7)); add(flt(x,240)*np.linspace(.15,1,len(x))**2,0,.4)
add(boom(),3.02,.95)
ks=kick(); sn=snare(); duck=np.ones(N)
def beat(a,b,sn_on=True,k_on=True):
    for i in range(int(round((b-a)/B))):
        t=a+i*B
        if k_on: add(ks,t,.85); j=int(t*SR); n=min(int(.26*SR),N-j); duck[j:j+n]=np.minimum(duck[j:j+n],.35+.65*np.linspace(0,1,n)**.7)
        if sn_on and i%2: add(sn,t,.34)
        add(hat(),t+B/2,.16,.3); add(hat(.018),t+B/4,.07,-.3); add(hat(.018),t+3*B/4,.07,-.3)
beat(3.7,14.0-1e-6); beat(17.0,20.0-1e-6)
beds=[np.zeros(N),np.zeros(N)]; L0,R0=L,R; L,R=beds
for k in range(-1,16):
    t0=bar(k); rt=roots[(k-2)%4] if k<13 else 45
    if t0<3.2 or t0>=20: continue
    brk=14.<t0<16.9
    if not brk:
        for s in range(16): x=saw(f(rt-12+(12 if s%4==2 else 0)),B/4*.95,(-5,5)); add(flt(x,520+500*(k%4==3)+(250 if s%2 else 0))*env(len(x),.004,.09),t0+s*B/4,.62)
    for s in range(16):
        c=chord[rt]; m=c[[0,2,1,3,2,3,1,2][s%8]]+12+(12 if (s//4)%2 else 0); add(pluck(m),t0+s*B/4,(.10 if t0<5 else .15) if not brk else .11,.55*(-1)**s); add(pluck(m),t0+s*B/4+B*.75,.05,-.55*(-1)**s)
    p=sum(saw(f(m),1.6,(-9,0,9)) for m in chord[rt])/4; p=flt(p,1500 if not brk else 2600); e=np.minimum(np.arange(len(p))/SR/.06,1)*np.minimum((len(p)-np.arange(len(p)))/SR/.12,1); add(p*e,t0,.20,-.35); add(np.roll(p,400)*e,t0,.20,.35)
beds=[L*duck,R*duck]; L,R=L0+beds[0],R0+beds[1]
# gates: one deep hit and one rising bell each
for t,m in zip(G,(69,72,76,79,81,84)):
    add(whoosh(.5,500,6000),t-.5,.3); add(boom(1.),t,.6); n=int(1.6*SR); tt=np.arange(n)/SR
    b=sum(np.sin(2*np.pi*f(m)*r*tt)*np.exp(-tt*(2.6+r))*a for r,a in ((1,1),(2.01,.5),(3.02,.25),(4.2,.12))); add(b,t,.17,-.2); add(b,t+.19,.07,.4)
# climb, then the letters lighting up
add(whoosh(2.0,250,5200,1.4),14.9,.28); add(boom(),17.0,.7)
for i in range(16): add(sn,18.5+i*1.5/16,.05+.015*i)
add(whoosh(1.5,400,9000,2.2),18.5,.42)
add(boom(2.6),20.0,1.); 
for d,c,g in ((20.0,(45,57,64,69,72,76),1.),(20.75,(41,53,60,69,72,77),1.7),(22.25,(45,57,64,69,71,76),2.0)):
    ln=(20.95,22.4,25.)[(20.0,20.75,22.25).index(d)]-d; p=sum(saw(f(m),ln,(-8,0,8)) for m in c)/5; p=flt(p,2600); e=np.minimum(np.arange(len(p))/SR/.01,1)*np.exp(-np.arange(len(p))/SR/1.9)*np.minimum((len(p)-np.arange(len(p)))/SR/.15,1); add(p*e,d,.42*g,-.3); add(np.roll(p,500)*e,d,.42*g,.3)
add(boom(1.2),20.75,.7)
for i,m in enumerate((76,81,84,88,93)): add(pluck(m,.7),21.35+i*.22,.26,(-.4,.4)[i%2])
S=np.stack([L,R]); d=np.zeros_like(S)      # small room
for k,g in ((.031,.22),(.053,.18),(.089,.14),(.137,.1),(.211,.07)): j=int(k*SR); d[:,j:]+=S[::-1,:-j]*g
S=S+d*.8; S=sosfilt(butter(2,28/(SR/2),'high',output='sos'),S); S=np.tanh(S/np.percentile(np.abs(S),99.7)*.95); S*=np.minimum(1,(DUR-T)/.9)
w=wave.open(sys.argv[1] if len(sys.argv)>1 else 'raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S.T*.8*32767).astype('<i2').tobytes())
