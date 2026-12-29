import sherpa_onnx,wave,numpy as np,glob,sys,re,unicodedata
sys.path.insert(0,'.')
from voix_textes import L
d='/tmp/sherpa-onnx-whisper-small/small-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(d+'encoder.int8.onnx',d+'decoder.int8.onnx',d+'tokens.txt',language='fr',num_threads=2)
n=lambda s:re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).strip()
ks=[k for k in L if k.split('_')[0] in('mot','comme') or k in('eval_ma','eval_li','eval_so','loge_favori')]
for k in ks:
    w=wave.open(f'/tmp/clips/{k}.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    s=r.create_stream();s.accept_waveform(22050,np.pad(a,4000).astype('f'));r.decode_stream(s)
    if n(s.result.text)!=n(L[k]):print(k,'|',L[k],'|',s.result.text)
