# Génère game/audio/voix.mp3 (clips MP3 concaténés) + game/js/voix-index.js
import numpy as np, warnings, subprocess, json, os, sys, glob, re
warnings.filterwarnings('ignore')
from phon_test import v,SR,syn
from piper_tts import SynthesisConfig
from voix_textes import L
np.random.seed(3)
OUT='/tmp/clips'; os.makedirs(OUT,exist_ok=True)
def trim(a,th=.012,pre=.03,post=.09):
    w=220; r=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a)-w,w)]); k=np.where(r>th)[0]
    s=max(0,k[0]*w-int(pre*SR)); e=min(len(a),(k[-1]+1)*w+int(post*SR)); a=a[s:e].copy()
    f=int(.012*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); return a
def norm(a,t=.105):
    r=np.sqrt((a[np.abs(a)>.01]**2).mean()); a=a*(t/r); return np.tanh(a*1.1)/1.1
def tts(t,ls=1.17):
    out=[]
    for ph in v.phonemize(t):
        out.append(np.concatenate([trim(syn(''.join(ph),ls,.7)),np.zeros(int(.12*SR))]))
    return norm(np.concatenate(out))
def frames(a,w=330):
    n=len(a)//w; F=[]
    for i in range(n):
        s=a[i*w:i*w+w*2]; 
        if len(s)<w*2: s=np.pad(s,(0,w*2-len(s)))
        f=np.abs(np.fft.rfft(s*np.hanning(len(s)))); fr=np.fft.rfftfreq(len(s),1/SR); F.append((np.sqrt((s**2).mean()),(f*fr).sum()/(f.sum()+1e-9)))
    return np.array(F),w
def tenu(ph,mode,dur=.95):
    """son continu : partie stable de la consonne entre deux voyelles, prolongée sans 'euh'"""
    best=None
    for t in range(8):
        a=syn(f"ˈa{ph}ː{ph}ˈa.",2.0,.3); F,w=frames(a); on=np.where(F[:,0]>.03)[0]; i0,i1=on[0],on[-1]
        mid=np.arange(i0+4,i1-4); 
        sc={'fric':F[:,1],'nas':-F[:,1]-F[:,0]*3000,'r':-F[:,0]*1000+F[:,1]*.05}[mode]
        L_=7; c=[(sc[i:i+L_].mean()-sc[i:i+L_].std(),i) for i in mid if i+L_<i1]
        s,i=max(c)
        if best is None or s>best[0]: best=(s,a[i*w:(i+L_)*w])
    g=best[1]; N=int(dur*SR); y=np.zeros(N+len(g)*2); W=np.hanning(len(g)); h=len(g)//2; p=0; k=0
    if mode=='fric':
        while p<N: y[p:p+len(g)]+= (g if k%2==0 else g[::-1])*W; p+=h;k+=1
    else:
        # alignement de phase pour les sons voisés
        core=g; y[:len(g)]=g; p=len(g); x=int(.018*SR)
        while p<N:
            tail=y[p-x:p]; cc=[np.dot(tail,core[j:j+x])/(np.linalg.norm(core[j:j+x])+1e-9) for j in range(0,len(core)//3)]; j=int(np.argmax(cc)); seg=core[j:]
            r=np.linspace(0,1,x); y[p-x:p]=tail*(1-r)+seg[:x]*r; y[p:p+len(seg)-x]=seg[x:]; p+=len(seg)-x
    y=y[:N]; f=int(.09*SR); y[:f]*=np.linspace(0,1,f)**1; y[-2*f:]*=np.linspace(1,0,2*f)
    return norm(y,.085)
def bref(ph,voiced):
    """son bref : la seule explosion finale de la consonne (comme à la fin de « sac »), sans voyelle"""
    for t in range(25):
        try:
            a=syn(f"sˈa{ph}.",1.25,.3+.03*t); F,w=frames(a); R=F[:,0]; pk=int(np.argmax(R)); lim=.055 if voiced else .012
            q=next(i for i in range(pk,len(F)) if R[i]<lim)
            b=next(i for i in range(q+2,len(F)-6) if R[i]>max(.004,R[q:i].min()*1.6) and F[i,1]>700)
        except (StopIteration,ValueError): continue
        s=q if voiced else max(q,b-1); y=a[s*w:(b+(4 if voiced else 5))*w].copy()
        f=int(.045*SR); y[-f:]*=np.linspace(1,0,f)**1.5; y[:60]*=np.linspace(0,1,60)
        y=y*(.35/np.abs(y).max()); one=np.concatenate([y,np.zeros(int(.33*SR))]); return np.concatenate([one,one])
    raise RuntimeError(ph)
clips={}
if __name__=='__main__':
    for k,t in L.items(): clips[k]=tts(t.replace('Kapop','kâ pop').replace('mémory','mémori'), 1.3 if k[:4]in('nom_','mot_') else 1.15)
    for ph,m,c in [('m','nas','M'),('n','nas','N'),('l','nas','L'),('s','fric','S'),('f','fric','F'),('ʒ','fric','J'),('z','fric','Z'),('v','fric','V'),('ʁ','r','R')]: clips['son_'+c]=tenu(ph,m)
    for ph,c,vd in [('p','P',0),('t','T',0),('k','C',0),('b','B',1),('d','D',1),('ɡ','G',1)]: clips['son_'+c]=bref(ph,vd)
    clips['son_K']=clips['son_C']; clips['son_Q']=clips['son_C']
    for ph,c in [('ˈaː','A'),('ˈiː','I'),('ˈoː','O'),('ˈyː','U'),('ˈøː','E')]: clips['son_'+c]=norm(trim(syn(ph+'.',2.2,.3)))
    import wave
    for k,a in clips.items():
        with wave.open(f'{OUT}/{k}.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes())
    print(len(clips),'clips',sum(len(a) for a in clips.values())/SR,'s')
