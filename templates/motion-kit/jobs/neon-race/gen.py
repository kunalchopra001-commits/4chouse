# paths, speeds and camera -> shot.json (Blender bakes it) and paths.json (roads, light trails, gates)
import json, math, numpy as np
FPS=24; DUR=25.0; V=62; T0=3.0; GT=[5.2,6.7,8.2,11.0,12.5,14.0]; H=110.; ZB=-800.
ss=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1))
def cr(P,n=60):
    P=[np.array(p,float) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
def rs(P,step=1.):   # even spacing
    P=np.array(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.arange(0,d[-1],step); return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
cx=lambda z:16*math.sin(z/95.)*ss((-z-40)/150)*ss((z+735)/170)   # gentle bends, straight before the split
main=[(cx(z),z) for z in np.arange(260,-690,-2.)]
U=lambda x,u:(x,ZB-u)                                              # letter space: x, up
def rnd(P,r):        # rounded corners
    o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        a,b,c=map(np.array,(a,b,c)); p=b+(a-b)/np.linalg.norm(a-b)*r; q=b+(c-b)/np.linalg.norm(c-b)*r
        o+= [tuple((1-t)**2*p+2*t*(1-t)*b+t*t*q) for t in np.linspace(0,1,14)]
    return o+[P[-1]]
LG=json.load(open('logo.json')); four,C=[[U(x,u) for x,u in l] for l in LG['line']]   # racing lines traced from the real logo
A=main+cr([(0,-690),(-5,-715),(-15,-752),(four[0][0],four[0][1]+16),four[0]])[1:]
D=main+cr([(0,-690),(9,-715),(52,-752),(104,-780),(112,-802),C[0]],40)[1:]
DECK=22.9; hy=lambda s,n:DECK*float(ss((s-996)/(n-10-996)))      # height: road on the ground, ramp, raised letter deck
def pack(pre,let):
    n=len(rs(pre)); return rs(list(pre)+list(let)[1:]),n
pa,na=pack(A,four); pd,nd=pack(D,C)
def soft(P,n):   # take the kinks out of the road before the letters
    Q=P.copy(); K=np.exp(-np.arange(-24,25)**2/(2*8.**2)); K/=K.sum()
    for i in range(30,n+30):
        w=ss((n+30-i)/40); q=np.array([(P[i-24:i+25,k]*K).sum() for k in (0,1)]); Q[i]=P[i]*(1-w)+q*w
    return Q
pa,pd=soft(pa,na),soft(pd,nd)
S0=260-0  # path distance of z=0
def at(P,s):
    s=np.clip(s,0,len(P)-1.001); i=int(s); k=s-i; p=P[i]*(1-k)+P[i+1]*k
    j0,j1=max(0,i-2),min(len(P)-1,i+3); t=P[j1]-P[j0]; return p,t/np.linalg.norm(t)
N=round(DUR*FPS); sub=4; TS=14.25; TL=16.2; TE=19.6
sm0=lambda t:S0+V*(t-T0)
def smain(t,P,n):            # steady race, then a boost that lands both bikes on the letters together
    if t<=TS: return sm0(t)
    a=sm0(TS)
    if t<=TL: x=(t-TS)/(TL-TS); d=n-a; T=TL-TS; return a+V*T*x+(d-V*T)*x**2
    return n+(len(P)-1-n)*min(1,(t-TL)/(TE-TL))
lead=lambda t:3.2*math.sin(t*1.15+.4)*(1-ss((t-13.6)/.8))       # who is in front swaps
lane=lambda t:1.9+.4*math.sin(t*1.9)
def bikes(t):
    r=[]
    for P,n,sg in((pa,na,-1),(pd,nd,1)):
        p,T=at(P,smain(t,P,n)+sg*lead(t)); R=np.array([-T[1],T[0]]); s0=smain(t,pa,na); k=1-ss((np.hypot(*(at(pa,s0)[0]-at(pd,smain(t,pd,nd))[0]))-2)/22) if t>13.5 else 1
        cross=math.cos(math.pi*ss((t-9.0)/1.1))*math.cos(math.pi*ss((t-11.5)/1.1))          # they swap lanes in the side shot
        r.append((p+R*sg*lane(t)*k*cross,T,hy(smain(t,P,n)+sg*lead(t),n)))
    return r
mid=lambda t:at(pa,sm0(t)) if t<=TS else at(pa,sm0(TS)+V*(t-TS))
# camera keys: t, back, right, up, look ahead, look right, look up, fov
K=[(2.0,-60,5,26,-20,0,2,62),(3.1,-36,3,9,-4,0,2.,64),(3.6,-17,5,3.2,1,0,1.7,70),(4.0,-5,9.6,1.8,1.5,0,1.5,74),(4.42,11,5.8,2.,8,0,2.6,72),(4.9,13,1.6,2.6,30,0,5,72),(5.4,12.5,-.5,2.1,30,0,5,72),(6.1,11.5,-2.8,1.8,30,.4,5.2,74),(6.9,12.5,1.5,4.2,30,0,4.4,70),(7.7,12,2.6,1.8,30,-.3,5.2,75),(8.3,10.5,3.2,1.8,22,0,3.8,74),(8.62,9,7,1.7,5,0,2.8,66),(9.05,2,14,1.6,-.5,0,3.4,75),(9.65,-1,14.5,1.5,-.5,0,3.6,75),(10.05,10,7,2.4,7,0,2.8,68),(10.4,13,2.6,3.6,30,0,4.8,70),(11.1,12.5,0,2.3,30,0,5.2,74),(11.8,13.5,-1.4,1.9,30,.2,5.4,74),(12.6,13.5,0,4.4,30,0,4.6,68),(13.4,12,1.6,2.,30,0,5.2,74),(14.1,12.5,0,2.4,40,0,4.5,80),(14.6,34,0,15,45,0,0,80)]
K=[np.array(k,float) for k in K]
def rel(t):
    if t>=K[-1][0]: return K[-1][1:]
    i=max(0,sum(k[0]<=t for k in K)-1); i=min(i,len(K)-2); a,b=K[i],K[i+1]; x=np.clip((t-a[0])/(b[0]-a[0]),0,1); h=lambda j:(K[j+1]-K[j-1])/(K[j+1][0]-K[j-1][0]) if 0<j<len(K)-1 else (K[j]*0)
    d=b[0]-a[0]; m0,m1=h(i)*d*.7,h(i+1)*d*.7; return ((2*x**3-3*x*x+1)*a+(x**3-2*x*x+x)*m0+(-2*x**3+3*x*x)*b+(x**3-x*x)*m1)[1:]
cen=np.array([0.,ZB-46.])
def cam(t):
    p,T=mid(min(t,15.2)); R=np.array([-T[1],T[0]]); b,r,u,la,lr,lu,f=rel(t)
    c=p-T*b+R*r; l=p+T*la+R*lr; e=np.array([c[0],u,c[1]]); q=np.array([l[0],lu,l[1]])
    sh=.05*(1-ss((t-14.4)/.6))*ss((t-3.2)/.6); e+=sh*np.array([math.sin(t*41)+math.sin(t*67),math.sin(t*53+1)+math.sin(t*79),0])
    k=ss((t-14.12)/2.0)
    if k>0:
        top=np.array([cen[0],512.-22*ss((t-16.2)/3.4),cen[1]+12+78*(1-ss((t-16.2)/3.1))]); kk=ss((t-14.12)/2.0); e=np.array([e[0]*(1-kk)+top[0]*kk,e[1]*(1-kk**1.7)+top[1]*kk**1.7,e[2]*(1-kk)+top[2]*kk]); bb=bikes(t); mb=(bb[0][0]+bb[1][0])/2; kb=ss((t-14.2)/.6); q=q*(1-kb)+np.array([mb[0],0,mb[1]])*kb; kl=ss((t-14.7)/1.5); q=q*(1-kl)+np.array([cen[0],0,cen[1]])*kl; e[0]=e[0]*(1-kb)+q[0]*kb; kz=ss((t-14.15)/1.1); e[2]=e[2]*(1-kz)+max(e[2],q[2]+12+26*(1-kl))*kz; f=f*(1-kk)+50*kk
    return e,q,18/math.tan(math.radians(f/2))
fr=np.arange(0,N+1); r3=lambda v:[round(float(x),3) for x in v]
cams=[(t/FPS,*cam(t/FPS)) for t in fr]
def blk(i): 
    o=[]; prev=None
    for f in fr:
        p,T,y=bikes(f/FPS)[i]; a=math.degrees(math.atan2(-T[0],-T[1])); a=a if prev is None else prev+((a-prev+180)%360-180); 
        d=0 if prev is None else a-prev; prev=a; o.append(dict(t=round(f/FPS,5),at=r3([p[0],y,p[1]]),turn=round(a,3),tilt=0,ease="linear"))
    return o
gates=[]
for g in GT:
    p,T=at(pa,sm0(g)); gates.append(dict(t=g,at=r3([p[0],0,p[1]]),turn=math.atan2(-T[0],-T[1])))
blocks=[dict(name="cyan",size=[.8,1.7,3.4],grey=.8,keys=blk(0)),dict(name="amber",size=[.8,1.7,3.4],grey=.45,keys=blk(1))]
use=lambda s:"use: "+s; skip=lambda s:"skip: "+s
json.dump(dict(job="neon-race",idea="Dive through a zero into a neon world where two bikes race through six service gates and draw 4C with light.",fps=FPS,duration=DUR,size=[1080,1920],
 motion=dict(easing=use("every camera move eases; only the bikes hold a steady speed"),overshoot=use("gate labels and end-card pieces settle with a small bounce"),follow_through=use("bikes lean into bends and lane swaps, then settle"),parallax=use("floor lines, posts and towers pass at different speeds"),whip_pan=skip("the climb to the overhead view is the one big move"),motion_blur=use("several moments averaged per frame during the race")),
 look=dict(textures=use("worn metal panels, asphalt, ground plates and circuit lines, all drawn in code"),roughness_map=use("wet and dry patches on road and ground, worn and polished panels on towers"),normal_map=use("panel seams, vents and bolts on towers; plates and grain in the ground"),ambient_occlusion=use("dark where towers meet the ground and inside seams"),key_light=use("cool light from high left so the bike shapes read"),subsurface=skip("no skin or wax here"),emission_bloom=use("all light comes from glowing lines"),planar_reflection=use("wet patches mirror the city, bikes and gates; dry patches blur them"),volumetric_light=use("swaying roof beams, drifting mist and coloured haze"),depth_of_field=skip("speed blur does this job"),filmic_tone=use("soft highlights so neon keeps its colour")),
 blocks=blocks,camera=dict(keys=[dict(t=round(t,5),at=r3(e),look=r3(q),lens=round(l,3),ease="linear") for t,e,q,l in cams]),key_light=dict(at=[-20,60,20],look=[0,0,-40],power=200000,size=2,angle=100)),open("shot.json","w"))
# the interchange: woven loops (torus knots pass over and under themselves), rings and ramps on many levels
th=lambda n:np.linspace(0,2*math.pi,n+1)
def knot(p,q,R0,R1,y0,dy,n=900,ph=0):
    t=th(n); rr=R0+R1*np.cos(q*t); return np.c_[rr*np.sin(p*t+ph),y0+dy*np.sin(q*t),rr*np.cos(p*t+ph)]
south=lambda a:np.clip((1.05-abs((a+math.pi)%(2*math.pi)-math.pi))/.38,0,1)
def ring(R,y,lo): t=th(360); return np.c_[R*np.sin(t),y-(y-lo)*ss(south(t)),R*np.cos(t)]
dk=[]
def deck(P,w,c,shift=(0,cen[1])):
    P=P+np.array([shift[0],0,shift[1]]); d=np.r_[0,np.cumsum(np.hypot(P[1:,0]-P[:-1,0],P[1:,2]-P[:-1,2]))]; s=np.linspace(0,d[-1],int(d[-1]/1.6)); dk.append(dict(p=[round(float(np.interp(v,d,P[:,k])),2) for v in s for k in range(3)],w=w,c=c))
deck(ring(121,11,-3.),3.6,0); deck(ring(110,6.5,-3.),2.2,2)
deck(knot(2,5,62,36,11,5.5),3.4,0); deck(knot(3,7,70,30,9,5.),2.4,1,(0,cen[1])); deck(knot(2,9,84,18,8.5,4.2,ph=.4),1.9,2); deck(knot(1,6,36,22,7,4,ph=.3),1.9,3)
for k in range(1,7):       # slip roads from the ring out to the city
    a=.55+k*.74; t=np.linspace(0,1,120); R=119+150*t**1.15; an=a+.95*t**.7*(1 if k%2 else -1); sp=np.c_[R*np.sin(an),1.+9*(1-ss(t*1.25)),R*np.cos(an)]; ((abs(sp[:,0])<34)&(sp[:,2]>0)).any() or deck(sp,2.6,k%4)
for x,z,c in ((-86,62,1),(92,-74,3),(-70,-84,0),(20,84,2)):      # spiral ramps
    t=np.linspace(0,1,260); R=17-5*t; deck(np.c_[x+R*np.sin(t*17),1+15*t,z+R*np.cos(t*17)],1.8,c)
smp=lambda P:[round(float(x),2) for x in P.ravel()]
yy=lambda P,n:[round(hy(i,n),3) for i in range(len(P))]
json.dump(dict(decks=dk,poly=LG['poly'],ay=yy(pa,na),by=yy(pd,nd),a=smp(pa),b=smp(pd),na=na,nb=nd,gates=gates,sa=[round(smain(f/FPS,pa,na)-lead(f/FPS),2) for f in fr],sb=[round(smain(f/FPS,pd,nd)+lead(f/FPS),2) for f in fr],T=dict(split=TS,letters=TL,end=TE)),open("paths.json","w"))
print(len(pa),na,len(pd),nd)
