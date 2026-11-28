import numpy as np, soundfile as sf, json, subprocess
d=json.load(open('voice.json')); SR=48000; T=d['total']; N=int(SR*T)
f=lambda m:440*2**((m-69)/12)
rng=np.random.default_rng(3)
mus=np.zeros(N)
# synth pad: Am - F - C - G, 2s each
chords=[[57,60,64],[53,57,60],[48,55,60],[55,59,62]]
for i,c in enumerate(chords*4):
    s=int(i*2*SR)
    if s>=N: break
    e=min(N,s+int(2.2*SR)); tt=np.arange(e-s)/SR
    for m in c:
        for det in (-0.1,0.1):
            mus[s:e]+=0.05*np.sin(2*np.pi*f(m+det)*tt)*np.minimum(tt/0.3,1)*np.clip((2.2-tt)/0.3,0,1)
# beat at 120 bpm
for k in np.arange(0,T,0.5):
    s=int(k*SR); tt=np.arange(min(int(.25*SR),N-s))/SR
    mus[s:s+len(tt)]+=0.5*np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)*np.exp(-tt*12)
    h=int((k+0.25)*SR)
    if h+2400<N: mus[h:h+2400]+=0.06*rng.standard_normal(2400)*np.exp(-np.arange(2400)/400)
# sparkle arpeggio
for k in np.arange(0,T,0.25):
    s=int(k*SR); L=int(.2*SR)
    if s+L>N: break
    tt=np.arange(L)/SR; m=[76,79,81,84][int(round(k*4))%4]
    mus[s:s+L]+=0.025*np.sin(2*np.pi*f(m)*tt)*np.exp(-tt*18)
sfx=np.zeros(N)
def whoosh(at,dur=0.45,g=0.3):
    L=int(dur*SR); n=rng.standard_normal(L)
    w=np.convolve(n,np.ones(12)/12,'same')-np.convolve(n,np.ones(80)/80,'same')
    e=np.sin(np.pi*np.arange(L)/L)**2
    s2=max(0,int(at*SR)-L//2); seg=(w*e*g)[:N-s2]; sfx[s2:s2+len(seg)]+=seg
def ping(at,fr=1760,g=0.18):
    s=int(at*SR); tt=np.arange(min(int(.5*SR),N-s))/SR
    sfx[s:s+len(tt)]+=g*(np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*1.5*tt))*np.exp(-tt*8)
st=d['starts']
for x in st[1:]: whoosh(x-0.2)
ping(st[0]+1.95,1320); ping(st[2]+3.0,1568); ping(st[3]+3.0,1175); ping(st[4]+3.4,1760); ping(st[6]+2.4,2093,.22)
s=int((st[6]-1.2)*SR); L=int(1.2*SR); tt=np.arange(L)/SR
sfx[s:s+L]+=0.12*np.sin(2*np.pi*(300+900*tt/1.2)*tt)*(tt/1.2)
voc=np.zeros(N)
for i,x in enumerate(st):
    v,sr=sf.read(f'v_{i}.wav')
    if v.ndim>1: v=v.mean(1)
    v=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)
    s=int(x*SR); n=min(len(v),N-s); voc[s:s+n]+=v[:n]
    assert n==len(v), f'line {i} cut'
act=np.convolve((np.abs(voc)>0.01).astype(float),np.ones(int(.15*SR))/int(.15*SR),'same')
duck=np.convolve(np.where(act>0.02,0.22,0.6),np.ones(2400)/2400,'same')
mix=voc/np.max(np.abs(voc))*0.9+mus*duck*0.7+sfx*0.8
mix[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))
sf.write('mix_pre.wav',np.clip(mix,-1,1),SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','audio.wav'],check=True)
print('ok')
