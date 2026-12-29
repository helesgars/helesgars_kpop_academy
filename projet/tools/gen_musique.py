# Musiques et bruitages 100 % originaux, synthétisés ici.
import numpy as np, wave, subprocess, os
SR=44100; rng=np.random.default_rng(7); O='/tmp/mus'; os.makedirs(O,exist_ok=True)
f=lambda m:440*2**((m-69)/12)
def env(n,a,d,s,r):
    e=np.full(n,s,float); A=min(int(a*SR),n); D=min(int(d*SR),n-A); R=min(int(r*SR),n)
    e[:A]=np.linspace(0,1,A); e[A:A+D]=np.linspace(1,s,D); e[-R:]*=np.linspace(1,0,R); return e
def lp(x,fc):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/fc)**4)**.5,len(x))
def hp(x,fc):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*(q/fc)**2/(1+(q/fc)**4)**.5,len(x))
def saw(fr,n,det=0):
    t=np.arange(n)/SR; return sum(((t*fr*(1+d)+rng.random())%1*2-1) for d in(-det,0,det))/3
def pad(ms,L,fc=2600): n=int(L*SR); return lp(sum(saw(f(m),n,.006) for m in ms),fc)*env(n,.04,.2,.8,.12)*.16
def pluck(m,L,b=5): n=int(L*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(b+k*3))/k for k in(1,2,3,4))*env(n,.003,.01,1,.02)*.3
def lead(m,L):
    n=int(L*SR);t=np.arange(n)/SR;vib=1+.004*np.sin(2*np.pi*5.5*t)*np.clip(t*4-.6,0,1);ph=2*np.pi*np.cumsum(f(m)*vib)/SR
    return (np.sin(ph)+.45*np.sin(2*ph)+.22*np.sin(3*ph)+.1*np.sin(5*ph))*env(n,.015,.1,.7,.06)*.24
def bass(m,L): n=int(L*SR);t=np.arange(n)/SR;return np.tanh(1.8*(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)))*env(n,.005,.1,.75,.03)*.36
def kick(): t=np.arange(int(.28*SR))/SR;return np.sin(2*np.pi*(48*t+ (150-48)/28*(1-np.exp(-28*t))))*np.exp(-t*13)*.85
def clap(): n=int(.2*SR);t=np.arange(n)/SR;return hp(lp(rng.normal(size=n),7000),900)*(np.exp(-t*24)+.6*np.exp(-((t-.012)*600)**2))*.32
def hat(o=0): n=int((.18 if o else .05)*SR);t=np.arange(n)/SR;return hp(rng.normal(size=n),7500)*np.exp(-t*(20 if o else 75))*.13
def bell(m,L=1.2): n=int(L*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.5*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*8)+.3*np.sin(2*np.pi*f(m)*4*t)*np.exp(-t*12))*.25
def track(name,bpm,chords,mel,style,bars=16,rms=.13):
    b=60/bpm; N=int(bars*4*b*SR); L_=np.zeros((2,N+SR*3))
    def put(x,beat,pan=0,g=1):
        i=int(beat*b*SR); L_[0,i:i+len(x)]+=x*g*(1-max(0,pan)); L_[1,i:i+len(x)]+=x*g*(1+min(0,pan))
    drums=np.zeros(N+SR*3)
    for bar in range(bars):
        ch,rt=chords[bar%len(chords)]; B=bar*4; full=style!='calme'; hi=style=='concert'; lift=bar%16>=8
        put(pad(ch,4*b,1500 if not full else 3000 if lift else 2200),B,0,.8)
        put(pad([c+12 for c in ch],4*b,3500),B,.4,.3 if full else .12)
        ar=[ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+24,ch[2]+12,ch[1]+12]
        for k in range(8 if not hi else 16):
            st=.5 if not hi else .25; put(pluck(ar[k%6],.5),B+k*st,(-1)**k*.5,.42 if not full else .34)
        if full:
            for p,l in ([(0,.7),(.75,.7),(1.5,.4),(2,.7),(2.75,.7),(3.5,.4)] if hi else [(0,1.2),(1.5,.4),(2,1.2),(3.5,.4)]): put(bass(rt,l*b),B+p,0,.8)
            for p in ([0,1,2,3] if hi or lift else [0,2,2.5]): put(kick(),B+p,0,.8); 
            for p in (1,3): put(clap(),B+p,0,.9)
            for k in range(8): put(hat(k%2 and hi),B+k*.5,.3,.8)
            if bar%8==7:
                for k in range(6): put(clap(),B+2.5+k*.25,0,.3+.1*k)
        else: put(bass(rt,3.5*b),B,0,.45)
    for beat,m,l in mel: 
        if style=='calme': put(bell(m,1.6),beat,.2,.55)
        else: put(lead(m,l*b*.94),beat,0,.8); put(lead(m,l*b*.94),beat+.75,.6,.16); put(bell(m+12,.6),beat,-.4,.18)
    # réverbération légère
    ir=rng.normal(size=(2,int(.9*SR)))*np.exp(-np.arange(int(.9*SR))/SR*6.5); n=L_.shape[1]+ir.shape[1]
    wet=np.fft.irfft(np.fft.rfft(L_,n)*np.fft.rfft(ir,n),n)[:,:L_.shape[1]]; x=L_+wet*.018
    y=x[:,:N].copy(); y[:,:x.shape[1]-N]+=x[:,N:]           # boucle parfaite
    y*=rms/np.sqrt((y**2).mean()); y=np.tanh(y*1.15)/1.15
    e=int(.1*SR); y=np.concatenate([y,y[:,:e]],1)
    save(f'{O}/{name}.wav',y); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{O}/{name}.wav','-b:a','96k','-ar','44100',f'../game/audio/{name}.mp3'],check=True)
    print(name,N/SR)
    return N/SR
