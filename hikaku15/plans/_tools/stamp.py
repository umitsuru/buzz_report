# 自作のLINEスタンプ（オリジナルの、ずんぐりした犬）。線から描く
import cairocffi as c,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
INK=(.23,.16,.13);FUR=(.98,.90,.76);EAR=(.62,.41,.27);PK=(.97,.66,.62)
Z=1000
def new():
    s=c.ImageSurface(c.FORMAT_ARGB32,Z,Z);x=c.Context(s);x.set_line_join(1);x.set_line_cap(1);return s,x
def fs(x,f,w=17):
    x.set_source_rgb(*f);x.fill_preserve();x.set_source_rgb(*INK);x.set_line_width(w);x.stroke()
def ell(x,cx,cy,rx,ry,a=0):
    x.save();x.translate(cx,cy);x.rotate(a);x.scale(rx,ry);x.new_sub_path();x.arc(0,0,1,0,2*math.pi);x.restore()
def line(x,p,w=17):
    x.move_to(*p[0]);x.curve_to(*p[1],*p[2],*p[3]);x.set_source_rgb(*INK);x.set_line_width(w);x.stroke()
def limb(x,p,w=86):
    for col,ww in((INK,w+34),(FUR,w)):
        x.move_to(*p[0]);x.curve_to(*p[1],*p[2],*p[3]);x.set_source_rgb(*col);x.set_line_width(ww);x.stroke()
def head(x,cx,cy,eye='dot',mouth='smile',tilt=0,s=1):
    x.save();x.translate(cx,cy);x.rotate(tilt);x.scale(s,s)
    ell(x,0,0,215,178);fs(x,FUR)
    for k in(-1,1):
        x.save();x.scale(k,1);x.move_to(105,-160);x.curve_to(200,-215,305,-110,285,30);x.curve_to(278,95,215,95,198,35);x.curve_to(190,-40,165,-100,105,-160);fs(x,EAR);x.restore()
    ell(x,0,38,84,60);x.set_source_rgb(1,.98,.93);x.fill()
    ell(x,0,8,25,18);x.set_source_rgb(*INK);x.fill()
    for k in(-1,1):
        if eye=='dot':ell(x,k*88,-22,15,19);x.set_source_rgb(*INK);x.fill()
        elif eye=='happy':line(x,[(k*88-30,-12),(k*88-18,-45),(k*88+18,-45),(k*88+30,-12)],14)
        elif eye=='shut':line(x,[(k*88-30,-28),(k*88-18,-4),(k*88+18,-4),(k*88+30,-28)],14)
        elif eye=='side':
            ell(x,k*88,-24,34,34);x.set_source_rgb(1,1,1);x.fill_preserve();x.set_source_rgb(*INK);x.set_line_width(11);x.stroke();ell(x,k*88+18,-24,12,14);x.set_source_rgb(*INK);x.fill()
        ell(x,k*142,38,30,19);x.set_source_rgba(*PK,.75);x.fill()
    if mouth=='smile':
        for k in(-1,1):line(x,[(0,34),(k*4,66),(k*40,66),(k*46,42)],12)
    elif mouth=='open':
        x.move_to(-46,42);x.curve_to(-40,112,40,112,46,42);x.close_path();fs(x,(.88,.40,.36),12)
    elif mouth=='wave':
        x.move_to(-46,62);x.curve_to(-30,40,-18,82,0,60);x.curve_to(18,40,30,82,46,60);x.set_source_rgb(*INK);x.set_line_width(12);x.stroke()
    x.restore()
def body(x,cx,cy,rx=165,ry=170):ell(x,cx,cy,rx,ry);fs(x,FUR)
def drop(x,cx,cy,s=1):
    x.save();x.translate(cx,cy);x.scale(s,s);x.move_to(0,-52);x.curve_to(16,-14,32,4,32,22);x.arc(0,22,32,0,math.pi);x.curve_to(-32,4,-16,-14,0,-52);x.close_path();fs(x,(.62,.84,.98),10);x.restore()
