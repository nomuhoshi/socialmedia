# -*- coding: utf-8 -*-
# 20261229 批次（BB/BC）。BB 无配图，用文字卡；BC 用 2 张截图 + 文字卡。文字卡规则见 CLAUDE.md（台湾写中国台湾，不写国别）。
# 用法：在 serenity 目录运行 python3 posts/20261229_make.py
import sys; sys.path.insert(0,'tools')
from cardlib import *
import make_cover
IMG['c1']='c3c6c23c-image.jpg'; IMG['c2']='7d3cc424-image.jpg'
D1='posts/20261229_bb_optical_asp/'; D2='posts/20261229_bc_cuba_beneficiaries/'
N='Serenity'; H='@aleabitoreddit'
make_cover.make("20261229 01:30","光模块在涨价",D1+'01_cover.png')
make_cover.make("20261228 17:57","古巴受益名单",D2+'01_cover.png')
# BB 文字卡
T='2026-12-29 01:30 JST'
b1=card(["Soo, while Trump is busy airstriking Cuba... optical demand from $COHR to $LITE continues to look like the early midst of a supercycle, with:","- 800G optical transceiver ASPs hiked: +10%","- 1.6T ASPs hiked: +25% to 30%","from some module manufactures (source: Shanghai Securities News).","Those hikes are pretty big... especially when everyone's modeling in transceiver prices dropping over time.","$MRVL and $AVGO DSPs were cited a current bottlenecks (Marvell 60–70% share, Broadcom 20-30% for high-end DSP markets).","For DSP shortages, $AAOI gave some clarity and that DSP bottlenecks would resolve dramatically Q1-Q2 next year.","Stating \"customer willingness to qualify additional suppliers\" + that there would be more DSPs suppliers outside of the 2 currently."],N,H,T,width=1180,fs=22,gap=9)
b2=card(["Upstream laser shortages like Furukawa, $SIVE appear to be the most structurally durable multi-year bottleneck here; Cambridge this week cited 3/4 laser vendors insufficient laser availability.","And then the urgent need to take equity state in new laser companies to prevent optical module delivery delays for 2027, 2028, 2029, etc.","Just educational for 6 major components:","- DSP","- Driver","- TIA","- PD (Photodetector)","- Lasers/modulators (I like lasers the most)","- MCU/PMIC: Microcontrollers and power management integrated circuits"],N,H,T,width=1180,fs=22,gap=9)
b3=card(["- \"Due to component shortages, manufacturers have had to prioritize deliveries to major customers. This has affected distribution channels, driving up prices for urgent orders.","Additional empahsis on this statement:","\"Despite some cloud service providers revising their capital expenditure forecasts downward, demand for optical transceivers continues to grow\"","I'm sure EOY tax harvesting dynamics + indiscriminate thematic selloff influences things a bit more","But I wonder when markets will realize optical demand looks parabolic in the face of overall AI capex projections moderating."],N,H,T,stats='115,035 Views   44 Replies   49 Reposts   591 Likes   209 Bookmarks',width=1180,fs=22,gap=9)
page([b1]).save(D1+'02_collage.png'); page([b2]).save(D1+'03_collage.png'); page([b3]).save(D1+'04_collage.png')
# BC
n0=card(["Guess like the US is taking over Cuba now"],N,H,'2026-12-28 16:35 JST',stats='261,973 Views   57 Replies   589 Likes',width=540,fs=22)
news=Image.open(U+IMG['c2']).convert('RGB'); news=news.resize((600,int(news.height*600/news.width)),Image.LANCZOS)
page([news,n0]).save(D2+'02_collage.png')
e0=card(["he's already threatening a much bigger one if Cuba responds"],'wallstreet.exe','@Eris838','2026-12-28 16:43 JST',width=500,fs=22)
r0=card(["I think it's part of a broader strategy to force regime change:","Dec 11th: NYT reported Washington was pressuring Cuba's senior leadership to accept exile in Turkey.","Dec 24th: NYT reported Pentagon was developing options for a \"warning shot\" intended to force Cuban leaders back into negotiations.","Dec 28th: strikes Cuban military infrastructure and Trump declares that its dictatorship should not be allowed to stand.","CNN said no further strikes were planned? Probably different strategy than Venezuela"],N,H,'2026-12-28 16:57 JST',stats='11,597 Views   5 Replies   0 Reposts   32 Likes',width=660,fs=22)
page([e0,r0]).save(D2+'03_collage.png')
mA=card(["So I'm sure everyone's wondering: Who benefits if US forces regime change in Cuba?","1. $S.TO: \"Cuba's largest foreign investor\" with lot of distressed nickel, cobalt and electricity assets.","2. $SEB (infrastructure serving Cuba) for shipping routes. And a few more... For example:","Sherritt owns distressed Cuban exposure through nickel, cobalt and electricity assets. eg:","- 50% of the Moa nickel-cobalt JV (finished cobalt prod was = to ~34% of ~US cobalt consumption in 2025)","- 1/3 of Energas, 506 MW of installed electricity generation capacity"],N,H,'2026-12-28 17:57 JST',width=1180,fs=23,gap=10)
page([mA]).save(D2+'04_collage.png')
row(['c1']).save(D2+'05_collage.png')
mB=card(["With $SEB (infrastructure serving Cuba) for shipping routes, you have:","From January–October 2026 they had 99.95% disparity:","- $1.307B exports to Cuba in 2026","- $600k back.","Normalizing two-way trade and returning cargo capacity (that was typically embargoed) could unlock revenue for shipping routes."],N,H,'2026-12-28 17:57 JST',width=1180,fs=23,gap=10)
page([mB]).save(D2+'06_collage.png')
m2=card(["3. $MTZ: Electrical grid reconstruction","Founded by Cuban exile leader, signed agreements to help the reconstruction of Venezuela's electric system.","Chairman discussing often discussing rebuilding Cuba, so there might be renewed revenue contracts after regime change.","4. $NCLH: Potential reopening of Cuba to American cruise tourism.","Everyone likes cruise ships, and there's a lot of jokes on X already about American tourists visiting.","5. $XOM, $CVX - for potential ~4.1B barrels of offshore oil","I just do this thought exercise for fun, some of these have heavily dilution risk, not advice.","The biggest things the embargo blocks are American tourism, Cuban cigars, and nickel and cobalt apparently.","I'm sure most people are looking at Cuban cigars for fun now."],N,H,'2026-12-28 17:57 JST',stats='164,996 Views   51 Replies   33 Reposts   518 Likes   267 Bookmarks',width=1180,fs=22,gap=9)
page([m2]).save(D2+'07_collage.png')
