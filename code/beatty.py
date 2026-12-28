"""Common functions: exact Beatty sets for slopes given by a finite continued fraction, L1 norms by FFT, the main terms L(R), M(R)."""
import numpy as np
from fractions import Fraction
from math import log, pi
SLOPES = {  # partial quotients of w = 1/alpha = [0; a1, a2, ...]; the last denominator is far above every R used
    'golden': [1, 1] + [1]*60, 'sqrt2': [1] + [2]*40, 'e-like': [1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, 1, 1, 10, 1, 1, 12, 1, 1, 14, 1, 1, 16],
    'gap3': [2, 30, 3000, 2] + [1]*40, 'gap4': [2, 2, 2, 20000] + [1]*40, 'gap5': [1, 2, 60, 100000] + [1]*40, 'small': [25, 3, 7] + [1]*45, 'large': [1, 30] + [2]*30}
def convergents(cf):
    p0, q0, p1, q1 = 1, 0, 0, 1; out = [(0, 1)]
    for a in cf: p0, p1 = p1, a*p1+p0; q0, q1 = q1, a*q1+q0; out.append((p1, q1))
    return out
def denominators(cf): return sorted(set(q for _, q in convergents(cf)))
def omega(cf): p, q = convergents(cf)[-1]; return Fraction(p, q)
def residues(cf, beta, R):
    """integers X_n with beta*w - n*w = X_n/D mod 1, n = 1..R, exact"""
    w = omega(cf); D = w.denominator*beta.denominator
    x = (beta.numerator*w.numerator) % D; s = w.numerator*beta.denominator
    return [(x-n*s) % D for n in range(1, R+1)], D, w.numerator*beta.denominator
def indicator(cf, beta, R):
    X, D, W = residues(cf, beta, R); return np.array([x < W for x in X], dtype=float), np.array([x/D for x in X])
def l1(a, over=8):
    M = 1
    while M < over*len(a): M *= 2
    return float(np.abs(np.fft.fft(a, M)).mean())
def L(cf, R):
    Q = denominators(cf); s = 0.
    for q, q1 in zip(Q, Q[1:]):
        if q < R: s += log(q)*log(min(q1, R)/q)
    return s
def coeff_abs(cf, h):  # |b_h| for an integer array h >= 1
    p, q = next((p, q) for p, q in convergents(cf) if q > 10**9)      # w mod errors 1e-18*h
    r = (h.astype(object)*p) % q; return np.abs(np.sin(pi*np.array(r/q, dtype=float)))/(pi*h)
def M(cf, R):
    s = float(omega(cf))*log(R); lo = 0
    for q in denominators(cf):
        if q > R: break
        hi = q//4
        if hi > lo: s += 2*coeff_abs(cf, np.arange(lo+1, hi+1)).sum()*log(R/q); lo = hi
    return s
def phi(t):
    t = np.clip(2*np.asarray(t, dtype=float)-1, 0, 1); a = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-9)), 0); b = np.where(t < 1, np.exp(-1/np.maximum(1-t, 1e-9)), 0); return a/(a+b)
def u(rho, R): t = np.arange(1, R+1); return phi(t/rho)*phi((R+1-t)/rho)
