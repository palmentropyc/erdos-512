"""Exact and finite checks: (1) membership test against floor(alpha*m+beta) for quadratic irrationals; (2) the Fourier coefficients (2.2);
(3) the separation (3.1) and the two lower bounds for ||m w|| used for Y."""
import sys, numpy as np
from math import isqrt, pi
from fractions import Fraction
from beatty import *
bad = 0
def rep(name, ok, info=''):
    global bad; bad += not ok; print(('ok    ' if ok else 'FAIL  ')+name, info)
# (1) alpha = (1+sqrt5)/2 : w = [0;1,1,1,...] ; alpha = sqrt2 : w = [0;1,2,2,...]; beta = j/7
def fl(num_a, d, den, m, b):  # floor( m*(num_a+sqrt d)/den + b ), exact, b a Fraction
    A = m*num_a*b.denominator+b.numerator*den; B = m*b.denominator; r = isqrt(B*B*d) if m >= 0 else -isqrt(B*B*d)-1
    return (A+r)//(den*b.denominator)
for name, (na, d, de) in {'golden': (1, 5, 2), 'sqrt2': (0, 2, 1)}.items():
    for b in (Fraction(0), Fraction(3, 7), Fraction(-19, 7), Fraction(1, 3)):
        R = 20000; S = {fl(na, d, de, m, b) for m in range(-10, R+10)}
        a, _ = indicator(SLOPES[name], b, R); rep('membership %s beta=%s' % (name, b), all((n in S) == bool(a[n-1]) for n in range(1, R+1)))
# (2)
worst = 0.
for name, cf in SLOPES.items():
    w = omega(cf)
    for p, q in convergents(cf):
        if q > 3000: break
        for x0 in (Fraction(0), Fraction(5, 13), Fraction(8, 11)):
            F = np.array([(x0-Fraction(n*p, q)) % 1 < w for n in range(q)], dtype=float)
            m = np.arange(-((q-1)//2), q//2+1); Fh = np.array([(F*np.exp(2j*pi*((k*p*np.arange(q)) % q)/q)).mean() for k in m])
            wf = float(w); mm = np.where(m == 0, 1, m); c = np.where(m == 0, wf, np.exp(-1j*pi*m*wf)*np.sin(pi*mm*wf)/(pi*mm))
            worst = max(worst, float(q*np.abs(Fh-c*np.exp(2j*pi*m*float(x0))).max()))
rep('(2.2): q*|F^(m)-c_m e(m x0)| <= 10', worst <= 10, 'largest %.3f' % worst)
# (3)
def nrm(x): x %= 1; return min(x, 1-x)
ok1 = ok2 = ok3 = True
for name, cf in SLOPES.items():
    w = omega(cf); C = convergents(cf); C = [c for i, c in enumerate(C) if i+1 == len(C) or C[i+1][1] != c[1]]
    for (a, q), (a1, q1) in zip(C, C[1:]):
        if q1 > 20000: ms = [m for m in list(range(1, 3000))+[j*q for j in range(1, 60)] if m <= q1//2]
        else: ms = range(1, q1//2+1)
        if q1 > 10**8: break
        for m in ms:
            n = nrm(m*w); ok1 &= 2*q1*n >= 1
            if m % q == 0: ok2 &= n == (m//q)*nrm(q*w) and 2*q1*n >= m//q
            else: ok3 &= 2*n >= nrm(Fraction(m*a, q))
rep('separation (3.1)', ok1); rep('multiples of q', ok2); rep('other m', ok3)
sys.exit(int(bad > 0))
