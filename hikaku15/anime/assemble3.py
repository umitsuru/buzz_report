"""No.51 anime v3: 1コマ=1本のGrok動画（効果音のみ）をセリフの長さに合わせて編集する。
使い方: python3 assemble3.py            -> out3/cNN.mp4 を全部作り、out3/pageNN.mp4 と out3/051_anime_full_v3.mp4 をつなぐ
"""
import subprocess, json, os, sys
W = '/home/claude/work/anime/'
V = W + 'voice/'
CL = W + 'cl3/'
OUT = W + 'out3/'
os.makedirs(OUT, exist_ok=True)
LEAD, GAP, TAIL = 0.25, 0.15, 0.35
TEMPO = {'i': 1.1, 'n': 1.1, 'd': 1.05}
MAXSLOW = 1.25

# cut: (silent_len or None, [(voice, subtitle, kind), ...], {'pause_before': {idx: sec}})
CUTS = {
 1: (1.3, []), 2: (None, [('p1_a_obachan_tanto_v4', '今日から、検査の担当ね', 'd')]),
 3: (None, [('p1_b_inner', '（検査…まさか、試すのか）', 'i'), ('p1_c_narr', '想像だけが、先走る。', 'n')]),
 4: (1.5, []), 5: (None, [('p2_a_obachan', '1個残らず、電気を流して穴を探すのよ', 'd')]),
 6: (None, [('p2_b_inner', '（人間の出番、ゼロ）', 'i'), ('p2_c_narr', '試すのは、人じゃなくて機械。', 'n')]),
 7: (1.3, []), 8: (None, [('p3_a_partA', '今晩、肉じゃがにするわ', 'd'), ('p3_b_partB', '孫がね、歩いたのよ', 'd')]),
 9: (None, [('p3_c_inner', '（下ネタ、1回も出ない）', 'i'), ('p3_d_narr', '話題は、晩ごはんと孫。', 'n')]),
 10: (1.8, []), 11: (None, [('p4_a_obachan', '18リットル入らないと、不合格', 'd')]),
 12: (None, [('p4_b_inner', '（灯油のポリタンク1個分…）', 'i'), ('p4_c_narr', 'みんなが思うより、ずっと強い。', 'n')]),
 13: (1.8, []), 14: (None, [('p5_a_obachan_v4', '数え間違えたら、大変よ', 'd')]),
 15: (None, [('p5_b_inner', '（足りない1個が、誰かの夜を左右する）', 'i'), ('p5_c_narr', '責任が、重い。', 'n')]),
 16: (None, [('p6_a_friend', 'ねえ、試したりするの？', 'd')]),
 17: (None, [('p6_b_honoka', '型と、電気と、ぬるま湯', 'd')]),
 18: (None, [('p6_c_narr', '誰も、信じてくれない。', 'n')]),
 19: (2.0, []), 20: (1.8, []),
 21: (None, [('p7_a_inner', '（…うちのラインの）', 'i'), ('p7_b_narr', '売り場で、品質管理してしまう。', 'n')]),
 22: (None, [('p8_a_mom_v2', 'どこの工場で働いてるの？', 'd')]),
 23: (None, [('p8_b_honoka', '…ゴム製品の', 'd')]),
 24: (None, [('p8_c_mom_v2', '長靴？', 'd'), ('p8_d_honoka', '…まあ、そんな感じ', 'd'), ('p8_e_narr', '嘘は、ついていない。', 'n')]),
 25: (1.8, []), 26: (None, [('p9_a_obachan_v4', 'うちの製品はね、何も起きないのが一番の成功なのよ', 'd')]),
 27: (None, [('p9_b_narr', '深い。たぶん。', 'n')]),
 28: (None, [('p10_a_husband', 'これって、破れたりしない？', 'd')]),
 29: (None, [('p10_b_honoka_rush', [('まず、全部の製品に電気を流す検査があって', 0.16, 3.84), ('型にかぶせて、ぬるま湯につけて', 3.84, 6.19), ('穴があったら、自動ではじかれるの', 6.36, 7.96), ('あと破裂試験。18リットル入らないと不合格', 7.96, 10.52), ('灯油のポリタンク1個分ね', 10.75, 11.82), ('だから財布に入れっぱなしとかが一番ダメで…', 11.82, 13.52)], 'd')]),
 30: (None, [('p10_c_honoka', 'あとね、使用期限っていうのがあって…', 'd'), ('p10_d_narr', '説明しすぎて、今夜も何も起きなかった。', 'n')]),
}
PAUSE = {30: {1: 1.2}}   # cut30: 夫の寝息を聞かせる間
OLD_SRC = {1: ('src/page01.mp4', 0.0), 4: ('src/page02.mp4', 0.0), 7: ('src/page03.mp4', 0.0), 10: ('src/page04.mp4', 0.0)}

