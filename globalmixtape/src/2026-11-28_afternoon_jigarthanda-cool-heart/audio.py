import numpy as np, soundfile as sf, json, subprocess
d=json.load(open('voice.json')); SR=48000
st=[];t=0.3
for x in d['durs']: st.append(round(t,3)); t+=x+0.25
T=round(t-0.25+1.7,2); d['starts']=st; d['total']=T
N=int(SR*T); f=lambda m:440*2**((m-69)/12); rng=np.random.default_rng(7)
voc=np.zeros(N)
for i,x in enumerate(st):
    v,sr=sf.read(f'v_{i}.wav'); v=v.mean(1) if v.ndim>1 else v
    v=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)
    s=int(x*SR); n=min(len(v),N-s); assert n==len(v),f'cut {i}'; voc[s:s+n]+=v
# per-frame mouth envelope
fr=int(T*30); env=[]
for k in range(fr):
    seg=voc[int(k/30*SR):int((k+1)/30*SR)]; env.append(float(np.sqrt(np.mean(seg**2))) if len(seg) else 0)
m=max(env); d['env']=[round(min(1,e/m*1.6),2) for e in env]
json.dump(d,open('voice.json','w'))
# lo-fi: 84 bpm, Fmaj7-Em7-Dm7-Cmaj7 rhodes-ish, vinyl crackle
bpm=84; b=60/bpm; mus=np.zeros(N)
ch=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]]
i=0
while i*4*b<T:
    s=int(i*4*b*SR); L=min(int(4*b*SR),N-s); tt=np.arange(L)/SR
    for mm in ch[i%4]:
        mus[s:s+L]+=0.04*(np.sin(2*np.pi*f(mm)*tt)+0.3*np.sin(4*np.pi*f(mm)*tt))*np.exp(-tt*0.6)*(1+0.1*np.sin(2*np.pi*4*tt))
    bs=f(ch[i%4][0]-12); mus[s:s+L]+=0.08*np.sin(2*np.pi*bs*tt)*np.exp(-tt*1.2)
    i+=1
k=0
while k*b<T:
    s=int(k*b*SR)
    if k%2==0:
        L=min(int(.3*SR),N-s); tt=np.arange(L)/SR; mus[s:s+L]+=0.45*np.sin(2*np.pi*(45+70*np.exp(-tt*25))*tt)*np.exp(-tt*9)
    else:
        L=min(int(.2*SR),N-s); mus[s:s+L]+=0.18*rng.standard_normal(L)*np.exp(-np.arange(L)/SR*25)
    h=int((k+.5)*b*SR)
    if h+1500<N: mus[h:h+1500]+=0.04*rng.standard_normal(1500)*np.exp(-np.arange(1500)/250)
    k+=1
crack=(rng.random(N)<0.0006)*rng.standard_normal(N)*0.25
mus+=np.convolve(crack,np.ones(6)/6,'same')
# ambience: street crowd hum (low-pass noise) + clink/ice
n=rng.standard_normal(N); hum=np.convolve(n,np.ones(300)/300,'same')*0.9
sfx=np.zeros(N)
def whoosh(at,dur=0.4,g=0.28):
    L=int(dur*SR); n=rng.standard_normal(L); w=np.convolve(n,np.ones(10)/10,'same')-np.convolve(n,np.ones(70)/70,'same')
    s=max(0,int(at*SR)-L//2); seg=(w*np.sin(np.pi*np.arange(L)/L)**2*g)[:N-s]; sfx[s:s+len(seg)]+=seg
def clink(at,fr=2600,g=0.15):
    s=int(at*SR); L=min(int(.6*SR),N-s); tt=np.arange(L)/SR
    sfx[s:s+L]+=g*(np.sin(2*np.pi*fr*tt)+.6*np.sin(2*np.pi*fr*2.76*tt))*np.exp(-tt*9)
def pop(at,g=0.3):
    s=int(at*SR); L=int(.08*SR); tt=np.arange(L)/SR; sfx[s:s+L]+=g*np.sin(2*np.pi*(900-600*tt/0.08)*tt)*np.exp(-tt*40)
for x in st[1:]: whoosh(x-0.15)
pop(0.35); pop(st[2]+0.4); clink(st[3]+0.5); clink(st[3]+1.6,3100); clink(st[3]+2.9,2300)
pop(st[4]+1.0,.35); clink(st[5]+0.3,2800,.2); pop(st[6]+0.3,.4); pop(st[6]+1.2,.3)
act=np.convolve((np.abs(voc)>0.01).astype(float),np.ones(int(.15*SR))/int(.15*SR),'same')
duck=np.convolve(np.where(act>0.02,0.22,0.6),np.ones(2400)/2400,'same')
mix=voc/np.max(np.abs(voc))*0.9+mus*duck*0.75+hum*0.05+sfx*0.8
mix[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))
sf.write('mix_pre.wav',np.clip(mix,-1,1),SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','audio.wav'],check=True)
print(st,T)
