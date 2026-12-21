"""Simulate the last partially visible 2x2 inventory tile on a 1440x1200 screen."""
import re
from pathlib import Path
src = (Path(__file__).resolve().parents[1]/'gifts.py').read_text(encoding='utf8')
for start,end in [('def count_mask','_COUNT_FONT='),('def find_gifts','def single_preview'),('def grid_item','def grid_slots')]:
    exec(src[src.index(start):src.index(end)])

def frame(offset=6, divider=False, gift=True, origin=(787,812)):
    raw = bytearray(bytes((32,32,32,0))*1440*1200)
    x,y = origin[0]+74*offset,origin[1]
    def paint(left,top,width,height,color=(0,0,0,0)):
        for j in range(top,top+height):
            pos=4*((y+j)*1440+x+left)
            raw[pos:pos+4*width]=bytes(color)*width
    paint(0,0,149,1)
    for col in (0,148):paint(col,0,1,106)
    if gift:
        paint(28,53,92,53,(83,83,80,0))
        paint(39,53,16,53,(40,49,15,0))
    if divider:paint(74,0,1,106)
    for row,line in enumerate('337eff.16c203.1cc203.cfc3e.1efe78.36c240.32c243.c643.7e7e'.split('.')):
        for col in range(22):
            if int(line,16)>>col&1:paint(122+col,15-row,1,1,(210,210,210,0))
    return find_gifts(raw,1440,1200) or ()

for col in range(7):
    keys=frame(col)
    assert len(keys)==1 and keys[0][0]==1 and keys[0][5:]==(787+74*col,812),keys
assert not frame(divider=True)
assert not frame(gift=False)

for y,region in [(403,'Слева вверху'),(810,'Слева внизу')]:
    for col in range(7):
        keys=frame(col,origin=(83,y))
        assert len(keys)==1 and keys[0][4:]==(region,83+74*col,y),keys
    assert not frame(divider=True,origin=(83,y))
    assert not frame(gift=False,origin=(83,y))
