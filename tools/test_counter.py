"""Replay in-game counter masks without starting Tk or Windows OCR."""
from pathlib import Path

source = (Path(__file__).resolve().parents[1] / 'gifts.py').read_text(encoding='utf8')
exec(source[source.index('_COUNT_FONT='):source.index('def quantity_images')])

def decode(mask):
    return frozenset((12-y)*52+x+20 for y,row in enumerate(mask.split('.'))
                     for x in range(32) if int(row,16) & (1<<x))

a = decode('337eff.16c203.1cc303.cc03e.1e7878.367840.32c243.c643.7e7e')
b = decode('19bf18.b6118.e6198.66198.f3f98.1b1f98.19211b.631e.3f1c.800')
assert (len(a),len(b)) == (93,89)
for points,expected in ((a,23),(b,16)):
    for shift in (-10,0,5):
        assert local_quantity(frozenset(i+shift for i in points),52)[0] == expected

# Exchange the leading digits without changing the trailing digits or suffix.
assert local_quantity({i for i in a if i%52>=28} | {i for i in b if i%52<27},52)[0] == 13
assert local_quantity({i+1 for i in b if i%52>=27} | {i for i in a if i%52<28},52)[0] == 26

nine_three = decode('337e7e.16c263.1cc2c2.cc0fc.1e78fe.3678c3.32c2c3.c6c3.7e7e')
seven_six = decode('337e06.16c20c.1cc318.cc318.1e7f30.363f30.324260.c640.7eff.1000')
three_digits = decode('327e60ff.36c66003.1cc2ff03.cc0633e.1c786678.36f06c40.22c66843.c67843.7c707e.100000')
for points,expected in ((nine_three,93),(seven_six,76),(three_digits,243)):
    assert local_quantity(points,52)[0] == expected, expected

# Recombine captured glyphs for the two stacks without logged masks.
nine_x = {i+8 for i in nine_three if i%52<28} | {i for i in nine_three if i%52>=36}
seven_nine = nine_x | {i for i in seven_six if i%52<28}
two = {i for i in a if i%52<28}
two_two_nine = two | {i+8 for i in two | nine_x}
assert local_quantity(seven_nine,52)[0] == 79
assert local_quantity(two_two_nine,52)[0] == 229
