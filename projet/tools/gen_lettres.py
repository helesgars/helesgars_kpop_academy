"""Consignes de lettres au rythme d'un enfant de 5 ans + sons par syllabes. À lancer après gen_voix.py, avant pack_voix.py.
consigne . pause . lettre lente . pause . lettre répétée ; son d'une consonne = trois syllabes naturelles (jamais de consonne isolée)"""
import json,wave,sys
import numpy as np,modele_voix as v
from gen_voix import VOIX,SR,O,propre,net,score
from voix_textes import NOM
import difflib
SYL={'M':'ma, mo, mi','L':'la, lo, li','S':'sa, so, si','R':'ra, ro, ri','F':'fa, fo, fi','N':'na, no, ni','P':'pa, po, pi','T':'ta, to, ti','V':'va, vo, vi','D':'da, do, di','J':'ja, jo, jou','C':'ca, co, cou','B':'ba, bo, bi','G':'ga, go, gou','Z':'za, zo, zi'}
AV={'trouve':"Peux-tu trouver la lettre",'touche':"Touche la lettre",'chasse':"Trouve toutes les lettres",'pluie':"Attrape les étoiles avec la lettre",'voici':"Voici la lettre",'trace':"Avec ton doigt, trace la lettre",'oui':"Oui ! C'est la lettre",'ca':"Ça, c'est la lettre",'attrape':"Attrape la lettre",'saute':"Saute sur la lettre",'nourris':"Donne-lui la lettre",'vise':"Vise la lettre",'cherche':"Cherche la lettre"}
AP={'chasse':"Elles sont cachées dans la ville !",'trace':"Suis l'étoile !"}
sil=lambda s:np.zeros(int(s*SR))
def prise(t,sid,sp,att=None,n=6):
    b=(-1,)
    for e in range(n):
        a,sr=v.gen(v.su,t,sid,sp+.02*(e%3));r=v.ecoute(a,sr);s=max(difflib.SequenceMatcher(None,net(r),net(x)).ratio() for x in(att or[t]))
        if s>b[0]:b=(s,propre(a,sr),r)
        if s>.95:break
    return b
def ecrit(h,k,y,txt=''):
    with wave.open(f'{O}/{h}/{k}.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32000).astype('<i2').tobytes())
if __name__=='__main__':
    for h in [a for a in sys.argv[1:] if a in VOIX] or VOIX:
        sid=VOIX[h][0];nom={}
        for c,n in ({} if '--consignes' in sys.argv else NOM).items():
            s,y,r=prise(n+' !',sid,.76,[n,c,c+'.']);nom[c]=y;ecrit(h,'nom_'+c,y)
            if s<.9:print(h,'nom',c,round(s,2),r,round(len(y)/SR,2),flush=True)
        import os
        neuf=lambda k:not os.path.exists(f'{O}/{h}/{k}.wav')
        av={k:prise(t+' :',sid,.86) for k,t in AV.items() if neuf('av_'+k)};ap={k:prise(t,sid,.88) for k,t in AP.items() if neuf('ap_'+k)}
        for k,x in{**av,**ap}.items():
            if x[0]<.95:print(h,k,x[0],x[2])
        for k,x in av.items():ecrit(h,'av_'+k,x[1])
        for k,x in ap.items():ecrit(h,'ap_'+k,x[1])
        # l'assemblage (consigne, pause, lettre, pause, lettre) est fait par KPA.Son.deplier
    # ensuite : gen_syllabes.py soline naia luna
