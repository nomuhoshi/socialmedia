# -*- coding: utf-8 -*-
# 20261230 批次（BD）。文字卡规则见 CLAUDE.md（台湾写中国台湾，不写国别）；header 完整显示，宽度不小于 560。
# 用法：在 serenity 目录运行 python3 posts/20261230_make.py
import sys; sys.path.insert(0,'tools')
from cardlib import *
import make_cover
IMG['d1']='5d7a3da6-image.jpg'; IMG['d2']='b832c686-image.png'
D='posts/20261230_bd_sive_2027/'
N='Serenity'; H='@aleabitoreddit'; T='2026-12-30 00:30 JST'
make_cover.make("20261230 00:30","暴跌后的最爱",D+'01_cover.png')
c1=card(["$SIVE and Ayar are my favorite public-private optical pair over a longer timeframe as well.","I think Western CW DFB laser + optical I/O companies will be a major theme for 2027.","As for a certain public laser company with a -80% drawdown past 6 months, my thesis involves a:"],N,H,T,stats='116,135 Views   66 Replies   49 Reposts   686 Likes   224 Bookmarks',width=1100,fs=26,gap=12)
page([c1]).save(D+'02_collage.png')
q=card(["Had Gemini Neon run 1,000,000 simulations on the 10-year AI optical & photonic market from 2026 to 2036.","The #1 Asymmetric Return Multiple was $SIVE in 31% of paths."],'investDurr','@investdurr','2026-12-29 10:02 JST',width=620,fs=22)
sim=Image.open(U+IMG['d2']).convert('RGB')
page([sim,q]).save(D+'03_collage.png')
row(['d1']).save(D+'04_collage.png')
t1=card(["1. $440m MC laser company","2. $1.5B-$2B illustrative annual revenue annual revenue (off 100mW lasers blended) from their expansion plan","3. Internal laser expansion funded by institutions at 57 SEK, price is somehow 13 SEK now after optical/AI selloff.","4. Multi-year bottleneck visibility (4B+ CW laser demand projections into 2031, Sivers comes online with ~300M)","5. Going through validation/evaluation/qualification cycle with hyperscaler + their supply chain, T1 optical module player, $JBL, 6-9 optical module players.","6. Distribution through WT (massive player); $GFS reference laser design, CPO upside in 2028 from Ayar, O-NET, $POET, Seminex and other players.","7. Hyperscalers + optical module players are actively trying to secure lower range CW laser capacity left and right (see Amazon, Cambridge recently), with CIG flagging shortages in merchant players.","8. $STM flags Western laser sourcing as #1, #2, #3 priority for hyperscalers.","9. Now has 100mW laser purchase orders, so start of laser ramp.","10. Significant capacity allocation discussions underway (with Hyperscaler and T1 optical module player)."],N,H,T,width=1180,fs=21,gap=7)
page([t1]).save(D+'05_collage.png')
t2=card(["It's a qualification game, and industry bottlenecks increase those odds immensely.","So pretty asymmetrical setup to me personally entering 2027, as CW lasers demand go from 133M lasers -> 4.071B CW unit demand into 2031.","Even at 50% utilization, that translates to ~$750M-$1B in annual laser revenue.","If they can demonstrate scale toward those volumes, a multibillion-dollar valuation becomes plausible to me, even in a bad macro climate (and we'll see after that).","NFA but this personally feels like $AAOI in 2025 in terms of the large capability ambitions vs. demand... before whopping revenue guidance in 2026.","But this time around, without the serial ATM usage weighing down on valuations (Sivers CEO heavily putting in his own capital buying shares).","$SIVE is my favorite optical long for 2027, and excited to see how this plays out."],N,H,T,width=1180,fs=22,gap=9)
page([t2]).save(D+'06_collage.png')
h=card(["@aleabitoreddit What would currently be your second favourite public optical company Serenity?"],'David Hall','@halldj00','2026-12-30 00:55 JST',width=600,fs=22)
a=card(["@halldj00 Probably $SIVE then $COHR then $TSEM as the three.","Honorable mentions to $AXTI, $SOI, $IQE, Win Semi and the optical supply chains I've posted research on.","I think markets really misunderestand the parabolic growth curve for photonics relative to AI server shipments."],N,H,'2026-12-30 01:03 JST',stats='8,797 Views   9 Replies   8 Reposts   96 Likes   36 Bookmarks',width=620,fs=22)
page([h,a]).save(D+'07_collage.png')
