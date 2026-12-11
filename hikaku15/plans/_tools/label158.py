# No.158：小さな書き込みの下に白い下地を敷いて読みやすくする（元は images/old_v1）
import cv2,numpy as np,sys
D='/home/claude/buzz_report/hikaku15/plans/158/images/'
B={1:[(40,240,165,265),(388,480,478,502)],2:[(25,348,95,370),(325,508,500,530)],3:[(340,512,465,534)],
4:[(40,245,120,270),(385,343,492,366),(62,440,135,464)],5:[(340,455,405,478)],6:[(33,510,215,533)],
7:[(38,365,112,388),(290,452,375,476)],8:[(30,386,140,408),(352,464,455,487)],9:[(35,236,110,258),(367,406,442,428),(48,476,172,498)],
10:[(28,502,190,526)],11:[(40,138,145,160),(38,420,198,444)],12:[(170,172,312,190),(50,453,145,476)],
13:[(22,338,142,360),(318,510,500,533)],15:[(28,507,160,529),(305,507,480,529)],16:[(370,410,528,432),(195,508,335,530)],
17:[(30,498,120,520)],19:[(28,440,182,464),(375,460,475,484)],20:[(22,508,148,530)]}
ERASE={20:[(365,476,472,500)]}
TH=int(sys.argv[1]) if len(sys.argv)>1 else 90
for n,bs in B.items():
    im=cv2.imread(D+f'old_v1/{n:02d}.jpg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    for (x0,y0,x1,y1) in ERASE.get(n,[]):
        x0,y0,x1,y1=[v*2 for v in (x0,y0,x1,y1)]; m=np.zeros(g.shape,np.uint8)
        dk=(g<100).astype(np.uint8); core=cv2.erode(dk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
        m[y0-8:y1+8,x0-8:x1+8]=core[y0-8:y1+8,x0-8:x1+8]*255
        m=cv2.dilate(m,np.ones((7,7),np.uint8)); im=cv2.inpaint(im,m,3,cv2.INPAINT_NS)
    out=im.copy()
    for (x0,y0,x1,y1) in bs:
        x0,y0,x1,y1=x0*2,y0*2,x1*2,y1*2
        sub=(g[y0-6:y1+6,x0-6:x1+6]<TH).astype(np.uint8)
        ys,xs=np.where(sub)
        if len(xs)==0: print('empty',n);continue
        a,b,c,d=x0-6+xs.min()-14,y0-6+ys.min()-9,x0-6+xs.max()+14,y0-6+ys.max()+9
        a=max(a,6);c=min(c,1073);d=min(d,1073)
        mask=np.zeros(g.shape,np.uint8); r=12
        cv2.rectangle(mask,(a+r,b),(c-r,d),255,-1);cv2.rectangle(mask,(a,b+r),(c,d-r),255,-1)
        for cx,cy in((a+r,b+r),(c-r,b+r),(a+r,d-r),(c-r,d-r)):cv2.circle(mask,(cx,cy),r,255,-1)
        dk=(g<TH).astype(np.uint8); core=cv2.erode(dk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))); txt=cv2.dilate(core,np.ones((5,5),np.uint8))&cv2.dilate(dk,np.ones((2,2),np.uint8))
        white=np.full_like(im,255)
        blend=cv2.addWeighted(im,0.08,white,0.92,0)
        sel=(mask>0)&(txt==0)
        out[sel]=blend[sel]
    cv2.imwrite(D+f'{n:02d}.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,93])
