"""Theorem 3 tested on differences: for a slope with one large partial quotient, between two convergent denominators R after it the main term (4/pi^2) M(R)
grows much more than the lower-order terms, so (difference of the norms)/(difference of the main terms) sees the constant 4/pi^2.
Must lie in [0.9, 1.1] (lower-order terms move the ratio by up to 7 per cent here); control: with the main constant multiplied by 1.3 it must not. The idea and the first slope come from the review."""
import sys
from math import log, pi
from fractions import Fraction
from beatty import *
from sawtooth import M_saw, saw
bad = 0
for name, cf in (('5000', [1, 2, 3, 5000]+[1]*40), ('3000', [2, 5, 3000]+[2]*40)):
    Q = denominators(cf); big = next(i for i in range(len(Q)) if Q[i+1] > 1000*Q[i])+1; R = [q for q in Q[big:] if q < 1.8e6]
    seqs = (('Beatty  ', indicator(cf, Fraction(1, 7), R[-1])[0], M), ('sawtooth', saw(cf, Fraction(3, 11), R[-1]), M_saw))
    for lab, a, main in seqs:
        n = [l1(a[:r]) for r in R]; m = [4/pi**2*main(cf, r) for r in R]; q = (n[-1]-n[0])/(m[-1]-m[0]); ok = abs(q-1) <= .1; c = abs(q/1.3-1) > .1; bad += (not ok)+(not c)
        print('ok   ' if ok else 'FAIL ', name, lab, 'R = %d to %d: main term grows by %.3f, norm by %.3f, ratio %.4f; norm - main from %.3f to %.3f; control, constant times 1.3: ratio %.4f %s' % (R[0], R[-1], m[-1]-m[0], n[-1]-n[0], q, n[0]-m[0], n[-1]-m[-1], q/1.3, 'refused' if c else 'NOT REFUSED'), flush=True)
sys.exit(int(bad > 0))
