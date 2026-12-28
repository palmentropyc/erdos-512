"""Theorem 3 for Beatty sets tested numerically: (norm - (4/pi^2) M)/log R stays in a fixed window for the R tested (Theorem 3 does not say that it is bounded below). Control: with the constant 4/pi^2 replaced by 8/pi^2 it must not."""
import sys, numpy as np
from math import log, pi
from fractions import Fraction
from beatty import *
bad = 0; J = int(sys.argv[1]) if len(sys.argv) > 1 else 20
for name, cf in SLOPES.items():
    a, _ = indicator(cf, Fraction(1, 3), 2**J); row = []; con = []
    for j in range(6, J+1):
        R = 2**j; v = l1(a[:R]); m = 4/pi**2*M(cf, R); row.append((v-m)/log(R)); con.append((v-2*m)/log(R))
    ok = -.5 < min(row) and max(row) < 1; bad += not ok
    print('ok   ' if ok else 'FAIL ', '%-7s' % name, '(norm-main)/log R from %.3f to %.3f, at 2^%d %.3f;  norm %.3f, main %.3f, (16/pi^4)L %.3f, norm/log^2 R %.4f' % (min(row), max(row), J, row[-1], v, m, 16/pi**4*L(cf, R), v/log(R)**2))
    if name == 'golden': c = min(con) <= -.5; bad += not c; print('      control, constant doubled: down to %.3f  %s' % (min(con), 'noticed' if c else 'NOT NOTICED'))
print('16/pi^4 = %.4f, 8/pi^4 = %.4f, 4/pi^4 = %.4f' % (16/pi**4, 8/pi**4, 4/pi**4))
sys.exit(int(bad > 0))
