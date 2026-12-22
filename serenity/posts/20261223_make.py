# -*- coding: utf-8 -*-
# 20261223 批次（AS/AT/AU）封面与拼图。用法：在 serenity 目录运行 python3 posts/20261223_make.py
import sys; sys.path.insert(0,'tools')
from PIL import Image
import make_cover
U='/mnt/user-data/uploads/'
W,H=1273,716; TOP=20; BOTTOM=125
AV=H-TOP-BOTTOM
def canvas(): return Image.new('RGB',(W,H),'black')
def place_row(files,gap=24):
    ims=[Image.open(U+f).convert('RGB') for f in files]; h=AV
    tot=lambda hh: sum(int(i.width*hh/i.height) for i in ims)+gap*(len(ims)-1)
    while tot(h)>W-40: h-=2
    ims=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
    c=canvas(); x=(W-(sum(i.width for i in ims)+gap*(len(ims)-1)))//2
    for i in ims: c.paste(i,(x,TOP+(AV-h)//2)); x+=i.width+gap
    return c
def place_one(f,w=1180):
    i=Image.open(U+f).convert('RGB'); h=int(i.height*w/i.width)
    if h>AV: w=int(w*AV/h); h=AV
    i=i.resize((w,h),Image.LANCZOS); c=canvas(); c.paste(i,((W-w)//2,TOP+(AV-h)//2)); return c
d={'as':'posts/20261223_as_sive_wt_order/','at':'posts/20261223_at_ibiden_2035/','au':'posts/20261223_au_aglt_171/'}
import os
for k in d: os.makedirs(d[k],exist_ok=True)
make_cover.make("20261222 16:46","WT下单激光器",d['as']+'01_cover.png')
make_cover.make("20261222 18:06","Ibiden产能近售罄",d['at']+'01_cover.png')
make_cover.make("20261223 02:35","AGLT月涨171%",d['au']+'01_cover.png')
place_one('6db54df9-image.jpg').save(d['as']+'02_collage.png')
place_one('ca4be554-image.jpg').save(d['as']+'03_collage.png')
place_row(['55c56785-image.jpg','c2c3646d-image.jpg']).save(d['at']+'02_collage.png')
place_one('3aa46dc3-image.jpg',1000).save(d['au']+'02_collage.png')
