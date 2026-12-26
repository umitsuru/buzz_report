# LINEのトーク画面を原稿(NN.md)から描く。 python3 linemk.py 397 398 399
import re,sys,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
P='/home/claude/buzz_report/hikaku15/plans/'
S=2;W=1536*S
def F(sz,w='Regular'):return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc',int(sz*S),index=0)
BG=(26,26,26);GR=(139,229,129);DK=(42,42,42);T=F(72);tm=F(35)
OV={'あ、シャツだけアイロンよろしく':7,'いま『おい』って呼んでる人たち':8,'きのうの朝は『実家』だったよね':6,'『今年もよろしく』って言ったよね':9,'生理が1週間おくれてから使うの':6,'10分つづかないと記録されないの':8,'これ、近くにいないとつながらないよね':10,'時計が運動だと思うくらい動いたんだね':12}
NAME={'444':'健太','443':'お義母さん','411':'みさき','424':'妻','425':'お義母さん'}
def wrap(t):
    if t in OV:return [t[:OV[t]],t[OV[t]:]]
    if T.getlength(t)<=14.05*72*S:return [t]
    b=None
    for i in range(1,len(t)):
        if t[i-1] in '。、？' and T.getlength(t[:i])<=14*72*S and T.getlength(t[i:])<=14*72*S:b=i
    if not b:b=min(range(3,len(t)-2),key=lambda i:abs(T.getlength(t[:i])-T.getlength(t[i:])));print('WRAP',t[:b],'/',t[b:])
    return [t[:b],t[b:]]
def parse(n,k):
    L=[]
    for l in open(f'{P}{n}/{k:02d}.md').read().split('\n'):
        m=re.match(r'・日付の表示.*：「(.+?)」$',l.strip())
        if m:L.append(('日','','d',m[1]));continue
        side='R' if '（右' in l[:40] else 'L'
        m=re.match(r'・(妻|夫|みさき|義母|お義母さん)（[^）]*）(\d{1,2}:\d\d)：「(.*?)」(?=　→|$)',l)
        if m:L.append((side,m[2],'t',m[3]));continue
        m=re.match(r'・(妻|夫|みさき|義母|お義母さん)が送った(写真|スクリーンショット)（.*?）(\d{1,2}:\d\d)：',l)
        if m:L.append((side,m[3],'p',None))
    raw=[l for l in open(f'{P}{n}/{k:02d}.md').read().split('## ')[0].split('\n') if re.match(r'・(妻|夫|みさき|義母|お義母さん)（(右|左)|・(妻|夫|みさき|義母|お義母さん)が送った|・日付の表示',l)]
    if len(raw)!=len(L):print('MISS',n,k,len(raw),len(L))
    return L
