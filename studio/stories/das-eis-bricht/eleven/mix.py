# Runs in the ElevenLabs sandbox: voices (v_J, v_N, v_P.wav from cut.py) + in/stem.flac (audio.py with STEM=1, volume 0.7) -> mix.wav. Prints how many dB each line sits above the music (want 6 or more).
import soundfile as sf,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; B,_=sf.read('in/stem.flac'); B=B/.7; N=len(B); r=np.random.default_rng(3)
T=dict(crack=(.1,2.66),hold=(2.88,5.49),said=(5.89,7.68),held=(7.86,9.54),under=(9.94,12),shadow=(12.2,13.75),eyes=(14.05,15.78),gap=(17.28,19.82),radio=(22.42,24.88),papa=(25.16,27.84),ram=(28.19,29.33),push=(31.23,32.6),steer=(32.89,34.05),where=(34.5,35.78),see=(36.03,38.35),what=(39.25,40.3),out=(41.7,43.67),who=(44.47,46.18),nobody=(46.73,48.1),opa=(48.65,51.66),stop=(52.51,53.83),help=(55.18,57.79),eat=(58.04,59.2),split=(59.65,61.88),vote=(62.18,63.81))
W=dict(nobody=1.9,who=1.2,eat=1.3,vote=1.25,crack=1.2,eyes=1.2,stop=1.2,help=1.15); tt=np.arange(N)/SR
def curve(d,w=.06):
    g=np.ones(N)
    for k,v in d.items(): a,q=T[k]; g*=1+(v-1)*np.interp(tt,[a-w,a,q,q+w*2],[0,1,1,0])
    return g
GV=curve(W,.02); B=B*curve(dict(nobody=.66,eat=.72,vote=.75,crack=.75,eyes=.75,stop=.78,help=.8,who=.85,ram=.85,push=.85,papa=.88,hold=.85),.15)[:,None]
def load(k): x,_=sf.read(f'v_{k}.wav'); o=np.zeros(N); n=min(N,len(x)); o[:n]=x[:n]; return o*(1 if k=='P' else GV)
S=lambda o,f,t:butter(o,f,t,fs=SR,output='sos'); bp=lambda x,a,b,o=2:sosfilt(S(o,[a,b],'band'),x); hp=lambda x,f,o=2:sosfilt(S(o,f,'high'),x); lp=lambda x,f,o=2:sosfilt(S(o,f,'low'),x)
ir=r.standard_normal(int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*7.5); ir=bp(ir,250,5200); ir/=np.sqrt((ir**2).sum()); room=lambda x,g:x+g*fftconvolve(x,ir)[:N]
def lev(x): e=np.sqrt(np.maximum(lp(x**2,12),0)+1e-9); return x*np.minimum(1,(.13/np.maximum(e,1e-4)))**.35
gate=lambda x:np.convolve((abs(x)>.003).astype(float),np.ones(5760)/5760,'same').clip(0,1)
V=np.tanh(lev(hp(load('N'),75))*1.15); J=np.tanh(lev(hp(load('J'),110))*1.15); P=load('P'); P=np.tanh(bp(P,420,2700,3)*6)*.42+bp(r.standard_normal(N),600,3500)*.03*(gate(P)>.02)
vo=room(V,.05)*1.38+room(J,.05)*1.42+P*1.45; m=B+vo[:,None]; m=np.tanh(m*1.1)/1.1; m/=abs(m).max()/.92; sf.write('mix.wav',m,SR)
b=B.mean(1); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print(' '.join(f'{k}:{db(vo[int(a*SR):int(q*SR)])-db(b[int(a*SR):int(q*SR)]):.0f}' for k,(a,q) in T.items()))
