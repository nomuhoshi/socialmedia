# -*- coding: utf-8 -*-
# 20261226 批次（AV）封面与拼图。本批无原帖截图：按帖子全文排成"文字卡"（非截图），用户有真截图时可替换 02..04_collage.png。
# 用法：在 serenity 目录运行 python3 posts/20261226_make.py
import sys, os; sys.path.insert(0,'tools')
from PIL import Image, ImageDraw, ImageFont
import make_cover
W,H=1273,716; TOP=20; BOTTOM=125; AV=H-TOP-BOTTOM
F='/usr/share/fonts/opentype/inter/Inter-Regular.otf'; FB='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def wrap(d,text,font,maxw):
    out=[];line=''
    for w in text.split(' '):
        t=(line+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def card(blocks,name,handle,when,stats=None,width=1180,fs=24,pad=26,gap=14,height=None):
    f=ImageFont.truetype(F,fs); fb=ImageFont.truetype(FB,fs); fs2=ImageFont.truetype(F,fs-4)
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10)))
    lines=[]
    for b in blocks:
        if b is None: lines.append(None); continue
        lines+= [(l,) for l in wrap(tmp,b,f,width-2*pad)]; lines.append(None)
    lh=int(fs*1.38); hh=int(fs*2.6)
    h=pad+hh+sum((gap if l is None else lh) for l in lines)+(int(fs*2.2) if stats else 0)+pad//2
    im=Image.new('RGB',(width,h),(22,24,28)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,width-1,h-1],outline=(60,64,70),width=2)
    d.text((pad,pad),name,font=fb,fill=(240,240,240)); d.text((pad+d.textlength(name+'  ',font=fb),pad+3),handle+'  ·  '+when,font=fs2,fill=(130,135,142))
    y=pad+hh
    for l in lines:
        if l is None: y+=gap
        else: d.text((pad,y),l[0],font=f,fill=(235,235,235)); y+=lh
    if stats: d.text((pad,y+6),stats,font=fs2,fill=(130,135,142))
    return im
def page(cards,gap=24):
    c=Image.new('RGB',(W,H),'black'); tw=sum(i.width for i in cards)+gap*(len(cards)-1)
    h=max(i.height for i in cards)
    if h>AV or tw>W-40:
        s=min(AV/h,(W-40-gap*(len(cards)-1))/sum(i.width for i in cards))
        cards=[i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS) for i in cards]; tw=sum(i.width for i in cards)+gap*(len(cards)-1); h=max(i.height for i in cards)
    x=(W-tw)//2; y=TOP+(AV-h)//2
    for i in cards: c.paste(i,(x,y)); x+=i.width+gap
    return c
d='posts/20261226_av_klingelnberg/'; os.makedirs(d,exist_ok=True)
make_cover.make("20261225 09:59","瑞士齿轮厂私有化",d+'01_cover.png')
N='Serenity'; Hd='@aleabitoreddit'
p1=["I think it's actually pretty disgusting Klingelnberg ($KLIN) is likely taken private at a $128M valuation.",
"It's a hidden Swiss supplier I've found that likely maps to Unitree, AgiBot, and the humanoid industry.",
"And one of the names I silently saved for next year... but will just raise awareness now.",
"But TLDR, Klingelnberg gets mapped to:",
"-> Anhui Xiaoxiao (Unitree supplier)  -> Zhongda Leader (AGIbot supplier)  -> Possibly Newstart (AGIbot planetary reducer supplier)  -> Jiangyin SAT (precision gear-cutting tools)  -> Fengli (Precision gears and humanoid reducers)  -> Wanliyang (robot reducers)"]
p2=["So you get precision equipment upstream exposure to the humanoid industry, trading below book value, while their company reaches an inflection point.",
"In light of recent export controls, I'll just point this out since I don't think it's obvious yet:",
"-> You can have equipment demand come from \"Auto industry\" and EVs.",
"But it's probably getting repurposed for downstream frontier humanoid industry development for stuff like planetary reducers.",
"Regardless, very important company, just posting some research I did and personal opinions (no positions)."]
page([card(p1,N,Hd,'2026-12-25 09:59 JST',fs=25)]).save(d+'02_collage.png')
page([card(p2,N,Hd,'2026-12-25 09:59 JST',stats='186,584 Views   67 Replies   30 Reposts   621 Likes   314 Bookmarks',fs=25)]).save(d+'03_collage.png')
c1=card(["Oh yes, and here is the wild part. It went public in 2018 at 53 francs a share. The offer to take it private is 12.50. That's 76% less, and only about 22% above where it traded the day before."],'StochAlpha','@StochAlpha','2026-12-25 10:01 JST',stats='7,572 Views   1 Reply   5 Likes',width=560,fs=24)
c2=card(["I would like to apologize and reword \"disgusting\" to \"disappointing\". I just post thoughts as they come.",
"But yeah, it's disappointing to see a majority stakeholder group take a company private at the point... for a 22% premium after a major drawdown; the moment is reaches it's inflection.",
"This was my first reaction since shareholders probably wouldn't get much say on the price or final decision, since the take private offer was from a ~67% owner consortium."],N,Hd,'2026-12-25 10:27 JST',stats='11,786 Views   6 Replies   29 Likes   3 Bookmarks',width=600,fs=22)
page([c1,c2]).save(d+'04_collage.png')
