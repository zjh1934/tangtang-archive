# -*- coding: utf-8 -*-
"""R089 交付前现写现跑：核本轮中间产出文件，齐了再交。"""
import glob, re, sys
from pathlib import Path
from PIL import Image

R = Path('/data/workspace/round/r089')
checks = []
def chk(name, cond, extra=''):
    checks.append((name, bool(cond), extra))

h = sorted(glob.glob(str(R/'02_手写稿/*.md')))
chk('四条手写稿', len(h)==4, '%d'%len(h))
f = sorted(glob.glob(str(R/'04_定稿/*.md')))
chk('四条定稿', len(f)==4, '%d'%len(f))
neg=[]
for p in f:
    s=Path(p).read_text(encoding='utf-8')
    neg += [m.group() for m in re.finditer(r'[^。；，\n]{0,18}[不没别无非未免莫][^。；，\n]{0,18}',s) if '无名' not in m.group()]
chk('定稿全正面零负面', len(neg)==0, str(neg[:3]))
w1=R/'01_第一波研究员_设计回执.md'; w2=R/'03_第二波研究员_审提示词稿回执.md'; w3=R/'07_第三波作家_回执文章.md'
chk('三波回执各一份', all(p.exists() and p.stat().st_size>500 for p in [w1,w2,w3]))
chk('第一波联网查证', 'http' in w1.read_text(encoding='utf-8'))
chk('第二波逐句改法', '改 `' in w2.read_text(encoding='utf-8'))
chk('作家四段即停', w3.read_text(encoding='utf-8').count('## ')>=4 and '就停在这儿' in w3.read_text(encoding='utf-8'))
wh=R/'06_四段短私语.md'
chk('四段短私语', len(re.findall(r'^\d\. ',wh.read_text(encoding='utf-8'),flags=re.M))==4)
pol=R/'08_改好的正文.md'
chk('两稿文章各留各的', w3.exists() and pol.exists() and w3.read_text(encoding='utf-8')!=pol.read_text(encoding='utf-8'))
chk('正文第一行即第一句', pol.read_text(encoding='utf-8').split('\n')[0].startswith('你在电梯厅那儿说'))
imgs=sorted(glob.glob(str(R/'05_成图/*.png')))
ok=len(imgs)==4; sizes=[]
for p in imgs:
    try: sizes.append(Image.open(p).size)
    except Exception: ok=False
chk('四张成图', ok, str(sizes))
links=R/'06_直链/四张图片直链.md'
urls=re.findall(r'http://yb\.woa\.com/\S+',links.read_text(encoding='utf-8')) if links.exists() else []
chk('四条图片直链', len(urls)==4, str(len(urls)))
chk('问题留痕', (R/'09_问题留痕.md').exists())
chk('根与场景', (R/'00_根_一句话与场景.md').exists())
bases=['bases/01_costume_clean.png','bases/02_face_lock.png','bases/sketch1_stand.png',
       'bases/sketch2_sit.png','bases/sketch3_lean.png','bases/sketch4_kneel.png']
chk('三张底图与四张线稿', all((R/p).exists() for p in bases))
a=R/'archive/rounds/20261130cq_garage-v'
chk('归档四图四稿', all((a/x).exists() for x in ['01_front.png','02_side.png','03_seat.png','04_close.png',
    '01_front.md','02_side.md','03_seat.md','04_close.md','manifest.json','README.md','本轮清单.md']))
chk('extras 全套', all((a/'extras'/x).exists() for x in ['00_根_一句话与场景.md',
    '01_第一波研究员_设计回执.md','03_第二波研究员_审提示词稿回执.md',
    '07_第三波作家_回执文章.md','08_改好的正文.md','09_问题留痕.md','06_四段短私语.md']))
chk('本轮清单', (R/'archive/本轮清单.md').exists())
chk('首页重建五件', all((R/'archive'/x).exists() and (R/'archive'/x).stat().st_size>100
    for x in ['README.md','ARCHIVE.md','GALLERY.md','docs/data.json','docs/index.html']))
pushlog=R/'assets/push_log.txt'
chk('归档已推送', pushlog.exists() and 'PUSHED' in pushlog.read_text(encoding='utf-8'))

for name,ok,extra in checks:
    print(('[OK]  ' if ok else '[MISS]')+name+(('  '+extra) if extra else ''))
n=sum(1 for _,o,_ in checks if o)
print('\n核对结果：%d/%d 项齐备'%(n,len(checks)))
sys.exit(0 if n==len(checks) else 1)
