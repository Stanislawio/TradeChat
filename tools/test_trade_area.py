"""Verify automatic search on a synthetic inventory, shelf and two trade panels."""
import re
from pathlib import Path
src = (Path(__file__).resolve().parents[1]/'gifts.py').read_text(encoding='utf8')
for start,end in [('def count_mask','_COUNT_FONT='),('def trade_origin','def single_preview'),('def grid_item','def grid_slots')]:
    exec(src[src.index(start):src.index(end)])

def frame(trade=False,partner=False,shelf=False,offset=0,covered=False,hidden=None):
    raw=bytearray(bytes((33,33,33,0))*1440*1200)
    def paint(x,y,w,h,color=(0,0,0,0)):
        for j in range(y,y+h):
            pos=4*(1440*j+x)
            raw[pos:pos+4*w]=bytes(color)*w
    def gift(x,y):
        paint(x,y,149,77)
        paint(x+1,y+1,147,75,(82,75,40,0))
        paint(x+5,y+75,138,1,(180,180,180,0))
        paint(x+121,y+6,20,9,(210,210,210,0))
    gift(787,280)
    if trade:
        for top in (251,658):
            for col in (83,675):paint(col+offset,top,1,260)
            paint(83+offset,top-41,592,36,(51,51,51,0))
            if covered:
                paint(675+offset,top,1,260,(90,90,90,0))
                for c in (305,453):paint(c+offset,top-41,1,36,(28,28,28,0))
        gift(83+offset,251)
        if partner:gift(231+offset,658)
    if shelf:
        for col in (107,699):paint(col+offset,280,1,638)
        gift(107+offset,280)
        gift(107+offset,660)
    if hidden:paint(75,hidden-41,620,302,(85,85,85,0))
    origin=trade_origin(raw[1::4],1440,1200)
    if hidden:assert origin is False
    elif trade:assert origin
    else:assert origin is None
    return [(k[4],k[5],k[6]) for k in find_gifts(raw,1440,1200,origin) or ()]

assert frame()==[('Справа',787,280)]
for shift in (0,-9,5):
    assert not frame(True,offset=shift)
    assert frame(True,True,offset=shift)==[('Предложение игрока',231+shift,658)]
    assert sorted(frame(shelf=True,offset=shift))==[('Полка',107+shift,280),('Полка',107+shift,660),('Справа',787,280)]
assert frame(True,True,covered=True)==[('Предложение игрока',231,658)]

for top in (251,658):
    assert not frame(True, True, hidden=top)