def make(kind):
    s,x=new();txt=None
    if kind=='いってらっしゃい':
        body(x,500,690);limb(x,[(375,650),(330,690),(320,740),(372,770)]);limb(x,[(640,650),(740,600),(780,520),(790,440)])
        for q in((395,850),(605,850)):ell(x,*q,72,42);fs(x,FUR)
        head(x,490,470,'happy','open',-.06)
        for a in(0,1):line(x,[(862+a*42,360-a*12),(885+a*42,400),(885+a*42,440),(866+a*42,482+a*12)],13)
        col=(255,122,60)
    elif kind=='おつかれさま！':
        for q in((400,858),(600,858)):ell(x,*q,72,42);fs(x,FUR)
        body(x,500,720);head(x,500,560,'shut','smile',0)
        limb(x,[(372,690),(350,770),(410,800),(452,776)],74);limb(x,[(628,690),(650,770),(590,800),(548,776)],74)
        for k in(-1,1):
            for a in(0,1):line(x,[(500+k*(300+a*38),420-a*20),(500+k*(318+a*38),450),(500+k*(318+a*38),480),(500+k*(306+a*38),512+a*18)],12)
        col=(40,150,110)
    elif kind=='汗':
        body(x,500,700);
        for q in((400,858),(600,858)):ell(x,*q,72,42);fs(x,FUR)
        limb(x,[(375,680),(350,740),(380,790),(440,780)],74);limb(x,[(625,680),(650,740),(620,790),(560,780)],74)
        head(x,500,450,'side','wave',0,1.12);drop(x,760,300,1.25);drop(x,835,430,.95);drop(x,232,330,1.05);txt='';col=None
    elif kind=='ごめんなさい':
        ell(x,640,690,215,165);fs(x,FUR);ell(x,815,800,80,48);fs(x,FUR)
        limb(x,[(470,760),(390,800),(330,825),(265,822)],78);head(x,385,665,'shut','wave',.30,.98)
        limb(x,[(540,800),(480,850),(420,860),(355,856)],78);drop(x,215,470,1.0);drop(x,150,570,.8);col=(70,110,200)
    elif kind=='さんせい！':
        for q in((400,858),(600,858)):ell(x,*q,72,42);fs(x,FUR)
        limb(x,[(610,690),(840,620),(880,360),(560,285)],78);limb(x,[(390,690),(160,620),(120,360),(440,285)],78)
        body(x,500,720);head(x,500,520,'happy','open',0,.98);col=(230,70,90)
    elif kind=='ファイト！':
        for q in((400,858),(600,858)):ell(x,*q,72,42);fs(x,FUR)
        body(x,500,720);limb(x,[(380,680),(330,730),(350,790),(420,770)],78);limb(x,[(630,680),(760,670),(800,560),(770,420)],82)
        head(x,480,520,'dot','open',-.05)
        # はちまき
        x.save();x.translate(480,520);x.rotate(-.05);x.move_to(-172,-112);x.curve_to(-90,-150,90,-150,172,-112);x.line_to(192,-72);x.curve_to(90,-108,-90,-108,-192,-72);x.close_path();fs(x,(.93,.25,.25),13);x.restore()
        ell(x,772,400,66,62);fs(x,FUR)
        for a in(-1,0,1):line(x,[(772+a*46,372),(772+a*46,384),(772+a*46,392),(772+a*46,404)] if a else [(772,368),(772,382),(772,392),(772,404)],11)
        for p,q in(((880,330),(925,295)),((900,400),(955,395)),((845,280),(865,232))):line(x,[p,p,q,q],14)
        col=(235,60,50)
    im=Image.frombuffer('RGBA',(Z,Z),bytes(s.get_data()),'raw','BGRA',0,1).copy()
    t=kind if txt is None else txt
    if t:
        f=ImageFont.truetype('/home/claude/work/fnt/'+FONT,int(min(150,900/len(t)*1.02)));d=ImageDraw.Draw(im)
        y={'さんせい！':118,'おつかれさま！':262,'ファイト！':150,'ごめんなさい':330}.get(kind,150)
        w=f.getlength(t);X=(Z-w)/2
        for i,ch in enumerate(t):
            yy=y+(10 if i%2 else -8);d.text((X,yy),ch,font=f,fill=col+(255,),anchor='lm',stroke_width=9,stroke_fill=(255,255,255,255));d.text((X,yy),ch,font=f,fill=col+(255,),anchor='lm',stroke_width=2,stroke_fill=col+(255,));X+=f.getlength(ch)
    al=im.split()[3].filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5))
    o=Image.new('RGBA',(Z,Z),(255,255,255,0));o.putalpha(al);o.alpha_composite(im);return o.crop(o.getbbox())
import os
FONT=next((f for f in os.listdir('/home/claude/work/fnt') if 'rounded' in f.lower() and ('800' in f or '700' in f or 'bold' in f.lower())),'m-plus-rounded-1c-500.ttf')
if __name__=='__main__':
    print(FONT);S=Image.new('RGB',(1500,560),(26,26,26))
    for i,k in enumerate(('いってらっしゃい','おつかれさま！','汗','ごめんなさい','ファイト！')):
        m=make(k);m.thumbnail((290,500));S.paste(m,(i*300+5,20),m)
    S.save('/home/claude/work/z.jpg')
