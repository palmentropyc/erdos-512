"""Theorem 3 for the sawtooth psi tested numerically: N(R) = L1 norm of sum_{n<=R} psi(n w + x0) e(n theta), main term (4/pi^2) M(R) with |b_h| = 1/(2 pi |h|).
Control: for slopes with two wide gaps, the formula (2/pi^3)(log^2 R - log^2(R/Q_N)), without the sum over the earlier gaps, must be noticed as too large."""
import sys, numpy as np
from math import log, pi
from fractions import Fraction
from beatty import *
def M_saw(cf, R):
    s = 0.; lo = 0
    for q in denominators(cf):
        if q > R: break
        hi = q//4
        if hi > lo: s += (1/(pi*np.arange(lo+1, hi+1))).sum()*log(R/q); lo = hi
    return s
def saw(cf, x0, R):
    w = omega(cf); D = w.denominator*x0.denominator; x = x0.numerator*w.denominator; s = w.numerator*x0.denominator
    return np.array([((x+n*s) % D)/D-.5 for n in range(1, R+1)])
if __name__ == '__main__':
    bad = 0; J = int(sys.argv[1]) if len(sys.argv) > 1 else 19
    WIDE = {'wide1': [1024, 512]+[1]*40, 'wide2': [2048, 256]+[1]*40}
    for name, cf in list(SLOPES.items())+list(WIDE.items()):
        a = saw(cf, Fraction(2, 7), 2**J+2**(J-3)); Q = denominators(cf); row = []; alt = []
        for R in [2**j for j in range(6, J+1)]+[len(a)]:
            v = l1(a[:R]); QN = max(q for q in Q if q <= R)
            row.append((v-4/pi**2*M_saw(cf, R))/log(R)); alt.append((v-2/pi**3*(log(R)**2-log(R/QN)**2))/log(R))
        ok = -.3 < min(row) and max(row) < .6; bad += not ok
        print('ok   ' if ok else 'FAIL ', '%-7s' % name, '(norm-main)/log R from %.3f to %.3f, last %.3f;  norm %.3f, (4/pi^3)L %.3f, without the earlier gaps %.3f' % (min(row), max(row), row[-1], v, 4/pi**3*L(cf, R), 2/pi**3*(log(R)**2-log(R/QN)**2)))
        if name in WIDE: c = alt[-1] < -.1; bad += not c; print('      control, earlier gaps left out: %.3f  %s' % (alt[-1], 'noticed' if c else 'NOT NOTICED'))
    sys.exit(int(bad > 0))
