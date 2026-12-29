import sherpa_onnx as s,numpy as np,time,wave,sys
sys.path.insert(0,'/home/claude/kpa/tools')
S='/tmp/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';K='/tmp/kokoro-multi-lang-v1_0/'
def cfg(**k):
    return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(num_threads=1,**k)))
su=cfg(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=S+'duration_predictor.int8.onnx',text_encoder=S+'text_encoder.int8.onnx',vector_estimator=S+'vector_estimator.int8.onnx',vocoder=S+'vocoder.int8.onnx',tts_json=S+'tts.json',unicode_indexer=S+'unicode_indexer.bin',voice_style=S+'voice.bin'))
ko=None

T=["Coucou ! Moi, c'est Soline ! J'adore chanter au soleil !","Peux-tu trouver la lettre ème ?","Mmm, comme mouton. Écoute bien !","Oh ! Un petit renard étoilé ! Il s'appelle Filou, et il veut être ton ami !","Presque ! On essaie encore ensemble ?","Bravo ! Tu as gagné une nouvelle tenue !"]
d='/tmp/sherpa-onnx-whisper-small/small-'
asr=s.OfflineRecognizer.from_whisper(d+'encoder.int8.onnx',d+'decoder.int8.onnx',d+'tokens.txt',language='fr',num_threads=1)
def ecoute(a,sr):
    t=asr.create_stream();t.accept_waveform(sr,np.concatenate([np.zeros(sr//5),a,np.zeros(sr//5)]).astype('f'));asr.decode_stream(t);return t.result.text.strip()
def gen(m,t,sid,sp,st=10):
    g=s.GenerationConfig();g.sid=sid;g.speed=sp;g.num_steps=st
    if m is su:g.extra={'lang':'fr'}
    r=m.generate(t,g);return np.array(r.samples),r.sample_rate
def f0(a,sr):
    o=[]
    for i in range(0,len(a)-2048,2048):
        x=a[i:i+2048]
        if np.abs(x).max()<.05:continue
        c=np.correlate(x,x,'full')[2047:];lo=sr//420;hi=sr//75;j=lo+c[lo:hi].argmax()
        if c[j]>.5*c[0]:o.append(sr/j)
    return round(np.median(o)) if o else 0
if __name__=='__main__':
    def ecrit(n,m,sid,sp):
        out=[];tx=[]
        for t in T:
            a,sr=gen(m,t,sid,sp);tx.append(ecoute(a,sr));a=a*(.1/np.sqrt((a**2).mean()));out+=[a,np.zeros(int(sr*.45))]
        a=np.concatenate(out);w=wave.open(f'/tmp/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close();print(n,'F0',f0(a,sr),tx,flush=True)
    ecrit('voix-A',su,0,.95);ecrit('voix-B',su,1,.95);ecrit('voix-C',su,3,.95)
    try: ecrit('voix-D',ko,30,.9)
    except Exception as e: print('kokoro',e)
