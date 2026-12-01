import sys,os
from PIL import Image
n=int(sys.argv[1]);cols=int(sys.argv[2]) if len(sys.argv)>2 else 5
d=f'/home/claude/buzz_report/hikaku15/plans/{n:03d}/images'
fs=sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
ims=[Image.open(f'{d}/{f}').convert('RGB') for f in fs]
w=int(os.environ.get("W","360"));th=[i.resize((w,int(i.height*w/i.width))) for i in ims];h=max(t.height for t in th);R=(len(th)+cols-1)//cols
s=Image.new('RGB',(w*cols,h*R),'white')
for k,t in enumerate(th):s.paste(t,((k%cols)*w,(k//cols)*h))
s.save(f'/home/claude/work/sheet_{n:03d}.jpg',quality=82);print(f'/home/claude/work/sheet_{n:03d}.jpg')
