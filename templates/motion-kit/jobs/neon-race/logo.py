# trace the real logo letters -> outline polygons, inset racing line, and a distance/progress picture (logo.png)
import cv2, json, numpy as np
im=cv2.imread('icon-512.png',cv2.IMREAD_UNCHANGED)[...,:3]; K=4; g=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(float).sum(2)
SC=.66; ink=(g<230).astype(np.uint8); ink[:140*K]=0; ink[360*K:]=0; ink[:,:90*K]=0; ink[:,430*K:]=0
n,lab,st,_=cv2.connectedComponentsWithStats(ink); o=sorted([i for i in range(1,n) if st[i,4]>5000],key=lambda i:st[i,0]); print('letters',[st[i].tolist() for i in o])
W=lambda p:np.c_[(p[:,0]/K-260)*SC,46+(256-p[:,1]/K)*SC]      # px -> letter space x, up
four=np.array([(173,181.2),(224,181.2),(167.6,266.5),(188,266.5),(188,243.4),(236,243.4),(236,266.5),(256,266.5),(256,306.2),(236,306.2),(236,332),(186.8,332),(186.8,306.2),(108.4,306.2),(108.4,273.5)])*K
def smooth(c,s):
    k=np.arange(-int(4*s),int(4*s)+1); w=np.exp(-k**2/(2*s*s)); w/=w.sum(); return sum(np.roll(c,-i,0)*a for i,a in zip(k,w))
def even(c,step):
    c=np.vstack([c,c[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; s=np.linspace(0,d[-1],int(d[-1]/step)+1)[:-1]; return np.c_[np.interp(s,d,c[:,0]),np.interp(s,d,c[:,1])]
cont=lambda m:max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float)
# C: smooth the curve but keep the four sharp corners of its ends
c=cont((lab==o[1]).astype(np.uint8)); cs=smooth(c,9); sh=np.hypot(*(smooth(c,3)-smooth(c,16)).T); w=np.clip(1-sh/5,0,1); w=np.minimum.reduce([np.roll(w,k) for k in range(-10,11)])[:,None]; C=even(cs*w+smooth(c,1.5)*(1-w),6)
masks=[]; 
for P in (four,C): m=np.zeros(ink.shape,np.uint8); cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],1,shift=4); masks.append(m)
print('match',[(float((m&ink&(lab==k)).sum())/float((m|(lab==k)).sum())) for m,k in zip(masks,o)])
INS=4.4/SC*K; out=dict(poly=[W(four).round(3).tolist(),W(C).round(3).tolist()],line=[])
starts=[((236,332),(236,300)),((411,305),(379,277))]; lines=[]
for m,(s,nx) in zip(masks,starts):
    d=cv2.distanceTransform(m,cv2.DIST_L2,5); c=smooth(even(smooth(cont((d>INS).astype(np.uint8)),3),K/SC),1.4)
    i=np.argmin(np.hypot(*(c-np.array(s)*K).T)); c=np.roll(c,-i,0)
    if np.hypot(*(c[25]-np.array(nx)*K))>np.hypot(*(c[-25]-np.array(nx)*K)): c=np.roll(c[::-1],1,0)
    c=np.vstack([c,c[:1]]); lines.append(c); out['line'].append(W(c).round(3).tolist())
# picture: R signed distance, G progress round the letter, B which letter. Covers x,up = centre +-128 units
N=1024; ax=(np.arange(N)+.5)/N*256-128; X,Y=np.meshgrid(ax,-ax); px=(X/SC+260)*K; py=(256-Y/SC)*K; sd=[]; pr=[]
for m,c in zip(masks,lines):
    big=cv2.copyMakeBorder(m,900,900,900,900,cv2.BORDER_CONSTANT); s=(cv2.distanceTransform(big,cv2.DIST_L2,5)-cv2.distanceTransform(1-big,cv2.DIST_L2,5))*SC/K
    sd.append(cv2.remap(s,(px+900).astype(np.float32),(py+900).astype(np.float32),cv2.INTER_LINEAR,borderValue=-99))
    q=c[::3]; best=np.full(X.shape,1e9); idx=np.zeros(X.shape)
    for k,(a,b) in enumerate(q): e=(px-a)**2+(py-b)**2; t=e<best; best[t]=e[t]; idx[t]=k/len(q)
    pr.append(idx)
w=(sd[1]>sd[0]).astype(int); R=np.where(w,sd[1],sd[0]); G=np.where(w,pr[1],pr[0])
cv2.imwrite('logo.png',np.dstack([w*255,np.clip(G*255,0,255),np.clip(127.5+R*4,0,255)]).astype(np.uint8)); json.dump(out,open('logo.json','w')); print([len(l) for l in lines],W(four).min(0),W(C).max(0))