def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

ASS_HEAD = '''[Script Info]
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

MINSLOW = {29: 0.6}

def build_cut(n):
    silent, lines = CUTS[n]
    items = []; t = LEAD
    for i, (v, sub, k) in enumerate(lines):
        t += PAUSE.get(n, {}).get(i, 0)
        d = dur(V + v + '.mp3') / TEMPO[k]
        items.append((V + v + '.mp3', t, d, sub, k)); t += d + GAP
    L = silent if silent else t - GAP + TAIL
    # source
    clip = CL + f'051c_{n:02d}.mp4'
    if os.path.exists(clip):
        src, s0 = clip, 0.15
    else:
        src, s0 = OLD_SRC[n]; src = W + src
    D = dur(src) - s0 - 0.05
    slow = min(max(L / D, MINSLOW.get(n, 1.0)), MAXSLOW)   # 29は早回しで全部使う
    freeze = max(0.0, L - D * slow)
    vf = (f'[0:v]trim={s0:.3f}:{s0 + D:.3f},setpts=(PTS-STARTPTS)*{slow:.4f},scale=1280:720,fps=24,setsar=1,'
          f'tpad=stop_mode=clone:stop_duration={freeze + 0.1:.3f},trim=0:{L:.3f}')
    ass = ASS_HEAD
    for f, st, d, sub, k in items:
        if isinstance(sub, list) and sub and isinstance(sub[0], tuple):   # 音声の中の時刻つき
            for s_, a_, b_ in sub:
                ass += f'Dialogue: 0,{ts(st + a_ / TEMPO[k])},{ts(st + b_ / TEMPO[k] + 0.1)},{k},,0,0,0,,{s_}\n'
        elif isinstance(sub, list):   # 長いセリフを文字数で分ける
            tot = sum(len(s) for s in sub); x = st
            for s in sub:
                dd = d * len(s) / tot
                ass += f'Dialogue: 0,{ts(x)},{ts(x + dd)},{k},,0,0,0,,{s}\n'; x += dd
        else:
            ass += f'Dialogue: 0,{ts(st)},{ts(min(st + d + 0.15, L))},{k},,0,0,0,,{sub}\n'
    af = OUT + f'c{n:02d}.ass'; open(af, 'w').write(ass)
    vf += f',ass={af}[v];'
    fc = vf + f'[0:a]atrim={s0:.3f}:{s0 + L:.3f},asetpts=PTS-STARTPTS,volume=0.55,apad=whole_dur={L:.3f}[bg];'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', src]; ins = '[bg]'
    for j, (f, st, d, s, k) in enumerate(items, 1):
        cmd += ['-i', f]; ms = int(st * 1000)
        fc += f'[{j}:a]aresample=48000,atempo={TEMPO[k]},volume={1.0 if k == "n" else 1.15},adelay={ms}|{ms}[a{j}];'; ins += f'[a{j}]'
    fc += f'{ins}amix=inputs={len(items) + 1}:duration=first:normalize=0,aresample=48000,loudnorm=I=-16:TP=-1.5[a]'
    out = OUT + f'c{n:02d}.mp4'
    cmd += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{L:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out]
    subprocess.run(cmd, check=True)
    return dict(cut=n, page=(n - 1) // 3 + 1, koma=(n - 1) % 3 + 1, len=round(L, 2), slow=round(slow, 3), freeze=round(freeze, 2),
                src=os.path.basename(src), lines=[[s if isinstance(s, str) else '／'.join(x[0] if isinstance(x, tuple) else x for x in s), k] for _, _, _, s, k in items])

def concat(files, out, crf=22):
    lst = OUT + 'list.txt'
    open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf),
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)

if __name__ == '__main__':
    cuts = [int(x) for x in sys.argv[1:]] or list(range(1, 31))
    meta = []
    for n in cuts:
        m = build_cut(n); meta.append(m); print(json.dumps(m, ensure_ascii=False))
    json.dump(meta, open(OUT + 'meta.json', 'w'), ensure_ascii=False, indent=1)
