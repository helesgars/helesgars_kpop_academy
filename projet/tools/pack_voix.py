"""Assemble les paquets : commun.mp3, voix-soline.mp3, voix-naia.mp3, voix-luna.mp3 + js/voix-index.js"""
import glob,subprocess,os,json,re
A='../game/audio/';V='/tmp/voix3/';C='/tmp/clips/'
# phrases toujours dites par la même héroïne (présentations, début de l'histoire)
FIXE={'moi_soline':'soline','moi_naia':'naia','moi_luna':'luna','histoire1':'soline','histoire2':'naia','histoire3':'luna','bidou1':'soline','bidou2':'soline'}
VOY={'son_A':'nom_A','son_E':'nom_E','son_I':'nom_I','son_O':'nom_O','son_U':'nom_U'} # le son simple de ces voyelles est leur nom
def mp3(w,sr,br,f=None): return subprocess.run(['ffmpeg','-loglevel','error','-i',w]+(['-af',f] if f else [])+['-ac','1','-ar',str(sr),'-b:a',br,'-write_xing','0','-id3v2_version','0','-f','mp3','-'],capture_output=True,check=True).stdout
idx={'tailles':{}}
def paquet(n,l,out):
    b=b'';i={}
    for k,d in l: i[k]=[len(b),len(d)];b+=d
    open(A+out,'wb').write(b);idx[n]=i;idx['tailles'][n]=len(b);print(n,len(i),len(b))
paquet('commun',[(os.path.basename(w)[:-4],mp3(w,44100,'64k') if 'fx_' in w else mp3(w,22050,'40k')) for w in sorted(glob.glob(C+'fx_*.wav'))]+[(k,mp3(V+h+'/'+k+'.wav',24000,'48k','asetrate=24000*1.4,aresample=24000' if 'bidou' in k else None)) for k,h in FIXE.items()],'commun.mp3')
for h in('soline','naia','luna'):
    ks=[k for k in sorted(os.path.basename(w)[:-4] for w in glob.glob(V+h+'/*.wav')) if k not in FIXE and not re.match(r'(petit|trouve|touche|chasse|pluie|voici|trace|oui|ca)_[A-Z]$',k)];l=[(k,mp3(f'{V}{h}/{k}.wav',24000,'48k')) for k in ks];paquet(h,l,f'voix-{h}.mp3')
    for s,k in VOY.items(): idx[h][s]=idx[h][k]
if os.path.exists(A+'voix.mp3'): os.remove(A+'voix.mp3')
open('../game/js/voix-index.js','w').write('// généré par tools/pack_voix.py : paquet -> nom -> [début, taille]\nwindow.KPA=window.KPA||{};KPA.VOIX='+json.dumps(idx,separators=(',',':'))+';\n')
# contrôle : chaque phrase du texte doit être présente (ou assemblée à la volée) pour chaque héroïne
from voix_textes import L
for h in('soline','naia','luna'):
    m=[k for k in L if k not in idx[h] and k not in idx['commun'] and not re.match(r'(petit|trouve|touche|chasse|pluie|voici|trace|oui|ca)_[A-Z]$',k)]
    assert not m,(h,m)
print('toutes les phrases sont présentes')
