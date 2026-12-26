import re,sys
from PIL import Image,ImageDraw,ImageFont
import linemk,linephoto
S=3
def F(z,w):return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',z*S,index=0)
def card(n,k):
    W,H=930*S,300*S;im=Image.new('RGB',(W,H),(58,58,61));d=ImageDraw.Draw(im)
    x,y,w,h,c=46*S,50*S,156*S,200*S,46*S   # PDFのアイコン
    d.polygon([(x,y),(x+w-c,y),(x+w,y+c),(x+w,y+h),(x,y+h)],fill=(250,250,250))
    d.polygon([(x+w-c,y),(x+w-c,y+c),(x+w,y+c)],fill=(200,200,205))
    for j in range(2):d.rounded_rectangle((x+24*S,y+(62+j*22)*S,x+w-24*S,y+(70+j*22)*S),4*S,fill=(205,205,210))
    d.rounded_rectangle((x-14*S,y+112*S,x+w+14*S,y+176*S),10*S,fill=(222,49,41));d.text((x+w/2,y+143*S),'PDF',font=F(48,'Black'),fill='white',anchor='mm')
    tx=x+w+48*S
    d.text((tx,86*S),'引き継ぎ書.pdf',font=F(66,'Bold'),fill='white',anchor='lm')
    d.text((tx,164*S),'夫（42歳）の取り扱い',font=F(50,'Regular'),fill=(225,225,225),anchor='lm')
    d.text((tx,234*S),'全8項目・8.2 MB',font=F(42,'Regular'),fill=(165,165,170),anchor='lm')
    return im
im,L=linemk.page('411',3,card,linephoto.icon('411'));print(L,im.size);im.save('z411.jpg',quality=95,subsampling=0)
