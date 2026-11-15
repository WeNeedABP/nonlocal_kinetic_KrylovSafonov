#!/usr/bin/env python3
"""Certify the best source reachable by even elliptic rows for an explicit f.

The finite Fourier/Bernstein function is defined exactly as in the FRC
backend. Mode full_class uses the ENTIRE physical Cauchy mark integral
and the optimal measurable sign selector, without a fixed mark-factor
restriction. Mode finite_bands optimizes only the displayed fixed bands.
All source sup bounds include a proved spacetime grid remainder.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import heapq
import json
from math import comb, isqrt
from pathlib import Path

import lag_full_cauchy_fourier_residual_certificate as frc


def profile_norm(levels):
    return max(frc.series_l1(a) for a in levels)


def profile_add(a, b, factor=Fraction(1)):
    degree = max(len(a), len(b))-1
    out = frc.elevate(a, degree)
    for j, series in enumerate(frc.elevate(b, degree)):
        frc.series_add(out[j], series, frc.I.exact(factor))
    return out


def derivative(levels, axis, period_x, radius):
    if axis == 't':
        return frc.time_derivative(levels)
    return [frc.series_derivative(a, axis, period_x, radius) for a in levels]


def abs_cauchy_operator(levels, radius):
    return [{(k, m): z*(frc.pi()*Fraction(abs(m), 1)/radius)
             for (k, m), z in series.items() if m != 0}
            for series in levels]


def scalar_times_scaled_upper(scalar, value):
    scalar = frc.rat(scalar)
    return frc.ceildiv(scalar.numerator*value, scalar.denominator)


def cosine_interval(a, b):
    """Range of cos(pi r), a<=r<=b, with exact rational phase reduction."""
    a, b = frc.rat(a), frc.rat(b)
    if a > b:
        raise ValueError("Reversed cosine interval")
    if b-a >= 2:
        return frc.I(-frc.SCALE, frc.SCALE)
    left, right = frc.phase(a).re, frc.phase(b).re
    lo, hi = min(left.lo, right.lo), max(left.hi, right.hi)
    first = frc.ceildiv(a.numerator, a.denominator)
    last = b.numerator//b.denominator
    if first <= last:
        if last-first >= 1:
            lo, hi = -frc.SCALE, frc.SCALE
        elif first % 2 == 0:
            hi = frc.SCALE
        else:
            lo = -frc.SCALE
    return frc.I(lo, hi)


def cosine_polynomial_cell(coeff, left, right):
    value = coeff[0]
    integral = coeff[0]*(frc.pi()*(right-left))
    for k, a in enumerate(coeff[1:], 1):
        value = value + a*cosine_interval(k*left, k*right)
        integral = integral + a*(frc.sinpi(k*right)-frc.sinpi(k*left))/k
    if value.lo >= 0:
        return max(0, integral.lo), max(0, integral.hi)
    if value.hi <= 0:
        return max(0, -integral.hi), max(0, -integral.lo)
    lower = integral.abs_lower()
    upper = (frc.pi()*(right-left)*frc.I(0, value.abs_upper())).hi
    assert lower <= upper
    return lower, upper


def absolute_cosine_integral(coeff, tolerance, max_cells=2048):
    """Certified integral_0^pi |sum a_k cos(k theta)| dtheta.

    A sign-certified cell is integrated by its exact finite antiderivative.
    An ambiguous cell uses |integral P| as a lower bound and length*sup|P|
    as an upper bound. Adaptive bisection changes only interval widths.
    """
    tolerance = frc.rat(tolerance)
    if tolerance <= 0 or max_cells < 1:
        raise ValueError("Positive integral tolerance and cell limit required")
    goal = frc.I.exact(tolerance).lo
    left, right = Fraction(0), Fraction(1)
    low, high = cosine_polynomial_cell(coeff, left, right)
    heap = [(-(high-low), 0, left, right, low, high)]
    total_low, total_high, serial = low, high, 0
    while total_high-total_low > goal and len(heap) < max_cells:
        _, _, left, right, low, high = heapq.heappop(heap)
        if high == low:
            heapq.heappush(heap, (0, serial, left, right, low, high))
            break
        total_low -= low
        total_high -= high
        middle = (left+right)/2
        for a, b in ((left, middle), (middle, right)):
            lo, hi = cosine_polynomial_cell(coeff, a, b)
            serial += 1
            heapq.heappush(heap, (-(hi-lo), serial, a, b, lo, hi))
            total_low += lo
            total_high += hi
    return frc.I(total_low, total_high), {
        'cells': len(heap), 'width_scaled': total_high-total_low,
        'requested_tolerance_met': total_high-total_low <= goal,
    }


def mark_polynomial(levels, t, x, v, period_x, radius):
    """P_z with centered increment D_w f = -2 sin^2(theta/2) P_z(theta)."""
    t, x, v = map(frc.rat, (t, x, v))
    degree = len(levels)-1
    amplitudes = {}
    max_mode = 0
    for j, series in enumerate(levels):
        weight = Fraction(comb(degree, j))*t**j*(1-t)**(degree-j)
        for (k, m), z in series.items():
            if m == 0:
                continue
            max_mode = max(max_mode, abs(m))
            term = z*frc.phase(2*k*x/period_x+m*v/radius)*weight
            amplitudes[m] = amplitudes.get(m, frc.C.exact()) + term
    coeff = [frc.I.exact(0) for _ in range(max(1, max_mode))]
    for m, z in amplitudes.items():
        n = abs(m)
        coeff[0] = coeff[0]+z.re*n
        for k in range(1, n):
            coeff[k] = coeff[k]+z.re*(2*(n-k))
    return coeff


def full_absolute_mark_integral(levels, point, period_x, radius,
                                tolerance, max_cells):
    coeff = mark_polynomial(levels, *point, period_x, radius)
    integral, meta = absolute_cosine_integral(coeff, frc.rat(tolerance)*radius,
                                            max_cells=max_cells)
    answer = integral/radius
    meta = dict(meta, width_scaled=answer.hi-answer.lo,
                requested_tolerance_met=answer.hi-answer.lo <= frc.I.exact(tolerance).lo)
    return answer, meta


def fixed_band_absolute_integral(band_profiles, point, period_x, radius):
    lower = upper = 0
    for profile in band_profiles:
        value = frc.value_at(profile, *point, period_x, radius).re
        lower += value.abs_lower()
        upper += value.abs_upper()
    return frc.I(lower, upper), {'cells': len(band_profiles), 'width_scaled': upper-lower,
                                'requested_tolerance_met': True}


def inverse_certificate(spec):
    frc.configure(int(spec.get('bits', 128)))
    radius = frc.rat(spec['velocity_radius'])
    period_x = frc.rat(spec['position_period'])
    if radius <= 2 or not 0 < period_x <= 2:
        raise ValueError("Require R>2 and 0<L_x<=2 so the lower source grid lies in the target chart")
    lower, upper = map(frc.rat, spec['normalized_bounds'])
    if not 0 < lower <= upper:
        raise ValueError("Invalid fixed ellipticity tuple")
    c, d = (lower+upper)/2, (upper-lower)/2
    f, frange = frc.read_profile(spec['f'])
    ft = derivative(f, 't', period_x, radius)
    fx = derivative(f, 'x', period_x, radius)
    fv = derivative(f, 'v', period_x, radius)
    # B = Tf - c L0 f = B0 + v f_x; all cancellation in B0 is retained.
    b0 = profile_add(ft, abs_cauchy_operator(f, radius), c)
    lt = (profile_norm(derivative(b0, 't', period_x, radius))
          +profile_norm(derivative(fx, 't', period_x, radius))
          +scalar_times_scaled_upper(d, profile_norm(abs_cauchy_operator(ft, radius))))
    lx = (profile_norm(derivative(b0, 'x', period_x, radius))
          +profile_norm(derivative(fx, 'x', period_x, radius))
          +scalar_times_scaled_upper(d, profile_norm(abs_cauchy_operator(fx, radius))))
    lv = (profile_norm(derivative(b0, 'v', period_x, radius))
          +profile_norm(fx)+profile_norm(derivative(fx, 'v', period_x, radius))
          +scalar_times_scaled_upper(d, profile_norm(abs_cauchy_operator(fv, radius))))
    mode = spec.get('mode', 'full_class')
    band_profiles = []
    if mode == 'finite_bands':
        edges = list(map(frc.rat, spec['band_edges']))
        if edges[0] != 0 or edges[-1] != radius or any(a >= b for a, b in zip(edges, edges[1:])):
            raise ValueError("Fixed bands must partition [0,R]")
        for a, b in zip(edges, edges[1:]):
            band_profiles.append([{(k, m): z*frc.band_symbol(m, a, b, radius)
                                   for (k, m), z in series.items()} for series in f])
    elif mode != 'full_class':
        raise ValueError("Mode must be full_class or finite_bands")
    grid = spec['source_grid']
    nt, nx, nv = (int(grid[k]) for k in ('nt', 'nx', 'nv'))
    if min(nt, nx, nv) < 1:
        raise ValueError("Positive grid sizes required")
    tol = frc.rat(spec.get('mark_integral_tolerance', '1/1000000000000'))
    max_cells = int(spec.get('max_mark_cells', 2048))
    grid_low = grid_high = max_width = used_cells = unresolved = 0
    for it in range(nt):
        t = Fraction(2*it+1, 2*nt)
        for ix in range(nx):
            x = period_x*Fraction(2*ix+1, 2*nx)
            for iv in range(nv):
                v = -1+Fraction(2*iv+1, nv)
                point = (t, x, v)
                bvalue = (frc.value_at(b0, *point, period_x, radius)
                          +frc.value_at(fx, *point, period_x, radius)*v).re
                if mode == 'full_class':
                    a, meta = full_absolute_mark_integral(f, point, period_x, radius,
                                                         tol, max_cells)
                else:
                    a, meta = fixed_band_absolute_integral(band_profiles, point, period_x, radius)
                r = a*d
                point_low = max(0, bvalue.abs_lower()-r.hi)
                point_high = max(0, bvalue.abs_upper()-r.lo)
                grid_low = max(grid_low, point_low)
                grid_high = max(grid_high, point_high)
                max_width = max(max_width, a.hi-a.lo)
                used_cells = max(used_cells, meta['cells'])
                unresolved += int(not meta['requested_tolerance_met'])
    remainder = Fraction(lt, 2*nt*frc.SCALE)+period_x*Fraction(lx, 2*nx*frc.SCALE)+Fraction(lv, nv*frc.SCALE)
    source_upper = grid_high+frc.I.exact(remainder).hi
    fnorm = frc.I.exact(max(abs(frange[0]), abs(frange[1]))).hi
    p0, p1 = spec['points']
    for t, x, v in (p0, p1):
        if not (Fraction(1, 2) < frc.rat(t) < 1 and abs(frc.rat(x)) < Fraction(1, 2)
                and abs(frc.rat(v)) < Fraction(1, 2)):
            raise ValueError("Both oscillation points must be in the target interior")
    f0 = frc.value_at(f, *p0, period_x, radius).re
    f1 = frc.value_at(f, *p1, period_x, radius).re
    osc = (f1-f0).abs_lower()
    distance2 = sum((frc.rat(x)-frc.rat(y))**2 for x, y in zip(p0, p1))
    if distance2 == 0:
        raise ValueError("Distinct oscillation points required")
    n = frc.ceildiv(distance2.numerator*frc.SCALE**2, distance2.denominator)
    distance = isqrt(n)
    distance += int(distance*distance < n)
    normalized = Fraction(osc, fnorm+source_upper) if fnorm+source_upper else Fraction(0)
    output = {
        'status': 'EXPLICIT_CLASSICAL_INVERSE_RESIDUAL_CERTIFIED',
        'mode': mode,
        'scope': 'One explicit profile, no target proof or refutation sequence',
        'dimension': 1, 'sigma': 1,
        'normalized_ellipticity': [str(lower), str(upper)],
        'physical_ellipticity': [f'({lower})/pi', f'({upper})/pi'],
        'optimal_kernel_definition': ('q=c+d*clip((Tf-cL0f)/(dA),-1,1)*sign(centered_increment_f)'
                                      if mode == 'full_class' else
                                      'q_b=c+d*clip((Tf-cL0f)/(dA_B),-1,1)*sign(L_bf)'),
        'zero_radius_convention': 'Take the clipped scalar equal to zero',
        'solution_sup_upper': frc.bound_record(fnorm),
        'optimal_source_sup_lower_from_grid': frc.bound_record(grid_low, upward=False),
        'optimal_source_sup_upper_on_Q': frc.bound_record(source_upper),
        'grid_source_upper': frc.bound_record(grid_high),
        'proved_grid_remainder': frc.bound_record(frc.I.exact(remainder).hi),
        'source_lipschitz_upper': {'t': frc.bound_record(lt), 'x': frc.bound_record(lx),
                                   'v': frc.bound_record(lv)},
        'source_grid': {'nt': nt, 'nx': nx, 'nv': nv},
        'max_absolute_mark_integral_width': frc.bound_record(max_width),
        'max_mark_cells_used': used_cells,
        'grid_points_missing_requested_mark_tolerance': unresolved,
        'oscillation_lower': frc.bound_record(osc, upward=False),
        'distance_upper': frc.bound_record(distance),
        'normalized_oscillation_lower_exact': str(normalized),
        'normalized_oscillation_lower_decimal': frc.decimal_of(normalized, upward=False),
        'mark_scope': ('All even measurable physical rows in the fixed ellipticity interval; '
                       'the chosen sign row has state-dependent mark boundaries'
                       if mode == 'full_class' else 'Only the displayed fixed complete periodized mark bands'),
    }
    if mode == 'finite_bands':
        output['band_count'] = len(band_profiles)
        output['hilbert_factor_bound'] = f'({upper})*sqrt({len(band_profiles)})/pi'
    return output


def self_test():
    frc.configure(128)
    tolerance = Fraction(1, 10**22)
    examples = [([frc.I.exact(1)], frc.pi()),
                ([frc.I.exact(0), frc.I.exact(1)], frc.I.exact(2)),
                ([frc.I.exact(0), frc.I.exact(0), frc.I.exact(1)], frc.I.exact(2))]
    sqrt3low = isqrt(3*frc.SCALE**2)
    sqrt3 = frc.I(sqrt3low, sqrt3low+1)
    examples.append(([frc.I.exact(Fraction(-1, 2)), frc.I.exact(1)], sqrt3+frc.pi()/6))
    metadata = []
    for coeff, exact in examples:
        result, meta = absolute_cosine_integral(coeff, tolerance)
        assert result.lo <= exact.hi and exact.lo <= result.hi
        assert result.hi-result.lo <= frc.I.exact(tolerance).lo
        metadata.append(meta)
    f = [[(0, 1, '1/2', '0'), (0, -1, '1/2', '0')]]
    levels, _ = frc.read_profile({'kind': 'fourier', 'levels': f})
    integral, _ = full_absolute_mark_integral(levels, (0, 0, 0), Fraction(1), Fraction(4), tolerance, 128)
    expected = frc.pi()/4
    assert integral.lo <= expected.hi and expected.lo <= integral.hi
    two_mode, _ = frc.read_profile({'kind': 'fourier', 'levels': [[
        [0, 1, '-3/2', '0'], [0, -1, '-3/2', '0'],
        [0, 2, '1/2', '0'], [0, -2, '1/2', '0']]]})
    absolute, _ = full_absolute_mark_integral(two_mode, (0, 0, 0), Fraction(1), Fraction(4),
                                             tolerance, 128)
    expected_absolute = sqrt3/2+frc.pi()/12
    assert absolute.lo <= expected_absolute.hi and expected_absolute.lo <= absolute.hi
    full_source = frc.pi()/2-absolute
    expected_source = frc.pi()*Fraction(5, 12)-sqrt3/2
    assert full_source.lo <= expected_source.hi and expected_source.lo <= full_source.hi
    try:
        inverse_certificate({'velocity_radius': '4', 'position_period': '3'})
    except ValueError:
        pass
    else:
        raise AssertionError('The lower-source chart restriction must reject L_x>2')
    return {'status': 'PASSED', 'checks': ['constant sign absolute integral',
            'one and two interior mark sign changes', 'non-dyadic moving threshold root',
            'complete Cauchy normalization for a velocity Fourier mode',
            'two-mode full-class inverse residual against an independent exact formula',
            'lower-source chart restriction rejects a spatial period above two'],
            'absolute_integral_metadata': metadata,
            'two_mode_point_full_source_interval': [
                frc.decimal_of(Fraction(full_source.lo, frc.SCALE), upward=False),
                frc.decimal_of(Fraction(full_source.hi, frc.SCALE), upward=True)]}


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
            parser.error('An explicit inverse-profile input JSON is required')
        input_bytes = args.input.read_bytes()
        result = inverse_certificate(json.loads(input_bytes, parse_float=str))
        result['input_sha256'] = hashlib.sha256(input_bytes).hexdigest()
    result['certifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['backend_sha256'] = hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
