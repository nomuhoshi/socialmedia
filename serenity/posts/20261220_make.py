# -*- coding: utf-8 -*-
# 20261220 批次（AQ/AR）封面与拼图。用法：在 serenity 目录运行 python3 posts/20261220_make.py
import sys; sys.path.insert(0,'tools')
from PIL import Image
import make_cover
U='/mnt/user-data/uploads/'
W,H=1273,716; TOP=20; BOTTOM=125
def canvas(): return Image.new('RGB',(W,H),'black')
def place_row(imgs,gap,height=None,maxw=None):
    c=canvas(); avail_h=H-TOP-BOTTOM
    ims=[Image.open(U+f).convert('RGB') for f in imgs]
    # 统一缩放到同一宽度或同一高度
    h=min(avail_h, height or avail_h)
    tot=lambda hh: sum(int(i.width*hh/i.height) for i in ims)+gap*(len(ims)-1)
    while tot(h)>W-40: h-=2
    ims=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
    x=(W-(sum(i.width for i in ims)+gap*(len(ims)-1)))//2
    y=TOP+(avail_h-h)//2
    for i in ims: c.paste(i,(x,y)); x+=i.width+gap
    return c
def place_one(f,w):
    c=canvas(); i=Image.open(U+f).convert('RGB'); avail_h=H-TOP-BOTTOM
    h=int(i.height*w/i.width)
    if h>avail_h: w=int(w*avail_h/h); h=avail_h
    i=i.resize((w,h),Image.LANCZOS); c.paste(i,((W-w)//2,TOP+(avail_h-h)//2)); return c
d1='posts/20261220_aq_engineai_flip/'; d2='posts/20261220_ar_lidar_scurve/'
make_cover.make("20261219 10:19","人形机器人空翻三周",d1+'01_cover.png')
make_cover.make("20261219 12:48","激光雷达的S曲线",d2+'01_cover.png')
# AQ 拼图1：视频预览 + 九帧；拼图2：EngineAI 官方帖

place_one('b2552361-image.jpg',1015).save(d1+'02_collage.png')
place_one('c0595b91-image.jpg',1015).save(d1+'03_collage.png')
place_one('abb0703b-image.jpg',1120).save(d1+'04_collage.png')
place_one('19d82730-image.jpg',868).save(d2+'02_collage.png')
