import subprocess,json,sys,os
sys.path.insert(0,'/home/claude/work/anime')
from assemble import dur,cuts_kf,ts
V='/home/claude/work/anime/voice/'
M=0.3;GAP=0.15;LEAD=0.2;TAIL=0.3
# per page: seg1 silent length, seg2 lines, seg3 lines   (name, subtitle, kind)
P={
1:(1.3,[('p1_a_obachan_v2','今日から、検査係ね','d')],[('p1_b_inner','（検査…まさか、試すのか）','i'),('p1_c_narr','想像だけが、先走る。','n')]),
2:(1.5,[('p2_a_obachan','1個残らず、電気を流して穴を探すのよ','d')],[('p2_b_inner','（人間の出番、ゼロ）','i'),('p2_c_narr','試すのは、人じゃなくて機械。','n')]),
3:(1.3,[('p3_a_partA','今晩、肉じゃがにするわ','d'),('p3_b_partB','孫がね、歩いたのよ','d')],[('p3_c_inner','（下ネタ、1回も出ない）','i'),('p3_d_narr','話題は、晩ごはんと孫。','n')]),
4:(1.8,[('p4_a_obachan','18リットル入らないと、不合格','d')],[('p4_b_inner','（灯油のポリタンク1個分…）','i'),('p4_c_narr','みんなが思うより、ずっと強い。','n')]),
}
TEMPO={'i':1.1,'n':1.1,'d':1.05}
def build(p,src,out):
    D=dur(src);(c1,c2),_=cuts_kf(src,p)
    T1,L2,L3=P[p]
    def seglen(L):
        t=LEAD
        for n,s,k in L: t+=dur(V+n+'.mp3')/TEMPO[k]+GAP
        return t-GAP+TAIL
    T2=seglen(L2);T3=seglen(L3)
    T1=min(T1,c1-M)
    r=[(0,T1),(c1+M,min(c1+M+T2,c2-0.75)),(c2+M,min(c2+M+T3,D))]
    need=[T1,T2,T3]
    vf='';labels=''
    for i,((a,b),T) in enumerate(zip(r,need)):
        fr=max(0,T-(b-a))
        vf+=f'[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={fr:.3f},scale=1280:720,fps=24,setsar=1[s{i}];'
        labels+=f'[s{i}]'
    total=sum(need);starts=[0,need[0],need[0]+need[1]]
    items=[];
    for si,L in ((1,L2),(2,L3)):
        t=starts[si]+LEAD
        for n,s,k in L:
            d=dur(V+n+'.mp3')/TEMPO[k];items.append((V+n+'.mp3',t,d,s,k));t+=d+GAP
    ass='''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: d,Noto Sans CJK JP,46,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,40,40,40,1
Style: i,Noto Sans CJK JP,44,&H00C8F0FF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,40,40,40,1
Style: n,Noto Sans CJK JP,40,&H0000E1FF,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,8,40,40,40,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    for f,st,d,s,k in items: ass+=f'Dialogue: 0,{ts(st)},{ts(st+d+0.1)},{k},,0,0,0,,{s}\n'
    af=out+'.ass';open(af,'w').write(ass)
    fc=vf+f'{labels}concat=n=3:v=1:a=0,ass={af}[v];'
    fc+=f'[0:a]atrim=0:{min(total,D):.3f},asetpts=PTS-STARTPTS,volume=0.55,apad=whole_dur={total:.3f}[bg];'
    ins='[bg]'
    cmd=['ffmpeg','-y','-v','error','-i',src]
    for j,(f,st,d,s,k) in enumerate(items,1):
        cmd+=['-i',f];ms=int(st*1000)
        fc+=f'[{j}:a]aresample=48000,atempo={TEMPO[k]},volume={1.0 if k=="n" else 1.15},adelay={ms}|{ms}[a{j}];';ins+=f'[a{j}]'
    fc+=f'{ins}amix=inputs={len(items)+1}:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5[a]'
    cmd+=['-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{total:.3f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out]
    subprocess.run(cmd,check=True)
    fz=[round(max(0,T-(b-a)),2) for (a,b),T in zip(r,need)]
    return dict(page=p,cuts=[round(c1,2),round(c2,2)],src_ranges=[[round(a,2),round(b,2)] for a,b in r],freeze=fz,segments=[round(x,2) for x in need],total=round(total,2),lines=[[],[[s,k] for n,s,k in L2],[[s,k] for n,s,k in L3]])
if __name__=='__main__':
    print(json.dumps(build(int(sys.argv[1]),sys.argv[2],sys.argv[3]),ensure_ascii=False))
