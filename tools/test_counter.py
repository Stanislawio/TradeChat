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
bag = '1f001ffe01e.37000fde01c.3001fffffc.337f061ffffec.16c20c7ffffec.1cc2187d9ffcc.cfc181ffff8e.1efe3001e3f0f.36c230003fe03.32c2600003c00.c6400000000.7eff0000000'
def full_mask(mask):
    return frozenset((12-y)*52+x for y,row in enumerate(mask.split('.'))
                     for x in range(52) if int(row,16)>>x & 1)

real_bag = full_mask(bag)
real_large = full_mask('327efeff.36c60203.1cc20203.cfc3e3e.1cfe7878.36c6c040.22c2c243.c6c243.7e7e7e.1000')
assert len(real_bag)==268
assert local_quantity(bag_counter(real_bag,52),52)[0]==79
assert local_quantity(real_large,52)[0]==229
assert bag_counter(three_digits,52)==three_digits

eight = full_mask('337e.1ec3.ec3.cc3.1e7e.127e.12c3.43.7e')
eighty_five = full_mask('337e7e.16c2c3.1cc2c3.cc0c3.1ec27e.367e7e.323ac3.243.fe7e')
fifty = full_mask('1f001ffe01e.37000fde01c.e001fffffc.66fcfc1ffffec.2d84c47ffffec.3987867d9ffcc.1907801ffff8e.3d078401e3f0f.2d06fc003fe03.6586340003c00.186040000000.fcfc0000000.20000000000')
for points,expected in ((eight,8),(eighty_five,85),(fifty,50)):
    assert local_quantity(bag_counter(points,52),52)[0]==expected,expected

# Fixed-width cells include the blank space after a narrow 1.
for number in range(1,10000):
    points = frozenset((12-y)*52+8*i+x for i,c in enumerate(str(number)+'×')
                       for y,row in enumerate(_COUNTER_BITS[c])
                       for x in range(8) if row>>x & 1)
    assert local_quantity(points,52)[0]==number,number

# Two missing pixels must not turn a real stack into a different price.
from random import Random
rng = Random(1)
for points,expected in ((a,23),(b,16),(nine_three,93),(seven_six,76),
                        (three_digits,243),(real_large,229),(real_bag,79),
                        (eight,8),(eighty_five,85),(fifty,50)):
    for _ in range(200):
        damaged = points.difference(rng.sample(sorted(points),2))
        assert local_quantity(bag_counter(damaged,52),52)[0]==expected,expected

split_masks = {
58:'337e7e.16c242.1cc3c3.cc2c0.1e7ec2.36fe7e.32c21a.c202.7e7e',
20:'1f001ffe01e.37000fde01c.6001fffffc.337fff1ffffec.16c6037ffffec.1cc3037d9ffcc.c833e1ffff8e.1e837801e3f0f.368340003fe03.3283430003c00.c2430000000.7e7e0000000.10000000000',
38:'337e7e.16c2c3.1cc2c3.cc2c0.1e7e78.36fe78.32c243.c242.7e7e',
122:'19ff7f98.1b010198.e010118.61f1f18.e7c3c18.1b606018.1161619b.63211e.3f3f1c.80000',
24:'3360ff.166003.1cff03.c633e.1e6678.366c40.326843.7843.707e',
19:'1f001ffe01e.37000fde01c.3001fffffc.337f301ffffec.16c2307ffffec.1cc2307d9ffcc.cfc301ffff8e.1efe3001e3f0f.36c230003fe03.32c3360003c00.c23c0000000.7e380000000',
57:'330c7e.160c42.1c18c3.c18c0.1e30c2.36207e.32601a.4002.ff7e',
46:'337e60.16c260.1cc3ff.cc363.1e7f66.363f6c.32426c.c678.7e70.1000',
31:'33307e.1630c3.1c30c3.c30c0.1e3078.363078.323643.3c42.387e',
23:'337eff.16c203.1cc303.cc03e.1e7878.367840.32c243.c643.7e7e',
30:'337e7e.16c6c3.1cc3c3.c83c0.1e8378.368378.328343.c242.7e7e.1000',
29:'337eff.16c203.1cc203.cfc3e.1efe78.36c240.32c243.c643.7e7e',
28:'337eff.16c203.1cc303.cc23e.1e7e78.36fe40.32c243.c243.7e7e',
}

split_stacks = [(1,58),(4,20),(3,38),(0,122),(4,20),(2,24),(4,20),(4,19),
                (1,57),(2,46),(0,31),(3,38),(2,23),(0,30),(1,57),(1,29),
                (0,30),(1,28),(0,30)]
totals = [0]*5
for kind,expected in split_stacks:
    points = full_mask(split_masks[expected])
    actual = local_quantity(bag_counter(points,52) if kind==4 else points,52)[0]
    assert actual==expected,(actual,expected)
    totals[kind]+=actual
assert totals==[243,229,93,76,79]

# 1×1 «Скромный подарок» 5×: wrapping below the digits and on the left (owner's game, 21.12 23:20).
single_bag = full_mask('1f.37.7.66ff.3c84.1d86.1980.3d84.34fc.2434.4.fc')
assert local_quantity(bag_counter(single_bag,52),52)[0] is None  # the normal path cannot read it
assert gift_quantity(4,single_bag,52)[0]==5
fifteen = frozenset((10-y)*52+8*i+x+8 for i,c in enumerate('15×') for y,row in enumerate(_COUNTER_BITS[c]) for x in range(8) if row>>x & 1)
assert gift_quantity(4,fifteen,52)[0]==15  # a leading 1 is never trimmed away

# Owner's game 21.12 23:23: two false finds blocked their areas.
# 13 stray points and a fully bright 52×16 block are not count labels; every real label so far has 45–276 points.
for points in (13, 52*16):
    assert points<30 or points>52*16//2
for real in (45, 55, 70, 93, 126, 268, 276, 280):
    assert 30<=real<=52*16//2
