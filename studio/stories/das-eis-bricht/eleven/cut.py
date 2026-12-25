# Runs in the ElevenLabs sandbox: cuts one take per role into lines, fits the tempo, places them, and prints start, end, phrase starts and a loudness curve (20 digits per second) for placeholders.py.
import soundfile as sf,numpy as np,subprocess
SR=48000; X={k:sf.read(k+'.wav')[0] for k in 'JNP'}
# who, tag, pause after, tempo, [phrase start, end in the take]
S=[('J','crack',.22,1.12,[(.14,.76),(.98,1.94),(2.15,2.92)]),('N','hold',.40,1.12,[(.13,1.18),(1.31,2.93)]),('J','said',.18,1.10,[(4.35,5.02),(5.11,6.20)]),('N','held',.40,1.10,[(4.30,6.09)]),('J','under',.22,1.12,[(7.55,8.30),(8.47,9.74)]),('N','shadow',.30,1.10,[(7.53,9.15)]),('J','eyes',1.5,1.06,[(10.98,11.54),(11.62,12.69)]),('N','gap',2.6,1.12,[(10.35,12.01),(12.12,13.08)]),('P','radio',.28,1.12,[(.09,.63),(1.12,1.75),(2.24,3.30)]),('J','papa',.35,1.10,[(13.92,14.53),(14.64,15.59),(15.68,16.69)]),('N','ram',1.9,1.10,[(14.32,15.51)]),('J','push',.28,1.10,[(17.94,19.40)]),('N','steer',.45,1.08,[(16.64,17.84)]),('P','where',.25,1.10,[(4.78,6.12)]),('N','see',.9,1.10,[(19.05,21.55)]),('P','what',1.4,1.0,[(7.51,8.50)]),('P','out',.8,1.08,[(9.74,11.80)]),('J','who',.55,1.05,[(20.53,20.99),(21.60,22.65)]),('N','nobody',.55,1.08,[(22.46,23.88)]),('J','opa',.85,1.15,[(23.95,27.35)]),('N','stop',1.35,1.08,[(24.86,25.30),(25.41,26.16)]),('J','help',.25,1.12,[(28.54,28.71),(28.80,30.02),(30.15,31.29)]),('N','eat',.45,1.08,[(26.87,28.06)]),('J','split',.30,1.12,[(32.50,33.53),(33.81,34.99)]),('N','vote',7.0,1.05,[(29.03,29.51),(29.63,30.62)])]
t=.10; T=[]; n=int(80*SR); O={k:np.zeros(n) for k in 'JNP'}
for k,tag,p,sp,sg in S:
    x=X[k]; y=[]; m=[]; L=0
    for j,(a,b) in enumerate(sg):
        if j: g=min(.17,sg[j][0]-sg[j-1][1]); y.append(np.zeros(int(g*SR))); L+=int(g*SR)
        z=x[int((a-.025)*SR):int((b+.035)*SR)].copy(); f=int(.012*SR); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); m.append(L/SR); y.append(z); L+=len(z)
    y=np.concatenate(y); sf.write('a.wav',y,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','a.wav','-af',f'rubberband=tempo={sp}:formant=preserved','-ar',str(SR),'b.wav'],check=True); z,_=sf.read('b.wav'); want=int(len(y)/sp); z=np.pad(z,(0,max(0,want-len(z))))[:want]
    z=z/np.sqrt((z**2).mean())*(.08 if tag in('who','nobody') else .11); a=int(t*SR); O[k][a:a+len(z)]+=z; d=len(z)/SR
    h=SR//20; e=np.array([abs(z[q:q+h]).max() for q in range(0,len(z),h)]); T.append((k,tag,round(t,3),round(t+d,3),[round(t+q/sp,3) for q in m],e)); t+=d+p
mx={k:max(q[5].max() for q in T if q[0]==k) for k in 'JNP'}
for k,tag,a,b,m,e in T: print(k,tag,a,b,','.join(map(str,m)),''.join(str(min(9,int((v/mx[k])**.8*9.99))) for v in e))
print('TOTAL',round(t,3)); N=int(t*SR)
for k in O: sf.write(f'v_{k}.wav',O[k][:N],SR,subtype='FLOAT')
