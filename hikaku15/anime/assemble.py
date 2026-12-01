import subprocess,json,sys,re,os
W='/home/claude/work/anime/'
V=W+'voice/'
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
def cuts_kf(f,p):
    import numpy as np
    from PIL import Image
    import tempfile,glob
    d=tempfile.mkdtemp()
    subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=8,scale=160:90',d+'/%04d.png'],check=True)
    K=[np.asarray(Image.open(f'/home/claude/buzz_report/hikaku15/anime/051/images/{(p-1)*3+k:02d}.jpg').convert('L').resize((160,90))).astype(float) for k in (1,2,3)]
    lab=[]
    for fr in sorted(glob.glob(d+'/*.png')):
        a=np.asarray(Image.open(fr).convert('L')).astype(float)
        lab.append(int(np.argmin([((a-k)**2).mean() for k in K])))
    # smooth: first index where label>=1 stays, and >=2
    def first(th):
        for i in range(len(lab)):
            if all(x>=th for x in lab[i:i+6]): return i/8
        return None
    return [first(1),first(2)],lab
def cuts(f):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf','scdet=threshold=12','-an','-f','null','-'],capture_output=True,text=True).stderr
    ts=[float(x) for x in re.findall(r'lavfi\.scd\.time: ([\d.]+)',out)]
    # merge close
    res=[]
    for t in ts:
        if not res or t-res[-1]>1.0: res.append(t)
    return res
# script: per page list of (voice file, subtitle, speaker, anchor) ; anchor: ('cut',k,offset) or ('after',offset)
PAGES={
1:[('p1_a_obachan','今日から、検査係ね','教育係',('cut',1,0.4)),('p1_b_inner','（検査…まさか、試すのか）','心の声',('cut',2,0.5)),('p1_c_narr','想像だけが、先走る。','ナレーション',('after',0.4))],
2:[('p2_a_obachan','1個残らず、電気を流して穴を探すのよ','教育係',('cut',1,0.4)),('p2_b_inner','（人間の出番、ゼロ）','心の声',('cut',2,0.5)),('p2_c_narr','試すのは、人じゃなくて機械。','ナレーション',('after',0.4))],
3:[('p3_a_partA','今晩、肉じゃがにするわ','パートさん',('cut',1,0.3)),('p3_b_partB','孫がね、歩いたのよ','パートさん',('after',0.3)),('p3_c_inner','（下ネタ、1回も出ない）','心の声',('cut',2,0.5)),('p3_d_narr','話題は、晩ごはんと孫。','ナレーション',('after',0.4))],
4:[('p4_a_obachan','18リットル入らないと、不合格','教育係',('cut',1,0.4)),('p4_b_inner','（灯油のポリタンク1個分…）','心の声',('cut',2,0.5)),('p4_c_narr','みんなが思うより、ずっと強い。','ナレーション',('after',0.4))],
}
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f'{h}:{m:02d}:{s:05.2f}'
def build(p,src,out):
    D=dur(src);c,_lab=cuts_kf(src,p);c=[x for x in c if x]
    # fallback cuts: split thirds
    if len(c)<2: c=(c+[D*0.3,D*0.6])[:2] if c else [D*0.28,D*0.55]
    c=sorted(c)[:2]
    t_end=0;items=[];ext=0.0;seg2=False
    for name,sub,who,anc in PAGES[p]:
        f=V+name+'.mp3';d=dur(f)
        if anc[0]=='cut' and anc[1]==2 and not seg2:
            seg2=True
            # extend middle panel if its lines run past the 2nd cut
            if t_end>c[1]-0.2: ext=t_end-(c[1]-0.2)
        if anc[0]=='cut':
            st=c[anc[1]-1]+anc[2]+(ext if anc[1]==2 else 0)
        else: st=t_end+anc[1]
        st=max(st,t_end+0.15)
        items.append((f,st,d,sub,who));t_end=st+d
    D2=D+ext
    total=max(D2,t_end+0.8);pad=total-D2
    ass=f'''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Def,Noto Sans CJK JP,46,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,40,40,40,1
Style: Inner,Noto Sans CJK JP,44,&H00C8F0FF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,40,40,40,1
Style: Narr,Noto Sans CJK JP,40,&H0000E1FF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,8,40,40,40,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    for f,st,d,sub,who in items:
        sty='Inner' if who=='心の声' else ('Narr' if who=='ナレーション' else 'Def')
        ass+=f'Dialogue: 0,{ts(st)},{ts(st+d+0.15)},{sty},,0,0,0,,{sub}\n'
    af=W+f'p{p}.ass';open(af,'w').write(ass)
    cmd=['ffmpeg','-y','-v','error','-i',src]
    for f,*_ in items: cmd+=['-i',f]
    if ext>0:
        fc=f'[0:v]split[v1][v2];[v1]trim=0:{c[1]-0.6:.3f},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={ext:.2f}[va];[v2]trim={c[1]-0.6:.3f},setpts=PTS-STARTPTS[vb];[va][vb]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration={pad:.2f},scale=1280:720,fps=24,ass={af}[v];'
        fc+=f'[0:a]asplit[x1][x2];[x1]atrim=0:{c[1]-0.6:.3f},asetpts=PTS-STARTPTS,apad=pad_dur={ext:.2f}[xa];[x2]atrim={c[1]-0.6:.3f},asetpts=PTS-STARTPTS[xb];[xa][xb]concat=n=2:v=0:a=1,volume=0.55,apad=whole_dur={total:.2f}[bg];'
    else:
        fc=f'[0:v]tpad=stop_mode=clone:stop_duration={pad:.2f},scale=1280:720,fps=24,ass={af}[v];'
        fc+=f'[0:a]volume=0.55,apad=whole_dur={total:.2f}[bg];'
    ins='[bg]'
    for i,(f,st,d,sub,who) in enumerate(items,1):
        ms=int(st*1000);vol='1.15' if who!='ナレーション' else '1.0'
        fc+=f'[{i}:a]aresample=48000,volume={vol},adelay={ms}|{ms}[a{i}];';ins+=f'[a{i}]'
    fc+=f'{ins}amix=inputs={len(items)+1}:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5[a]'
    cmd+=['-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{total:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out]
    subprocess.run(cmd,check=True)
    return dict(page=p,src_dur=D,cuts=c,ext=round(ext,2),total=total,lines=[(os.path.basename(f),round(st,2),round(d,2)) for f,st,d,_,_ in items])
if __name__=='__main__':
    p=int(sys.argv[1]);print(json.dumps(build(p,sys.argv[2],sys.argv[3]),ensure_ascii=False))
