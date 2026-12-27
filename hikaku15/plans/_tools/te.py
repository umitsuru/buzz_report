# 手・腕の確認用：1画面4枚ずつ大きく並べる  python3 te.py N [開始-終了]
import sys,os
from PIL import Image
n=sys.argv[1];a,b=map(int,(sys.argv[2] if len(sys.argv)>2 else '1-20').split('-'))
B='/home/claude/buzz_report/hikaku15/plans/';f=n if os.path.isdir(B+n) else n.zfill(3)
ps=[p for p in range(a,b+1) if os.path.exists(f'{B}{f}/images/{p:02d}.jpg')]
for i in range(0,len(ps),4):
    ims=[Image.open(f'{B}{f}/images/{p:02d}.jpg').convert('RGB') for p in ps[i:i+4]]
    h=1100;ims=[m.resize((int(m.width*h/m.height),h),Image.LANCZOS) for m in ims];w=max(m.width for m in ims)
    s=Image.new('RGB',(w*2+10,(h+10)*((len(ims)+1)//2)),'red')
    for k,m in enumerate(ims):s.paste(m,((k%2)*(w+10),(k//2)*(h+10)))
    o=f'/home/claude/work/te_{n}_{i//4+1}.jpg';s.save(o,quality=90);print(o,s.size,ps[i:i+4])
