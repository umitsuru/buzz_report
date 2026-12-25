"""チャットで見せる用の縦長まとめ。使い方: python3 tate.py N [開始-終了]  → /home/claude/work/tate/NoN_1.jpg, NoN_2.jpg …
2列で縦に並べ、縦が横の約2.4倍をこえたら次の画像に分ける。"""
import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/buzz_report/hikaku15/plans/';O='/home/claude/work/tate/';os.makedirs(O,exist_ok=True)
def build(items,name,cols=2,cw=800,ratio=2.4):
    """items=[(見出し,パス)]"""
    f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',34);g=12;bar=46
    ims=[Image.open(p).convert('RGB') for _,p in items]
    hs=[round(i.height*cw/i.width) for i in ims];h=max(hs)
    if h>cw*2.6:ratio=3.2
    W=cols*cw+(cols+1)*g;rows=max(1,int(W*ratio//(h+bar+g)));per=rows*cols
    for x in glob.glob(O+name+'_*.jpg'):os.remove(x)
    out=[]
    for k in range(0,len(items),per):
        part=range(k,min(k+per,len(items)));r=-(-len(part)//cols)
        S=Image.new('RGB',(W,r*(h+bar)+(r+1)*g),(24,24,26));d=ImageDraw.Draw(S)
        for j,i in enumerate(part):
            x=g+j%cols*(cw+g);y=g+j//cols*(h+bar+g)
            S.paste(ims[i].resize((cw,hs[i]),Image.LANCZOS),(x,y));d.text((x+cw/2,y+h+bar/2),items[i][0],font=f,fill='white',anchor='mm')
        o=f'{O}{name}_{len(out)+1}.jpg';S.save(o,quality=86);out.append(o);print(o,S.size)
    return out
if __name__=='__main__':
    n=sys.argv[1];a,b=1,99
    if len(sys.argv)>2:a,b=(int(v) for v in (sys.argv[2].split('-')*2)[:2])
    build([(str(int(os.path.basename(p)[:2])),p) for p in sorted(glob.glob(f'{P}{n}/images/[0-9][0-9].jpg')) if a<=int(os.path.basename(p)[:2])<=b],f'No{n}')
