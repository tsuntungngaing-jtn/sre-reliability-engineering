"""Deterministic arithmetic only; not a service admission engine."""
import math
from fractions import Fraction

def _num(x):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x):
        raise ValueError('finite numeric input required')
    return Fraction(str(x))

def availability(up,down):
    u,d=_num(up),_num(down)
    if min(u,d)<0 or u+d==0: raise ValueError('invalid durations')
    return float(u/(u+d))

def _counts(good,eligible):
    if type(good) is not int or type(eligible) is not int or not 0<=good<=eligible or eligible<=0:
        raise ValueError('invalid event counts')
    return Fraction(good,eligible)

def yield_fraction(good,eligible): return float(_counts(good,eligible))

def _target(slo):
    s=_num(slo)
    if not 0<=s<=1: raise ValueError('target must be a fraction in [0,1]')
    return s

def error_budget(slo): return float(1-_target(slo))

def consumption(good,eligible,slo):
    b=1-_target(slo)
    if b==0: raise ValueError('zero error budget: consumption undefined')
    return float((1-_counts(good,eligible))/b)

def retry_bound(retries):
    if not isinstance(retries,(list,tuple)) or not retries or any(type(r) is not int or r<0 for r in retries):
        raise ValueError('nonempty sequence of nonnegative integer retries required')
    return math.prod(1+r for r in retries)
