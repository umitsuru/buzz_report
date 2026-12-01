from PIL import Image
import numpy as np,sys
p='/home/claude/buzz_report/hikaku15/plans/082/images/'
im=Image.open(p+'raw/01.jpg').convert('RGB');W,H=im.size
a=np.array(im.convert('L'))
# find the name: dark text in the top band, right of the "<" (x from 5% to 30% of width)
top=a[:int(H*0.075),int(W*0.05):int(W*0.25)]
ys,xs=np.where(top<90)
x0,x1=xs.min()+int(W*0.05),xs.max()+int(W*0.05);y0,y1=ys.min(),ys.max()
pad=8;box=(max(0,x0-pad),max(0,y0-pad),min(W,x1+pad),min(H,y1+pad))
reg=im.crop(box);bw,bh=reg.size;bs=14
reg=reg.resize((max(1,bw//bs),max(1,bh//bs)),Image.BILINEAR).resize((bw,bh),Image.NEAREST)
im.paste(reg,box);im.save(p+'01.jpg',quality=93);print(box)
im.crop((0,0,600,150)).save('/home/claude/work/m82.png')