def rr(img,box,r,fill):ImageDraw.Draw(img).rounded_rectangle(box,r,fill=fill)
def page(n,k,photo,icon):
    L=parse(n,k);im=Image.new('RGB',(W,4000*S),BG);d=ImageDraw.Draw(im);y=30*S
    if k==1:
        d.line([(76*S,34*S),(42*S,66*S),(76*S,98*S)],fill='white',width=7*S,joint='curve')
        d.text((138*S,66*S),NAME.get(str(n),'夫'),font=F(66,'Bold'),fill='white',anchor='lm')
        cx,cy,r=1190*S,62*S,26*S;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='white',width=5*S);d.line((cx+19*S,cy+19*S,cx+39*S,cy+39*S),fill='white',width=6*S)
        ph=Image.new('L',(80*S,80*S),0);q=ImageDraw.Draw(ph)
        q.arc((8*S,-56*S,136*S,72*S),95,175,fill=255,width=17*S);q.ellipse((6*S,4*S,30*S,30*S),fill=255);q.ellipse((50*S,50*S,76*S,74*S),fill=255)
        im.paste(Image.new('RGB',ph.size,'white'),(1296*S,26*S),ph)
        for j in (40,66,92):d.line((1438*S,j*S,1502*S,j*S),fill='white',width=6*S)
        y=130*S
    prev=None
    for who,t,kind,tx in L:
        if kind=='d':
            f=F(37);w=f.getlength(tx)+60*S;d.rounded_rectangle((W/2-w/2,y,W/2+w/2,y+62*S),31*S,fill=(58,58,58));d.text((W/2,y+30*S),tx,font=f,fill='white',anchor='mm');y+=(62+22)*S;continue
        first=who!=prev
        if prev is not None:y+=(20 if first else 12)*S
        right=who=='R'
        if kind=='t':
            ls=wrap(tx);bw=max(T.getlength(x) for x in ls)+92*S;bh=(145+(len(ls)-1)*92)*S
            x1=(1505*S if right else 170*S+bw);x0=x1-bw
            c=GR if right else DK
            if first:
                if right:d.polygon([(x1-60*S,y+1*S),(x1+9*S,y+1*S),(x1-4*S,y+30*S),(x1-30*S,y+60*S)],fill=c)
                else:d.polygon([(x0+60*S,y+1*S),(x0-9*S,y+1*S),(x0+4*S,y+30*S),(x0+30*S,y+60*S)],fill=c)
            rr(im,(x0,y,x1,y+bh),60*S,c)
            for j,x in enumerate(ls):d.text((x0+46*S,y+(72+j*92)*S),x,font=T,fill=(10,10,10) if right else 'white',anchor='lm')
        else:
            ph=photo(n,k);bw=int({('397',1):1000,('397',5):960,('397',11):1000,('397',14):960,('397',7):900,('401',1):920,('401',3):920,('401',15):1075}.get((str(n),k),800 if ph.width/ph.height<2.5 else 930)*S);ph=ph.resize((bw,int(bw*ph.height/ph.width)),Image.LANCZOS);bh=ph.height
            x1=1505*S if right else 170*S+bw;x0=x1-bw
            m=Image.new('L',(bw,bh),0);ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),36*S,fill=255);im.paste(ph,(int(x0),y),m)
        if not right and first:
            ic=icon.resize((116*S,116*S),Image.LANCZOS);m=Image.new('L',ic.size,0);ImageDraw.Draw(m).ellipse((0,0,116*S-1,116*S-1),fill=255);im.paste(ic,(22*S,y),m)
        g=(142,142,142)
        if right:
            d.text((x0-18*S,y+bh-20*S),t,font=tm,fill=g,anchor='rm');d.text((x0-18*S,y+bh-62*S),'既読',font=tm,fill=g,anchor='rm')
        else:d.text((x1+18*S,y+bh-20*S),t,font=tm,fill=g,anchor='lm')
        y+=bh;prev=who
    return im.crop((0,0,W,y+30*S)).resize((1536,(y+30*S)//S),Image.LANCZOS),L
if __name__=='__main__':
    import linephoto
    for n in sys.argv[1:]:
        o=f'/home/claude/work/o{n}';os.makedirs(o,exist_ok=True);ic=linephoto.icon(n)
        N=len(glob.glob(f'{P}{n}/[0-9][0-9].md'));V=[]
        for k in range(1,N+1):
            im,L=page(n,k,linephoto.get,ic);im.save(f'{o}/{k:02d}.jpg',quality=94,subsampling=0);V.append(im)
            if not 3<=len(L)<=6:print('CHECK',n,k,len(L))
        cw,cols=640,5;H=[[] for _ in range(cols)];per=-(-N//cols)
        th=[v.resize((cw,int(v.height*cw/v.width)),Image.LANCZOS) for v in V]
        colh=[sum(t.height+14 for t in th[c*per:(c+1)*per]) for c in range(cols)]
        s=Image.new('RGB',(cols*(cw+14),max(colh)),'white')
        for c in range(cols):
            y=0
            for t in th[c*per:(c+1)*per]:s.paste(t,(c*(cw+14),y));y+=t.height+14
        s.save(f'/home/claude/work/No{n}_LINE.jpg',quality=92);print(n,N,s.size)
