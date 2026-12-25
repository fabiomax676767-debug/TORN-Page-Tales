import json,numpy as np,soundfile as sf,sys
sys.path.insert(0,'/home/claude/torn-page-tales/studio/stories/das-eis-bricht'); import story
O='/home/claude/build/das-eis-bricht/'; SR=48000; TOTAL=70.81
RAW="""J crack 0.1 2.662 0.1,0.859,1.921 0166527776210002956496621335422110001564267526775300
N hold 2.882 5.49 2.882,3.99 04772365703333454210000003387521497322287777612210000
J said 5.89 7.681 5.89,6.635 332442177289700873557652113876531220
N held 7.861 9.542 7.861 0001123344874445367739928948404420
J under 9.942 12.005 9.942,10.817 025525663301100000555419924774894553244300
N shadow 12.225 13.752 12.225 0145334532568885644341332100000
J eyes 14.052 15.778 14.052,14.712 36427512277001353863246654732322100
N gap 17.278 19.823 17.278,18.912 764356851028516655425537851100000774333321246557310
P radio 22.423 24.878 22.423,23.111,23.878 33433553300000386357655431000243754257577975541210
J papa 25.158 27.84 25.158,25.868,26.868 445177431000001842784646431573220001265155104655323420
N ram 28.19 29.327 28.19 07675356211046766312110
J push 31.227 32.608 31.227 2333333376334735673327772210
N steer 32.888 34.055 32.888 563347711437465286522100
P where 34.505 35.778 34.505 15531547991139862676322100
N see 36.028 38.355 36.028 35352267432764076243210003632232435444653144110
P what 39.255 40.305 39.255 134444467678553445410
P out 41.705 43.668 41.705 2587646642653566219556564444663443345310
J who 44.468 46.182 44.468,45.125 32233564210001222233183337744322410
N nobody 46.732 48.103 46.732 1125523386321212534331212100
J opa 48.653 51.661 48.653 2323544335673524773321001145644444546663544433343243452133320
N stop 52.511 53.826 52.511,53.076 267873100000233997104411000
J help 55.176 57.792 55.176,55.462,56.721 23440037675311106755333566310000147466765347311233100
N eat 58.042 59.199 58.042 013444663423359877443000
J split 59.649 61.882 59.649,60.774 663658762553676431100003553133245575983122330
N vote 62.182 63.81 62.182,62.81 134376662100000073565346483233310"""
SPL={"crack":[1,4],"hold":[2],"said":[3],"under":[1],"eyes":[2],"gap":[6],"radio":[1,4],"papa":[1,5],"see":[5],"who":[1],"opa":[4],"stop":[1],"help":[1,4],"split":[4],"vote":[1]}
r=np.random.default_rng(1); W={k:np.zeros(int(TOTAL*SR)) for k in"JNP"}; lines=[]
for (who,text,_,tag),l in zip(story.P1,RAW.split("\n")):
    k,tg,a,b,m,d=l.split(" "); assert (k,tg)==(who,tag); a,b=float(a),float(b); m=[float(x) for x in m.split(",")]; e=((np.array([int(c) for c in d])+.0)/10)**1.25
    # last moment with sound in each phrase
    ts=a+np.arange(len(e))*.05
    if tag=="see": m=[36.028,37.23]
    if tag=="opa": m=[48.653,49.83]
    ws=text.split(); cut=[0]+list(np.cumsum(SPL.get(tag,[])) if False else SPL.get(tag,[]))+[len(ws)]
    if len(m)!=len(cut)-1: raise SystemExit((tag,m,cut))
    words=[]
    for j in range(len(m)):
        lim=m[j+1] if j+1<len(m) else b; q=[t+.05 for t,v in zip(ts,e) if m[j]-.03<=t<lim-.02 and v>.05]; z=float(min(max(q),b)); s0=m[j]+.025; g=ws[cut[j]:cut[j+1]]; n=[len(w.strip(",.!?:"))+1.2 for w in g]; c=np.concatenate([[0],np.cumsum(n)])/sum(n)
        words+=[[w,float(round(s0+(z-s0)*c[i],3)),float(round(s0+(z-s0)*c[i+1],3))] for i,w in enumerate(g)]
    lines.append(dict(who=who,text=text,start=a,end=b,tag=tag,words=words))
    n=int((b-a)*SR); t=np.arange(n)/SR; f={"J":380,"N":240,"P":140}[who]; x=(((t*f)%1)*2-1)*.6+r.standard_normal(n)*.35; x*=np.interp(t,np.arange(len(e))*.05+.025,e); x*=(.08 if tag in("who","nobody") else .11)/np.sqrt((x**2).mean()); W[who][int(a*SR):int(a*SR)+n]+=x
json.dump(dict(dur=TOTAL,lines=lines),open(O+"v1.json","w"),ensure_ascii=False)
for k in W: sf.write(O+f"v1_{k}.wav",W[k],SR,subtype="FLOAT")
for l in lines: print(l["tag"],l["end"],[(w[0],w[1]) for w in l["words"]])
