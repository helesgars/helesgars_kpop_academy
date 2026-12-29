from PIL import Image
ns='accueil nouveau profils monde ville jeux album loge concert j_lettre j_chasse j_paires j_memory j_pluie j_trace j_micro j_puzzle'.split()
for k in(0,1):
    o=Image.new('RGB',(1800,1080))
    for i,n in enumerate(ns[k*9:k*9+9]):
        m=Image.open(f'/tmp/e_{n}.jpg');m.thumbnail((600,360));o.paste(m,(i%3*600,i//3*360))
    o.save(f'/tmp/m{k}.jpg')
