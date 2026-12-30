# -*- coding: utf-8 -*-
# 20261231 批次（BE/BF）。BE 的新闻卡与作者卡按规则略去了涉及出口管制/地区的句子（见 文案.md 去敏感）；文字卡完整显示。
# 用法：在 serenity 目录运行 python3 posts/20261231_make.py
import sys; sys.path.insert(0,'tools')
from cardlib import *
import make_cover
IMG['s2']='9b2894b0-image.jpg'
D1='posts/20261231_be_shaz_neocloud/'; D2='posts/20261231_bf_nbis_sive_thoughts/'
N='Serenity'; H='@aleabitoreddit'
make_cover.make("20261230 23:12","新云的GPU合同",D1+'01_cover.png')
make_cover.make("20261230 22:17","高贝塔的两个押注",D2+'01_cover.png')
# BE
Nh=('News','Sharon AI press release','2026-12-30 (excerpt)')
n1=card(["Sharon AI signs $920M GPU contract","Sharon AI Holdings Inc. (NASDAQ: SHAZ) announced a 4.75-year agreement with a U.S.-based AI company for approximately 10.6 megawatts of GPU compute capacity, valued at roughly $920 million in total contract value, according to a press release dated Dec. 30, 2026.","The contract averages $193 million annually, or approximately $18.2 million per megawatt per year. The customer is required to prepay 25% of the total contract value, approximately $230 million. Sharon AI said it expects to apply that prepayment toward senior debt on the GPU cluster serving the customer."],*Nh,stats='Source: Sharon AI press release, Dec. 30, 2026 (excerpt)',width=1180,fs=26,gap=12)
page([n1]).save(D1+'02_collage.png')
n2=card(["... the company's total contract value declined from $9.6 billion across 129 megawatts, reported Nov. 16, to $8.9 billion as of Dec. 30. New and amended agreements, including the $920 million contract, have added over $2.5 billion in total contract value to partially offset the reduction from terminated contracts.","If it were to sign new five-year agreements for an additional 27 megawatts at the new contract's average annual rate, total contract value could reach approximately $11.36 billion. The company cautioned that this scenario does not represent signed business or guidance."],*Nh,stats='Source: Sharon AI press release, Dec. 30, 2026 (excerpt, ... = omitted)',width=1180,fs=26,gap=12)
page([n2]).save(D1+'06_collage.png')
T='2026-12-30 23:12 JST'
a1=card(["I always enjoy looking at $NBIS / Neocloud read throughs from other companies...","Today $SHAZ signs $920M GPU contract for 10.6 MW Over 4.75Y with AI customer.","Apparently this was recontacted at higher pricing... if I had to do some math from the leading candidate, maybe +21% increase ($15M -> $18.2M/MW).","From the $15M/MW Global Technology Company contract worth $950M..."],N,H,T,width=1180,fs=25,gap=12)
page([a1]).save(D1+'03_collage.png')
row(['s2']).save(D1+'04_collage.png')
a2=card(["... But $SHAZ did show that ...: Neoclouds able to secure 5Y commitments at roughly the same pricing as November and even better economics than previously.","Elon also clarified GPU rental prices are increasing significantly for large blocks of GPUs with high quality networking.","And then reportedly planned $250B worth of Nvidia GPU purchases... so I think economics for neoclouds will be validated in the long run."],N,H,T,stats='118,075 Views   60 Replies   22 Reposts   479 Likes   107 Bookmarks',width=1180,fs=25,gap=12)
page([a2]).save(D1+'05_collage.png')
# BF
q=card(["@aleabitoreddit @woo10 Hello boss, at these price levels, would you keep companies such as Micron and Nebius in your portfolio, or just add in $SIVE which has the most upside potential ?","Would be happy to have your fresh view on these plays, thanks"],'B3A7R1X','@B38B37','2026-12-30 21:26 JST',width=470,fs=20)
T2='2026-12-30 22:17 JST'
r1=card(["Can't give advice but just a random train of thoughts:","- $NBIS is very volatile bet on the next $AMZN hyperscaler (with core business like AWS, Avride, Clickhouse, etc).","- $SIVE is a very, very, very volatile bet on the next $LITE.","And they're both really high-beta to AI and probably a multi-year journey.","The fun nuance is I think qualification cycle + smaller players like Sivers are more diversified away from AI capex cycles, since they only need to capture a fraction of incumbent volume to make it work.","Current bottlenecks accelerates qualifications, but you'd need to weigh in with execution risks."],N,H,T2,width=730,fs=20,gap=7)
page([q,r1]).save(D2+'02_collage.png')
r2=card(["Again NFA, but Photonics (especially CW lasers) generally is seeing acceleration despite AI server + capex projections moderating, so I personally like the idea of diversifying across the supply chain too (I've mentioned $TSEM as foundry, $COHR, $SMTC and others before).","Nebius is more high beta to compute... Recontracted compute rates keep going up, they're finding ways to finance like 100%+ capex prepayments, models keep getting more efficient. Lot of uncertainty.","There's a lot of debate/noise about economics here, but all I will say the highest signal is that $SPCX would not be pouring a projected $250B into $NVDA GPUs if Elon didn't find neocloud economics super compelling."],N,H,T2,width=1180,fs=23,gap=10)
page([r2]).save(D2+'03_collage.png')
r3=card(["$MU is more memory trade durability. I still think Samsung Electronics gives more flexibility in the durability argument from lower P/E ratios.","I'm still a fan memory, but it's hard to see them hiking further given hyperscalers have a hard time spending more.","And obviously stuff like $AMZN, $GOOGL, $TSM, $AVGO, are more sleep easy at night type longs but it's hard to see markets giving TSM really high forward multiples at $1.7T valuations.","Maybe smaller non-AI adjacent stuff like $SE is interesting, stuff like $CRCL after the crash too."],N,H,T2,width=1180,fs=23,gap=10)
page([r3]).save(D2+'04_collage.png')
r4=card(["Up to you on portfolio construction that's just my view,","I'm personally fine tolerating volatility but I have a really positive view on stuff like $NBIS, $SIVE. Stuff outside AI trade too like $RKLB.","I think high beta names usually perform worse under rate hikes/macro stress, especially with current EOY tax harvesting, but directionally outperform over longer periods of time depending on the name. SO take that into account","long train of thoughts, I'd love to spend more time to replying to comments like yours but too many followers recently lol"],N,H,T2,stats='9,699 Views   7 Replies   3 Reposts   91 Likes   34 Bookmarks',width=1180,fs=23,gap=10)
page([r4]).save(D2+'05_collage.png')
