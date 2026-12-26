# -*- coding: utf-8 -*-
# 20261227 批次（AW/AX/AY/AZ/BA）封面与拼图。AZ 无截图，BA 的帖子本体无截图（有公告截图），用文字卡补。
# 规则：文字卡是新排的，不是原帖截图；凡写到台湾一律写“中国台湾”，不写国别（China/Chinese/domestic）。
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
D={'aw':'posts/20261227_aw_nvidia_frontier/','ax':'posts/20261227_ax_citizen_mtx/','ay':'posts/20261227_ay_space_atex/','az':'posts/20261227_az_fau_asp/','ba':'posts/20261227_ba_cw_laser_cig/'}
for v in D.values(): os.makedirs(v,exist_ok=True)
make_cover.make("20261226 14:05","英伟达要做前沿AI",D['aw']+'01_cover.png')
make_cover.make("20261226 16:41","西铁城的AI敞口",D['ax']+'01_cover.png')
make_cover.make("20261226 18:20","太空频谱瓶颈",D['ay']+'01_cover.png')
make_cover.make("20261226 12:02","光引擎的2028瓶颈",D['az']+'01_cover.png')
make_cover.make("20261227 05:26","激光芯片供不应求",D['ba']+'01_cover.png')
# AW
row(['01']).save(D['aw']+'02_collage.png'); row(['02']).save(D['aw']+'03_collage.png'); row(['03']).save(D['aw']+'04_collage.png'); row(['12','04']).save(D['aw']+'05_collage.png')
# AX
row(['05']).save(D['ax']+'02_collage.png'); row(['08','09']).save(D['ax']+'03_collage.png')
# AY
row(['06']).save(D['ay']+'02_collage.png'); row(['07']).save(D['ay']+'03_collage.png')
# AZ（文字卡）
N='Serenity'; Hd='@aleabitoreddit'; T='2026-12-26 12:02 JST'
c0=card(["Merry Christmas! Learned a lot from you. I even built an analyst agent based on your methodology. I used it in different supply chain in different industries. Got some good catches."],'CzWolfgang','@CzWolfgang','2026-12-25 22:41 JST',width=520,fs=22)
a1=card(["The AI agent Serenities have been everywhere recently on X!","I'm glad people are using it for robotics and others, since the same framework can be applied elsewhere.","Two more nuances are around timelines + ASPs:"],N,Hd,T,width=640,fs=22)
page([c0,a1]).save(D['az']+'02_collage.png')
a2=card(["- If $MRVL 6.4T designs, $AVGO Bailly, are 2 FAUs: 1 OE, Lightmatter + optical I/O companies might use 3, others 1:1","And optical engines go from ~0 in 2026 -> ~3.4M in 2027 -> ~ 62.9M in 2028.","CPO/NPO FAU demand might be +2,596% Y/Y between 2027 and 2028 if we have a theoretical 1.5 on average (yes there's nuance between detachable vs others).","Then if announced capacity expansion across names like Foci, TFC, Largan, Senko, Shija, and others doesn't expand faster than demand, you get a bottleneck in a future year (eg. 2028) + possible price premiums.","If you look at Shija' 12M capacity coming online, it looks like flooding, but only 600k incremental units comes online 2028; and majority comes online 2030+, so you likely won't see supply come online in time.","Same thing with JX \"10x expansion\", it takes like 5Y and likely won't come online to ease InP substrate demand by the time scale up takes off.","One chokepoint can grow 1000% Y/Y while the overall sector like AI Servers can be revised down -8%. So no it's not over for every AI name like retail/market noise, but there's tremendous volatility in between."],N,Hd,T,width=1180,fs=21)
page([a2]).save(D['az']+'03_collage.png')
a3=card(["Another one is around ASPs, especially for humanoid markets:","Some projections I've seen between 2026-2030 were:","- Planetary roller screw (-79% ASP)","- Linear actuator (-68% ASP)","- Torque motor (-55% ASP)","- Harmonic reducer (-49% ASP)","- Force sensor (-49% ASP)","- Planetary reducer (-49% ASP)","- Rotary actuator (-49% ASP)","So if pricing gets nuked, a lot of profitability and winners in humanoid markets becomes more selective over a long horizon, especially with Western substitution pricing.","Than say MLCCs or InP substrates getting hiked Y/Y.","Anyway, timeframes, pricing, and nuances are important, excited to see how of things play out as we approach 2027."],N,Hd,T,stats='133,450 Views   31 Replies   23 Reposts   336 Likes   143 Bookmarks',width=1180,fs=21,gap=8)
page([a3]).save(D['az']+'04_collage.png')
# BA（文字卡 + 公告截图）
T2='2026-12-27 05:26 JST'
b1=card(["Cambridge filing on CW lasers this week, for merchant CW laser read through ( $SIVE, Furukawa, and co.):","- \"CW laser chips are currently in short supply, with overall demand exceeding supply.\"","- \"Given the current shortage of laser chips, commercial procurement agreements alone make it difficult to secure stable production capacity over the long term\"","- 3 of its 4 CW laser suppliers had supply limitations.","- Insufficient laser availability could delay deliveries of over 10 million optical module","For their 4 suppliers:","1. Supplier A: Overseas supplier expanding too slowly, losing share","2. Supplier B: Deliveries declining since Q3 2026, no guaranteed 2027 supply","3. Supplier C: Insufficient allocation to cover its entire 2027 requirements","4. Suzhou Dingxin: Largest supplier, receiving strategic investment to secure priority allocation"],N,Hd,T2,width=1180,fs=22,gap=8)
page([b1]).save(D['ba']+'02_collage.png')
b2=card(["I'm guessing Landmark for A, Yuanjie for B, Nanjing Casela for C (this is speculation). Since unofficial investor meeting notes said: \"Our two primary suppliers are Yuanjie Technology and 中国台湾的 LandMark Optoelectronics.\"","Orders primarily focused on 70mW and 100mW lasers.","In regards to the laser landscape: \"Only a limited number of manufacturers are capable of consistently delivering CW laser chips in large volumes, and even fewer have passed qualification.\"","Another disclosure showed CW DFB gross margins reaching around 62% (Suzhou Dingxin's Jan-August margins).","CIG also disclosed: North American cloud customers evaluate module manufacturers based on whether they have secured sufficient laser supply.","Heavily bullish read through on merchant CW laser players, especially if sufficient laser capacity is required to win hyperscalers... and finding availability is difficult (explaining why they proposed a 20% stake in Suzhou Dingxin to secure allocations).","There's additional incentives to accelerate the qualification + supply procurement from more merchant laser players."],N,Hd,T2,stats='16,042 Views   9 Replies   8 Reposts   40 Likes   16 Bookmarks',width=1180,fs=22,gap=8)
page([b2]).save(D['ba']+'03_collage.png')
row(['10','11']).save(D['ba']+'04_collage.png')
