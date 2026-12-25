from PIL import Image; import os
B='out/'; O='../public/jars/'
def go(a,b,w):
    if not os.path.exists(B+a+'.png'): print('missing',a); return
    i=Image.open(B+a+'.png').convert('RGB'); i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(O+b+'.webp',quality=84,method=6)
for k in 'aam nimbu mirch mixed lehsun meetha bharwa amla'.split(): go('p_'+k,k,900)
for a,b,w in (('dry','dry',1600),('rest','rest',1600),('thali','thali',1600),('pick','pick',900),('mix','mix',900),('trio','trio',1200),('duo','duo',1200),('sun','sun',900)): go('s_'+a,b,w)
