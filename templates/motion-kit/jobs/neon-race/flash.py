import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,96,54,3).astype(float)
    d=np.minimum(abs(a[1:-1]-a[:-2]),abs(a[1:-1]-a[2:])).max(-1); e=(abs(a[2:]-a[:-2]).max(-1)<40)&(d>90); q=e.mean((1,2))
    print(f.split('/')[-1],len(a),'frames; worst one-frame pops:',[(round((i+1)/24,3),round(q[i]*100,1)) for i in np.argsort(-q)[:5]])
