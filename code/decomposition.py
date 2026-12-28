"""Proposition 3 tested numerically: norm of E = f_R - sum b_h K_rho(h)(. - h w), divided by log R. Control: the phases of b_h are altered."""
import sys, numpy as np
from math import log, pi
from fractions import Fraction
from beatty import *
def main_seq(cf, beta, R, alter=False):
    a, x = indicator(cf, beta, R); wf = float(omega(cf)); out = wf*u(1, R).astype(complex); lo = 0
    for q in denominators(cf):
        if q > R: break
        hi = q//4
        if hi > lo:
            s = np.zeros(R)
            for i in range(lo+1, hi+1, 256):
                h = np.arange(i, min(hi+1, i+256)); s += (2*np.sin(pi*h*wf)/(pi*h)*np.cos(2*pi*np.outer(x, h)-(0 if alter else pi)*h*wf)).sum(1)
            out += s*u(q, R); lo = hi
    return a, out
bad = 0; LIM = 2.0
for name in SLOPES:
    row = []
    for j in (6, 8, 10, 12, 14):
        for b in (Fraction(1, 3), Fraction(-22, 7)):
            a, m = main_seq(SLOPES[name], b, 2**j); row.append(l1(a-m)/log(2**j))
    ok = max(row) <= LIM; bad += not ok; print('ok   ' if ok else 'FAIL ', '%-7s' % name, 'E/log R:', ' '.join('%.3f' % r for r in row))
a, m = main_seq(SLOPES['golden'], Fraction(1, 3), 2**14, True); r = l1(a-m)/log(2**14); a, m = main_seq(SLOPES['golden'], Fraction(1, 3), 2**14); r0 = l1(a-m)/log(2**14)
ok = r > 3*r0; bad += not ok; print('control, altered phases: E/log R = %.3f against %.3f  %s' % (r, r0, 'noticed' if ok else 'NOT NOTICED'))
sys.exit(int(bad > 0))