def save(p,y):
    y=np.atleast_2d(y)
    with wave.open(p,'wb') as w: w.setnchannels(len(y));w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y.T,-1,1)*32000).astype('<i2').tobytes())
def mel(txt,off=0,tr=0):
    o=[];t=off
    for tok in txt.split():
        m,l=tok.split(':');l=float(l)
        if m!='-':o.append((t,int(m)+tr,l))
        t+=l
    return o
C=lambda r,q:[r,r+q,r+7]
if __name__=='__main__':
    dur={}
    # accueil : ré majeur, pétillant
    c1=[(C(55,4),31),(C(57,4),33),(C(54,3),30),(C(59,3),35),(C(55,4),31),(C(57,4),33),(C(50,4),38),(C(50,4),38)]
    m1="74:.5 76:.5 78:1 81:.5 78:.5 76:1 76:.5 78:.5 73:1 76:1.5 -:.5 73:.5 76:.5 78:1 76:.5 73:.5 71:1 74:.5 73:.5 71:1 -:2 "
    m1b="71:.5 74:.5 79:1 78:.5 76:.5 74:1 76:.5 76:.5 81:1 79:.5 78:.5 76:1 78:1.5 76:.5 74:2 -:1 74:.5 76:.5 78:1 81:1 "
    dur['accueil']=track('accueil',118,c1,mel(m1+m1b)+mel(m1+m1b,32),'pop')
    # ville : fa majeur, sautillant
    c2=[(C(53,4),29),(C(60,4),36),(C(57,3),33),(C(58,4),34)]
    m2="77:.75 79:.75 81:.5 84:1 81:1 79:.75 76:.75 79:.5 72:2 76:.75 77:.75 76:.5 72:1 69:1 74:.75 77:.75 74:.5 -:2 "
    m2b="81:.5 81:.5 84:1 86:.5 84:.5 81:1 79:.5 79:.5 84:1 79:2 81:.5 84:.5 81:1 76:.5 77:.5 76:1 77:1.5 74:.5 77:2 "
    dur['ville']=track('ville',104,c2,mel(m2+m2b)+mel(m2+m2b,32),'pop',16,.11)
    # calme : fond des exercices, sans mélodie envahissante
    c3=[(C(60,4),36),(C(57,3),33),(C(53,4),41),(C(55,4),31)]
    dur['calme']=track('calme',84,c3,mel("84:2 -:2 81:2 -:2 77:1 81:1 -:2 79:2 -:2 88:2 -:2 84:2 -:2 81:1 77:1 -:2 79:4"),'calme',8,.07)
    # concerts
    c4=[(C(57,3),33),(C(53,4),29),(C(60,4),36),(C(55,4),31)]
    m4="81:.5 81:.25 84:.75 81:.5 79:.5 76:.5 -:1 77:.5 77:.25 81:.75 77:.5 76:.5 72:.5 -:1 79:.5 79:.25 84:.75 79:.5 76:.5 79:.5 -:1 83:.5 83:.25 86:.75 83:.5 79:1 -:1 "
    m4b="88:1 86:.5 84:1 81:.5 84:1 84:1 81:.5 79:1 77:.5 81:1 79:.5 84:.5 88:1 86:.5 84:.5 79:1 83:1 86:1 83:.5 86:.5 -:1 "
    dur['concert1']=track('concert1',126,c4,mel(m4+m4)+mel(m4b+m4b,32),'concert',16,.15)
    c5=[(C(58,4),34),(C(60,4),36),(C(55,3),31),(C(62,3),38)]
    m5="82:1 81:.5 79:.5 77:1 74:1 79:1 77:.5 76:.5 72:2 74:.5 77:.5 79:1 82:.5 79:.5 77:1 77:.5 74:.5 77:1 81:2 "
    m5b="86:.75 84:.75 82:.5 86:2 84:.75 82:.75 79:.5 84:2 82:.5 82:.5 79:.5 82:.5 86:1 82:1 81:1.5 77:.5 74:2 "
    dur['concert2']=track('concert2',132,c5,mel(m5+m5b)+mel(m5+m5b,32),'concert',16,.15)
    dur['concert3']=track('concert3',112,c1,mel(m1b+m1,0,5-5)+mel(m1b+m1,32),'concert',16,.14)
    # ---- bruitages
    def mix(L,*p):
        y=np.zeros(int(L*SR))
        for x,t,g in p: i=int(t*SR); x=x[:len(y)-i]; y[i:i+len(x)]+=x*g
        n=int(.03*SR); y[-n:]*=np.linspace(1,0,n); return y
    def sweep(a,b_,L,g=.3): t=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*np.cumsum(a*(b_/a)**(t/L))/SR)*np.sin(np.pi*t/L)**.6*g
    def souffle(L,fc): n=int(L*SR); return hp(lp(rng.normal(size=n),fc),400)*np.sin(np.pi*np.arange(n)/n)**2*.5
    def foule(L):
        y=np.zeros(int(L*SR)); 
        for k in range(int(L*260)): c=clap()[:int(.05*SR)]*rng.uniform(.1,.5); i=rng.integers(0,len(y)-len(c)); y[i:i+len(c)]+=c
        n=len(y); e=np.minimum(1,np.minimum(np.arange(n)/SR/.3,(n-np.arange(n))/SR/1.2)); w=sum(sweep(rng.uniform(500,800),rng.uniform(900,1500),L*.6,.03) for _ in range(5)); y[int(.1*n):int(.1*n)+len(w)]+=w; return y*e*1.2
    X={'fx_pop':mix(.18,(sweep(420,980,.12,.6),0,1)),
     'fx_touche':mix(.25,(pluck(84,.25,14),0,.8)),
     'fx_bien':mix(1.1,(bell(79),0,.8),(bell(84),.09,.8),(bell(88),.18,.9)),
     'fx_doux':mix(.4,(sweep(420,330,.28,.28),0,1)),
     'fx_magie':mix(1.6,*[(bell(m,.8),.05*i,.45) for i,m in enumerate([72,76,79,84,88,91,96,100])]),
     'fx_cristal':mix(.8,(bell(96,.7),0,.6),(bell(91,.7),.05,.5)),
     'fx_coffre':mix(2.2,(souffle(.7,2500),0,.7),*[(bell(m,1),.45+.07*i,.5) for i,m in enumerate([67,72,76,79,84,88])],(pad([72,76,79,84],1.2,5000),.8,1.2)),
     'fx_fanfare':mix(2.4,*[(lead(m,l),t,.8) for m,l,t in[(72,.16,0),(72,.16,.18),(79,.3,.36),(76,.16,.68),(79,.9,.86),(84,.9,.86),(76,.9,.86)]],*[(bell(m,.8),.9+.08*i,.4) for i,m in enumerate([84,88,91,96])]),
     'fx_whoosh':mix(.6,(souffle(.55,3500),0,.9)),
     'fx_transfo':mix(2.2,(sweep(260,1900,1.2,.22),0,1),*[(bell(m,.8),.1*i,.35) for i,m in enumerate([72,74,76,79,81,84,86,88,91,93,96])]),
     'fx_applau':foule(4.5),
     'fx_feu':mix(1.2,(sweep(300,1500,.4,.2),0,1),(souffle(.6,6000),.36,1.0),(bell(98,.7),.42,.35)),
     'fx_carte':mix(.2,(souffle(.12,5000),0,.6),(pluck(79,.15,18),.03,.4)),
     'fx_glisse':mix(.3,(pluck(76,.3,10),0,.6),(pluck(83,.25,12),.07,.6))}
    for k,y in X.items(): save(f'/tmp/clips/{k}.wav',np.clip(y,-.95,.95))
    open('../game/js/musique-index.js','w').write('// généré par tools/gen_musique.py\nwindow.KPA=window.KPA||{};KPA.DUREES='+__import__('json').dumps({k:round(v,5) for k,v in dur.items()})+';\n')
