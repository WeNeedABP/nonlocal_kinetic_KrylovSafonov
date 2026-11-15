#!/usr/bin/env python3
"""Exact-integer interval certificates for explicit classical Cauchy profiles.

The input DEFINES a finite Fourier series in (x,v), with Bernstein
coefficients in time, and finitely many complete periodized mark bands.
The output bounds its actual continuum source h = f_t + v f_x - L_q f.
No grid generator, small-mark cutoff, or numerical evolution is certified.

All certificate arithmetic uses integer dyadic outward rounding. Floating
point is used only to display already proved rational bounds. See the
companion FRC note for the spectral identity and exact scope.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, isqrt
import json
import hashlib
from pathlib import Path


BITS = 128
SCALE = 1 << BITS


def rat(value):
    if isinstance(value, Fraction):
        return value
    if isinstance(value, float):
        raise TypeError("Use an exact rational/decimal string, not a binary float")
    return Fraction(value)


def ceildiv(a, b):
    return -((-a) // b)


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    @staticmethod
    def exact(value):
        x = rat(value)
        return I((x.numerator*SCALE)//x.denominator,
                 ceildiv(x.numerator*SCALE, x.denominator))

    def __add__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        return I(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -I.exact(other))

    def __mul__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        z = [self.lo*other.lo, self.lo*other.hi,
             self.hi*other.lo, self.hi*other.hi]
        return I(min(z)//SCALE, ceildiv(max(z), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, I):
            other = I.exact(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval denominator includes zero")
        corners = [Fraction(a*SCALE, b)
                   for a in (self.lo, self.hi)
                   for b in (other.lo, other.hi)]
        low, high = min(corners), max(corners)
        return I(low.numerator//low.denominator,
                 ceildiv(high.numerator, high.denominator))

    def __pow__(self, n):
        if n < 0:
            return I.exact(1)/(self**(-n))
        ans, x = I.exact(1), self
        while n:
            if n & 1:
                ans = ans*x
            n //= 2
            if n:
                x = x*x
        return ans

    def abs_upper(self):
        return max(abs(self.lo), abs(self.hi))

    def abs_lower(self):
        return max(0, self.lo, -self.hi)


@dataclass(frozen=True)
class C:
    re: I
    im: I

    @staticmethod
    def exact(re=0, im=0):
        return C(I.exact(re), I.exact(im))

    def __add__(self, other):
        if not isinstance(other, C):
            other = C.exact(other)
        return C(self.re+other.re, self.im+other.im)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-other if isinstance(other, C) else -C.exact(other))

    def __mul__(self, other):
        if isinstance(other, I):
            return C(self.re*other, self.im*other)
        if not isinstance(other, C):
            other = C.exact(other)
        return C(self.re*other.re-self.im*other.im,
                 self.re*other.im+self.im*other.re)

    __rmul__ = __mul__

    def norm_upper(self):
        a, b = self.re.abs_upper(), self.im.abs_upper()
        n = a*a+b*b
        r = isqrt(n)
        return r if r*r == n else r+1


def configure(bits):
    global BITS, SCALE
    if bits < 48:
        raise ValueError("At least 48 dyadic bits are required")
    BITS, SCALE = int(bits), 1 << int(bits)
    pi.cache_clear()
    sinpi.cache_clear()
    phase.cache_clear()
    band_symbol.cache_clear()


def atan_bounds_inverse(n, terms):
    x = Fraction(1, n)
    partial = sum(((-1)**j)*x**(2*j+1)/Fraction(2*j+1)
                  for j in range(terms))
    adjacent = partial + ((-1)**terms)*x**(2*terms+1)/Fraction(2*terms+1)
    return min(partial, adjacent), max(partial, adjacent)


@lru_cache(None)
def pi():
    # Machin's identity and the alternating arctangent remainder.
    n = BITS+8
    a, b = atan_bounds_inverse(5, n)
    c, d = atan_bounds_inverse(239, n)
    low, high = 16*a-4*d, 16*b-4*c
    return I(I.exact(low).lo, I.exact(high).hi)


@lru_cache(None)
def sinpi(r):
    r = rat(r) % 2
    sign = 1
    if r > 1:
        r -= 1
        sign = -1
    if r > Fraction(1, 2):
        r = 1-r
    if r == 0:
        return I.exact(0)
    if r == Fraction(1, 2):
        return I.exact(sign)
    x = pi()*r
    x2 = x*x
    term, total = x, I.exact(0)
    terms = BITS//4+12
    for j in range(terms):
        total = total + (term if j % 2 == 0 else -term)
        term = term*x2/Fraction((2*j+2)*(2*j+3))
    # x is in [0, pi/2], and the alternating terms decrease. This
    # symmetric next-term bound is intentionally more generous than needed.
    total = total + I(-term.hi, term.hi)
    return total if sign == 1 else -total


@lru_cache(None)
def phase(r):
    r = rat(r)
    return C(sinpi(r+Fraction(1, 2)), sinpi(r))


@lru_cache(None)
def band_symbol(m, a, b, radius):
    """Full physical Cauchy multiplier; normalization c_1 = 1/pi."""
    m, a, b, radius = abs(int(m)), rat(a), rat(b), rat(radius)
    if m == 0:
        return I.exact(0)
    value = pi()*(Fraction(m)*(b-a)/radius)
    for k in range(1, m):
        value = value + (sinpi(k*b/radius)-sinpi(k*a/radius))*Fraction(2*(m-k), k)
    result = -value/radius
    return I(result.lo, min(result.hi, 0))


def series_add(target, source, factor=None):
    if factor is None:
        factor = I.exact(1)
    for key, value in source.items():
        target[key] = target.get(key, C.exact()) + value*factor


def series_product(a, b):
    result = {}
    for (k, m), x in a.items():
        for (l, n), y in b.items():
            key = (k+l, m+n)
            result[key] = result.get(key, C.exact()) + x*y
    return result


def series_l1(a):
    return sum(z.norm_upper() for z in a.values())


def series_derivative(a, axis, period_x, radius):
    out = {}
    for (k, m), z in a.items():
        factor = pi()*(Fraction(2*k, 1)/period_x if axis == 'x'
                       else Fraction(m, 1)/radius)
        if (k if axis == 'x' else m) != 0:
            out[(k, m)] = z*C(I.exact(0), factor)
    return out


def elevate(levels, new_degree):
    old_degree = len(levels)-1
    if new_degree < old_degree:
        raise ValueError("Cannot lower Bernstein degree")
    out = [{} for _ in range(new_degree+1)]
    for j in range(new_degree+1):
        for l in range(max(0, j-new_degree+old_degree), min(old_degree, j)+1):
            weight = Fraction(comb(old_degree, l)*comb(new_degree-old_degree, j-l),
                              comb(new_degree, j))
            series_add(out[j], levels[l], I.exact(weight))
    return out


def time_derivative(levels):
    n = len(levels)-1
    if n == 0:
        return [{}]
    out = [{} for _ in range(n)]
    for j in range(n):
        series_add(out[j], levels[j+1], I.exact(n))
        series_add(out[j], levels[j], I.exact(-n))
    return out


def time_product(a, b):
    n, m = len(a)-1, len(b)-1
    out = [{} for _ in range(n+m+1)]
    for j in range(n+1):
        for l in range(m+1):
            weight = Fraction(comb(n, j)*comb(m, l), comb(n+m, j+l))
            series_add(out[j+l], series_product(a[j], b[l]), I.exact(weight))
    return out


def positive_fejer_levels(raw_levels):
    """Tensor positive cardinal Fejer interpolation, then Bernstein time."""
    nx, nv = len(raw_levels[0]), len(raw_levels[0][0])
    if nx < 1 or nv < 1:
        raise ValueError("Empty Fejer grid")
    low, high = None, None
    answer = []
    for raw in raw_levels:
        if len(raw) != nx or any(len(row) != nv for row in raw):
            raise ValueError("Inconsistent Fejer grid shapes")
        nodes = [[rat(x) for x in row] for row in raw]
        flat = [x for row in nodes for x in row]
        low = min(flat) if low is None else min(low, min(flat))
        high = max(flat) if high is None else max(high, max(flat))
        # Separable exact interval DFT, only the nonredundant residue indices.
        xhat = [[sum((phase(Fraction(-2*k*j, nx))*nodes[j][v]
                      for j in range(nx)), C.exact())*Fraction(1, nx)
                 for v in range(nv)] for k in range(nx)]
        hat = [[sum((xhat[k][v]*phase(Fraction(-2*m*v, nv))
                     for v in range(nv)), C.exact())*Fraction(1, nv)
                for m in range(nv)] for k in range(nx)]
        coeff = {}
        for k in range(-nx+1, nx):
            for m in range(-nv+1, nv):
                weight = Fraction(nx-abs(k), nx)*Fraction(nv-abs(m), nv)
                coeff[(k, m)] = hat[k % nx][m % nv]*weight
        answer.append(coeff)
    return answer, (low, high)


def read_profile(spec):
    if spec.get('kind', 'fourier') == 'fejer_nodes':
        return positive_fejer_levels(spec['levels'])
    if spec.get('kind', 'fourier') != 'fourier':
        raise ValueError("Unknown profile kind")
    result = []
    lower, upper = None, None
    for raw in spec['levels']:
        exact = {}
        for k, m, re, im in raw:
            key = (int(k), int(m))
            if key in exact:
                raise ValueError("Duplicate Fourier index")
            exact[key] = (rat(re), rat(im))
        for (k, m), (re, im) in exact.items():
            if exact.get((-k, -m), (Fraction(0), Fraction(0))) != (re, -im):
                raise ValueError("Fourier input must have exact conjugate symmetry")
        coeff = {key: C.exact(*value) for key, value in exact.items()}
        center = exact.get((0, 0), (Fraction(0), Fraction(0)))[0]
        radius_int = sum(z.norm_upper() for key, z in coeff.items() if key != (0, 0))
        lo, hi = center-Fraction(radius_int, SCALE), center+Fraction(radius_int, SCALE)
        lower = lo if lower is None else min(lower, lo)
        upper = hi if upper is None else max(upper, hi)
        result.append(coeff)
    if not result:
        raise ValueError("No Bernstein levels")
    return result, (lower, upper)


def arcsine_transport(order, radius):
    """Finite POWER-series truncation, not a Fourier partial sum of a sawtooth."""
    coeff = {}
    for n in range(order+1):
        cn = Fraction(comb(2*n, n), 4**n*(2*n+1))
        for j in range(2*n+2):
            freq = 2*n+1-2*j
            value = cn*Fraction(((-1)**(j+n+1))*comb(2*n+1, j), 2**(2*n+1))
            imag = I.exact(value*radius)/pi()
            coeff[(0, freq)] = coeff.get((0, freq), C.exact()) + C(I.exact(0), imag)
    eta = sinpi(Fraction(1, 1)/radius)
    if eta.hi >= SCALE:
        raise ValueError("Cannot certify the arcsin local remainder")
    eta_upper = I.exact(Fraction(eta.hi, SCALE))
    cn = Fraction(comb(2*order+2, order+1), 4**(order+1)*(2*order+3))
    error = (I.exact(radius)/pi())*cn*(eta_upper**(2*order+3))/(I.exact(1)-eta_upper**2)
    return coeff, error.hi


def value_at(levels, t, x, v, period_x, radius):
    t, x, v = rat(t), rat(x), rat(v)
    n = len(levels)-1
    total = C.exact()
    for j, series in enumerate(levels):
        weight = Fraction(comb(n, j))*t**j*(1-t)**(n-j)
        value = sum((z*phase(2*k*x/period_x+m*v/radius)
                     for (k, m), z in series.items()), C.exact())
        total = total + value*weight
    return total


def localized_grid_bound(levels, nx, nv, period_x, radius):
    """Rigorous 2D grid plus global derivative remainder; no time sampling."""
    nx, nv = int(nx), int(nv)
    if nx < 1 or nv < 1:
        raise ValueError("Positive residual grid sizes required")
    # Cover the entire spatial torus, but only the actual target velocity B1.
    points_x = [period_x*Fraction(2*j+1, 2*nx) for j in range(nx)]
    points_v = [Fraction(-1)+Fraction(2*j+1, nv) for j in range(nv)]
    maximum = 0
    dxnorm = dvnorm = 0
    for series in levels:
        dxnorm = max(dxnorm, series_l1(series_derivative(series, 'x', period_x, radius)))
        dvnorm = max(dvnorm, series_l1(series_derivative(series, 'v', period_x, radius)))
        for x in points_x:
            for v in points_v:
                value = sum((z*phase(2*k*x/period_x+m*v/radius)
                             for (k, m), z in series.items()), C.exact())
                maximum = max(maximum, value.re.abs_upper())
    bound = Fraction(maximum, SCALE)+period_x*Fraction(dxnorm, 2*nx*SCALE)+Fraction(dvnorm, nv*SCALE)
    return I.exact(bound).hi, dict(grid_value_upper=maximum,
                                  x_derivative_upper=dxnorm,
                                  v_derivative_upper=dvnorm, nx=nx, nv=nv)


def decimal_of(x, upward=True, digits=24):
    x = rat(x)
    with localcontext() as ctx:
        ctx.prec = digits
        ctx.rounding = ROUND_CEILING if upward else ROUND_FLOOR
        return str(Decimal(x.numerator)/Decimal(x.denominator))


def bound_record(scaled_integer, upward=True):
    return dict(scaled_integer=str(scaled_integer), scale_bits=BITS,
                direction='upper' if upward else 'lower',
                decimal=decimal_of(Fraction(scaled_integer, SCALE), upward=upward))


def certify(spec):
    configure(int(spec.get('bits', 128)))
    radius, period_x = rat(spec['velocity_radius']), rat(spec['position_period'])
    if radius <= 2 or period_x <= 0:
        raise ValueError("Require R>2 and positive spatial period")
    edges = [rat(x) for x in spec['band_edges']]
    if edges[0] != 0 or edges[-1] != radius or any(a >= b for a, b in zip(edges, edges[1:])):
        raise ValueError("Bands must partition [0,R] strictly")
    if len(spec['q']) != len(edges)-1:
        raise ValueError("One q profile is required for every full mark band")
    f, frange = read_profile(spec['f'])
    qs, qranges = [], []
    for raw in spec['q']:
        q, qr = read_profile(raw)
        qs.append(q)
        qranges.append(qr)
    qmin = min(x[0] for x in qranges)
    qmax = max(x[1] for x in qranges)
    if qmin <= 0:
        raise ValueError("The supplied exact bound does not certify positive ellipticity")
    if 'normalized_bounds' in spec:
        lower, upper = map(rat, spec['normalized_bounds'])
        if lower <= 0 or qmin < lower or qmax > upper:
            raise ValueError("Requested fixed normalized bounds were not certified")
        qmin, qmax = lower, upper
    degree = max(len(f)-1, max(len(f)+len(q)-2 for q in qs))
    residual = elevate(time_derivative(f), degree)
    fx = [series_derivative(a, 'x', period_x, radius) for a in f]
    b, transport_error = arcsine_transport(int(spec.get('transport_order', 12)), radius)
    transport = [series_product(b, a) for a in fx]
    for j, a in enumerate(elevate(transport, degree)):
        series_add(residual[j], a)
    for band, q in enumerate(qs):
        lf = [{(k, m): z*band_symbol(m, edges[band], edges[band+1], radius)
               for (k, m), z in a.items()} for a in f]
        product = elevate(time_product(q, lf), degree)
        for j, a in enumerate(product):
            series_add(residual[j], a, I.exact(-1))
    finite_residual = max(series_l1(a) for a in residual)
    grid_details = None
    if 'residual_grid' in spec:
        grid = spec['residual_grid']
        grid_bound, grid_details = localized_grid_bound(residual, grid['nx'], grid['nv'], period_x, radius)
        finite_residual = min(finite_residual, grid_bound)
    fxnorm = max(series_l1(a) for a in fx)
    source_upper = finite_residual+ceildiv(transport_error*fxnorm, SCALE)
    fnorm = I.exact(max(abs(frange[0]), abs(frange[1]))).hi
    point0, point1 = spec['points']
    for t, x, v in (point0, point1):
        if not (Fraction(1, 2) < rat(t) < 1 and abs(rat(x)) < Fraction(1, 2)
                and abs(rat(v)) < Fraction(1, 2)):
            raise ValueError("Certificate points must lie in the exact target interior")
    y0 = value_at(f, *point0, period_x, radius)
    y1 = value_at(f, *point1, period_x, radius)
    difference = y1.re-y0.re
    osc_lower = difference.abs_lower()
    distance_squared = sum((rat(a)-rat(b))**2 for a, b in zip(point0, point1))
    if distance_squared == 0:
        raise ValueError("Distinct target points required")
    scaled_sq = ceildiv(distance_squared.numerator*SCALE*SCALE, distance_squared.denominator)
    distance_upper = isqrt(scaled_sq)
    if distance_upper*distance_upper < scaled_sq:
        distance_upper += 1
    normalized_lower = (Fraction(osc_lower, fnorm+source_upper)
                        if fnorm+source_upper else Fraction(0))
    output = {
        'status': 'EXPLICIT_CLASSICAL_PROFILE_CERTIFIED',
        'arithmetic': 'integer dyadic intervals, outward rounding; decimal fields are display only',
        'bits': BITS,
        'scope': 'finite-scale evidence only; no continuum evolution or target refutation asserted',
        'dimension': 1, 'sigma': 1,
        'normalized_ellipticity': [str(qmin), str(qmax)],
        'physical_ellipticity': [f'({qmin})/pi', f'({qmax})/pi'],
        'band_count': len(qs),
        'hilbert_factor_bound': f'({qmax})*sqrt({len(qs)})/pi',
        'solution_sup_upper': bound_record(fnorm),
        'source_sup_upper_on_Q': bound_record(source_upper),
        'finite_fourier_residual_upper': bound_record(finite_residual),
        'transport_approximation_error_upper': bound_record(transport_error),
        'x_derivative_upper': bound_record(fxnorm),
        'oscillation_lower': bound_record(osc_lower, upward=False),
        'distance_upper': bound_record(distance_upper),
        'normalized_oscillation_lower_exact': str(normalized_lower),
        'normalized_oscillation_lower_decimal': decimal_of(normalized_lower, upward=False),
        'point0_value_interval': [decimal_of(Fraction(y0.re.lo, SCALE), False),
                                  decimal_of(Fraction(y0.re.hi, SCALE), True)],
        'point1_value_interval': [decimal_of(Fraction(y1.re.lo, SCALE), False),
                                  decimal_of(Fraction(y1.re.hi, SCALE), True)],
        'residual_bernstein_degree': degree,
        'residual_coefficient_counts': [len(a) for a in residual],
    }
    if grid_details is not None:
        output['residual_grid_certificate'] = {k: (bound_record(v) if k.endswith('_upper') else v)
                                               for k, v in grid_details.items()}
    return output


def self_test():
    configure(128)
    radius = Fraction(4)
    edges = [Fraction(0), Fraction(1, 8), Fraction(1, 2), Fraction(2), radius]
    for m in range(25):
        total = sum((band_symbol(m, a, b, radius) for a, b in zip(edges, edges[1:])), I.exact(0))
        exact = -pi()*Fraction(m, 4)
        assert total.lo <= exact.hi and exact.lo <= total.hi
    levels, bounds = positive_fejer_levels([[[1, 2, 3], [2, 3, 1], [3, 1, 2]]])
    assert bounds == (Fraction(1), Fraction(3))
    for j in range(3):
        for k in range(3):
            value = value_at(levels, 0, Fraction(j, 3), Fraction(8*k, 3), 1, radius)
            target = (1+(j+k) % 3)*SCALE
            assert value.re.lo <= target <= value.re.hi
            assert value.im.lo <= 0 <= value.im.hi
    b, err = arcsine_transport(12, radius)
    for numerator in range(-16, 17):
        v = Fraction(numerator, 16)
        value = value_at([b], 0, 0, v, 1, radius).re
        difference = I.exact(v)-value
        assert difference.abs_upper() <= err+100
    return {'status': 'PASSED',
            'checks': ['complete band sum including m=0 and small marks',
                       'positive Fejer cardinal interpolation and reality',
                       'local arcsin-power transport remainder calibration'],
            'scope': 'exact arithmetic consistency checks; the analytic proof supplies global bounds'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
    else:
        if args.input is None:
            parser.error('An explicit-profile JSON input is required')
        input_bytes = args.input.read_bytes()
        spec = json.loads(input_bytes, parse_float=str)
        result = certify(spec)
        result['input_sha256'] = hashlib.sha256(input_bytes).hexdigest()
    result['certifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    encoded = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end='')


if __name__ == '__main__':
    main()
