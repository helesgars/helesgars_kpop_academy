import numpy as np, warnings; warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
import glob,wave
v=PiperVoice.load(glob.glob('/tmp/voice/*/*.onnx')[0])
SR=22050
def syn(ph,ls=1.0,nw=.8):
    ids=v.phonemes_to_ids(list(ph))
    a=v.phoneme_ids_to_audio(ids,SynthesisConfig(length_scale=ls,noise_scale=.4,noise_w_scale=nw))
    a=a[0] if isinstance(a,tuple) else a
    return np.asarray(a).squeeze()
def desc(a,w=int(.03*SR)):
    o=[]
    for i in range(0,len(a)-w,w):
        s=a[i:i+w]; r=np.sqrt((s**2).mean()); f=np.abs(np.fft.rfft(s*np.hanning(w))); c=(f*np.fft.rfftfreq(w,1/SR)).sum()/(f.sum()+1e-9)
        o.append(f"{int(r*1000)}:{int(c/100)}")
    return ' '.join(o)
if __name__=='__main__':
    for p in ["m.","mː.","mmm.","ˈamːː.","ˈalːː.","ˈasːː.","ˈafːː.","ˈaʃːː.","ˈaʁːː.","ˈavːː.","ˈazːː.","ˈaʒːː.","ˈanːː.","sˈap.","sˈat.","sˈak.","sˈab.","sˈad.","sˈaɡ."]:
        a=syn(p,1.3); print(p,round(len(a)/SR,2),desc(a))
    for t in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": print(t,''.join(sum(v.phonemize(f"Touche la lettre {t} !"),[])).split('ʁ')[-1],end=' | ')
