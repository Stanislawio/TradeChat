"""Replay in-game counter masks without starting Tk or Windows OCR."""
from pathlib import Path

source = (Path(__file__).resolve().parents[1] / 'gifts.py').read_text(encoding='utf8')
exec(source[source.index('_COUNT_FONT='):source.index('def quantity_images')])

def decode(mask):
    return frozenset((12-y)*52+x+20 for y,row in enumerate(mask.split('.'))
                     for x in range(28) if int(row,16) & (1<<x))

a = decode('337eff.16c203.1cc303.cc03e.1e7878.367840.32c243.c643.7e7e')
b = decode('19bf18.b6118.e6198.66198.f3f98.1b1f98.19211b.631e.3f1c.800')
assert (len(a),len(b)) == (93,89)
for points,expected in ((a,23),(b,16)):
    for shift in (-10,0,5):
        assert local_quantity(frozenset(i+shift for i in points),52)[0] == expected

# Exchange the leading digits without changing the trailing digits or suffix.
assert local_quantity({i for i in a if i%52>=28} | {i for i in b if i%52<27},52)[0] == 13
assert local_quantity({i+1 for i in b if i%52>=27} | {i for i in a if i%52<28},52)[0] == 26
