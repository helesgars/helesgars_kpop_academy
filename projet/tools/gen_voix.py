"""Voix des héroïnes (Supertonic 3) : python3 gen_voix.py PART NBPART. Reprend où il s'est arrêté.
Chaque prise est relue par reconnaissance vocale ; jusqu'à 5 prises, la meilleure est gardée. Rapport : /tmp/voix3/*.txt"""
import sys,os,re,json,time,unicodedata,difflib,wave
sys.path.insert(0,'/tmp')
import numpy as np,modele_voix as v
from voix_textes import L,NOM
VOIX={'soline':(1,.95),'naia':(0,.95),'luna':(3,.95)}   # numéro de voix, vitesse
SR=24000;O='/tmp/voix3'
net=lambda s:re.sub(r'[^a-z0-9]+','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
VAR={n:{net(n),c.lower()} for c,n in NOM.items()}
def score(t,e,k):
    x=k.split('_')[-1];e=net(e);c=[net(t)]
    if len(x)==1 and x in NOM: c.append(net(re.sub(r'(?<!\w)'+re.escape(NOM[x])+r'(?!\w)',x,t)))
    c=[q for q in c]+[q.replace('kapop','kpop') for q in c]
    return max(difflib.SequenceMatcher(None,q,e).ratio() for q in c)
def propre(a,sr):
    n=int(len(a)*SR/sr);X=np.fft.rfft(a);a=np.fft.irfft(X[:n//2+1],n)*n/len(a)
    w=240;r=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a)-w,w)]);k=np.where(r>.035*r.max())[0];a=a[max(0,k[0]*w-700):min(len(a),(k[-1]+1)*w+2400)].copy()
    f=300;a[:f]*=np.linspace(0,1,f);a[-1200:]*=np.linspace(1,0,1200);a*=.105/np.sqrt((a[np.abs(a)>.01*np.abs(a).max()]**2).mean());return np.tanh(a*1.1)/1.1
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);J=[(h,k) for k in L for h in VOIX][i::n];t0=time.time()
    for h,k in J:
        d=f'{O}/{h}';os.makedirs(d,exist_ok=True);p=f'{d}/{k}'
        if os.path.exists(p+'.txt'):continue
        sid,sp=VOIX[h];sp-=.07 if k[:4] in('nom_','mot_') else 0;best=(-1,)
        for e in range(7):
            a,sr=v.gen(v.su,L[k],sid,sp-.03*(e%3));t=v.ecoute(a,sr);s=score(L[k],t,k)
            if s>best[0]:best=(s,a,sr,t)
            if s>.93:break
        y=propre(best[1],best[2])
        with wave.open(p+'.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32000).astype('<i2').tobytes())
        open(p+'.txt','w').write(json.dumps([round(best[0],2),L[k],best[3]],ensure_ascii=False))
    print('fini',i)
