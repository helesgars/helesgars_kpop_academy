"""Sons des consonnes : trois syllabes séparées par de vraies pauses. Contrôle au niveau des phonèmes. À lancer après gen_lettres.py"""
import sys,re,difflib
import numpy as np,modele_voix as v
from gen_voix import VOIX,propre
from gen_lettres import SYL,sil,ecrit
from phon_test import v as pv
ph=lambda t:re.sub(r'[^a-zɑɔɛəøœuyʁʒʃɡɲ]','',''.join(sum(pv.phonemize(t),[])).replace('ɑ','a').replace('ɔ','o'))
for h in sys.argv[1:]:
    sid=VOIX[h][0]
    for c,t in SYL.items():
        P=[];R=[]
        for s in t.split(', '):
            b=(-1,)
            for e in range(9):
                a,sr=v.gen(v.su,[s+' !',s+'.',s.capitalize()+' !'][e%3],sid,.78+.03*(e%2));r=v.ecoute(a,sr);x,y=ph(s),ph(r)
                q=difflib.SequenceMatcher(None,x,y).ratio()+(.5 if y[:1]==x[:1] else 0)
                if q>b[0]:b=(q,propre(a,sr),r)
                if q>=1.5:break
            P+=[b[1],sil(.32)];R.append(b[2] if b[0]>=1.5 else f'?? {b[2]}')
        y=np.concatenate(P[:-1]);ecrit(h,'son_'+c,y);print(h,c,t,R,round(len(y)/24000,1),flush=True)
