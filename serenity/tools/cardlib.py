# -*- coding: utf-8 -*-
# 20261227 批次（AW/AX/AY/AZ/BA）封面与拼图。AZ 无截图，BA 的帖子本体无截图（有公告截图），用文字卡补。
# 规则：文字卡是新排的，不是原帖截图；凡写到台湾一律写“中国台湾”，不写国别（China/Chinese/domestic）。
# 共用：文字卡/拼图函数（从 20261227_make.py 抽出）
# 用法：在 serenity 目录运行 python3 posts/20261227_make.py（附件见 /mnt/user-data/uploads/）
import sys, os; sys.path.insert(0,'tools')
from PIL import Image, ImageDraw, ImageFont
import make_cover
U='/mnt/user-data/uploads/'
W,H=1273,716; TOP=20; BOTTOM=125; AV=H-TOP-BOTTOM
F='/usr/share/fonts/opentype/inter/Inter-Regular.otf'; FB='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
IMG={'01':'b7675cb7-image.jpg','02':'43a310f0-image.jpg','03':'47353b27-image.jpg','04':'5451d5cd-image.jpg','05':'283cdf07-image.jpg','06':'1f069150-image.jpg','07':'eb4a6919-image.jpg','08':'15d7d588-image.png','09':'c8a7993f-image.jpg','10':'f0413c63-image.png','11':'5979f670-image.jpg','12':'f9eabbdd-image.jpg'}
import glob
CJK=(glob.glob('/usr/share/fonts/**/NotoSansCJK-Regular.ttc',recursive=True) or glob.glob('/usr/share/fonts/**/NotoSansCJK*Regular*',recursive=True) or [None])[0]
def _cjk(ch): return '\u2e80'<=ch<='\u9fff' or '\uff00'<=ch<='\uffef' or '\u3000'<=ch<='\u303f'
def tlen(d,t,f):
    # 混排宽度：CJK 字符用 Noto Sans CJK，其余用 Inter
    cf=ImageFont.truetype(CJK,f.size) if CJK else f
    return sum(d.textlength(c,font=(cf if _cjk(c) else f)) for c in t)
def tdraw(d,xy,t,f,fill):
    cf=ImageFont.truetype(CJK,f.size) if CJK else f
    x,y=xy
    for c in t:
        ff=cf if _cjk(c) else f
        d.text((x,y),c,font=ff,fill=fill); x+=d.textlength(c,font=ff)
def canvas(): return Image.new('RGB',(W,H),'black')
def row(keys,gap=24,h=AV):
    ims=[Image.open(U+IMG[k]).convert('RGB') for k in keys]
    tot=lambda hh: sum(int(i.width*hh/i.height) for i in ims)+gap*(len(ims)-1)
    while tot(h)>W-40: h-=2
    ims=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
    c=canvas(); x=(W-(sum(i.width for i in ims)+gap*(len(ims)-1)))//2
    for i in ims: c.paste(i,(x,TOP+(AV-h)//2)); x+=i.width+gap
    return c
def one(k,w=1180): return row([k],h=AV) if True else None
def wrap(d,text,font,maxw):
    out=[];line=''
    for w in text.split(' '):
        t=(line+' '+w).strip()
        if tlen(d,t,font)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def card(blocks,name,handle,when,stats=None,width=1180,fs=24,pad=26,gap=14):
    f=ImageFont.truetype(F,fs); fb=ImageFont.truetype(FB,fs); f2=ImageFont.truetype(F,fs-4)
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10))); lines=[]
    for b in blocks:
        lines+=[(l,) for l in wrap(tmp,b,f,width-2*pad)]; lines.append(None)
    lh=int(fs*1.38); hh=int(fs*2.6)
    h=pad+hh+sum((gap if l is None else lh) for l in lines)+(int(fs*2.2) if stats else 0)+pad//2
    im=Image.new('RGB',(width,h),(22,24,28)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,width-1,h-1],outline=(60,64,70),width=2)
    d.text((pad,pad),name,font=fb,fill=(240,240,240)); d.text((pad+d.textlength(name+'  ',font=fb),pad+3),handle+'  ·  '+when,font=f2,fill=(130,135,142))
    y=pad+hh
    for l in lines:
        if l is None: y+=gap
        else: tdraw(d,(pad,y),l[0],f,(235,235,235)); y+=lh
    if stats: d.text((pad,y+6),stats,font=f2,fill=(130,135,142))
    return im
def page(cards,gap=24):
    c=canvas(); tw=sum(i.width for i in cards)+gap*(len(cards)-1); h=max(i.height for i in cards)
    if h>AV or tw>W-40:
        s=min(AV/h,(W-40-gap*(len(cards)-1))/sum(i.width for i in cards))
        cards=[i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS) for i in cards]; tw=sum(i.width for i in cards)+gap*(len(cards)-1); h=max(i.height for i in cards)
    x=(W-tw)//2; y=TOP+(AV-h)//2
    for i in cards: c.paste(i,(x,y)); x+=i.width+gap
    return c
