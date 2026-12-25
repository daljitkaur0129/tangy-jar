import io,glob
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from PIL import Image,ImageDraw,ImageFont
N='../node_modules/@fontsource'
f=TTFont(glob.glob(N+'-variable/playfair-display/files/*latin-wght-normal.woff2')[0]); f=inst(f,{'wght':800}); f.flavor=None; f.save('out/pf.ttf')
for w in (400,600):
    g=TTFont(f'{N}/poppins/files/poppins-latin-{w}-normal.woff2'); g.flavor=None; g.save(f'out/pp{w}.ttf')
L={'aam':('Aam ka Achaar','Raw mango in mustard oil','#E0A526'),'nimbu':('Nimbu ka Achaar','Sun-cured lemon','#D9B92E'),'mirch':('Hari Mirch Achaar','Green chilli and mustard','#6B7F3A'),'mixed':('Mixed Veg Achaar','Carrot, gobhi, shalgam','#C0292B'),'lehsun':('Lehsun ka Achaar','Slow-cooked garlic','#B5651D'),'meetha':('Meetha Aam Achaar','Mango and jaggery','#D98324'),'bharwa':('Bharwa Lal Mirch','Stuffed red chilli','#A61E1E'),'amla':('Amla ka Achaar','Tangy gooseberry','#8A9A3B')}
def fit(d,t,path,size,w):
    while True:
        ft=ImageFont.truetype(path,size)
        if d.textlength(t,font=ft)<=w: return ft
        size-=2
for k,(n,s,c) in L.items():
    W,H=1100,760; im=Image.new('RGB',(W,H),'#FFF8EC'); d=ImageDraw.Draw(im)
    d.rectangle([22,22,W-23,H-23],outline=c,width=10); d.rectangle([44,44,W-45,H-45],outline='#3B1D14',width=3)
    d.text((W/2,150),'Tangy Jar',font=ImageFont.truetype('out/pf.ttf',118),fill='#C0292B',anchor='mm')
    d.rectangle([90,235,W-91,410],fill=c); d.text((W/2,320),n,font=fit(d,n,'out/pf.ttf',112,860),fill='#FFF8EC' if k not in('nimbu','aam') else '#3B1D14',anchor='mm')
    d.text((W/2,485),s,font=fit(d,s,'out/pp600.ttf',58,880),fill='#3B1D14',anchor='mm')
    d.text((W/2,575),'Handmade in Mukerian, Punjab',font=ImageFont.truetype('out/pp400.ttf',44),fill='#3B1D14',anchor='mm')
    d.text((W/2,655),'250 g',font=ImageFont.truetype('out/pp600.ttf',46),fill='#C0292B',anchor='mm')
    im.save(f'out/l_{k}.png')
