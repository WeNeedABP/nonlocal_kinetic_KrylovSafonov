# Independent audit: an exact full-Cauchy point source certificate

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Verdict: **CHECKED / NO GAP FOUND in the pointwise scope.**

The implementation is
`../code/lag_exact_full_cauchy_point_source_certificate.py`, blob
`c57129f4efa1a9b869bba1392425ee5c096f0ef6`.
The audited saved source witness is
`../results/lag_piecewise_time_f32_v3_exact_source_peak_point.json`, blob
`ff72661e511dec1c6da5c3dcfb2832977b428611`.
I read the full new wrapper, reopened the physical-time value and
full-mark interfaces, reran its self-test, and reproduced every field
of that saved point result from the bound exact input bytes.

## Composition of the previously checked primitives

The point is an exact rational PHYSICAL (t,x,v), with 0<t<=1 and
|x|,|v|<1. Optional dyadic rounding happens before this domain test,
and the resulting exact point is recorded. Complete time-piece/C1
validation precedes selection of the containing piece. At a shared
knot either neighboring piece gives the same value and first physical
time derivative, so choosing the first is valid.

`PhysicalTimeEngine.time_values` supplies the value and PHYSICAL time
derivative at normalized position x/period. Every original Fourier key
is included, with zero defaults in all derivative arrays. The wrapper
therefore sums

    Tf = f_t + v f_x,
    L0 f = -sum |pi m/R| f_(k,m),

without dropping pure-time modes or replacing physical v by an angle.
The inherited mark polynomial and complete [0,pi] mark integration give
the outward interval for A=int |D_w f| dw/(pi*w^2), including every
periodized receiving tail.

For c=(lambda+Lambda)/2, d=(Lambda-lambda)/2, the exact minimal source
over every even admissible row at the point is

    H_* = (|Tf-c L0 f|-d A)_+.

Taking the lower absolute endpoint minus the UPPER radius endpoint,
and the upper absolute endpoint minus the LOWER radius endpoint,
then applying the positive part, encloses H_* in the correct direction.
The normalized row bounds are explicitly distinguished from the
physical density constants lambda/pi and Lambda/pi.

The computed upper endpoint bounds the OPTIMAL POINT residual, not
the source of an arbitrary row and not its global supremum. The lower
endpoint applies to every row. Even if the PDE/source identity is
specified only almost everywhere, the optimal residual of this explicit
C1 smooth spatial/velocity profile is continuous; a point lower bound
therefore also lower-bounds the essential source supremum. No evaluation
of an arbitrary measurable source representative is needed.

## Independent numerical reproduction

`../results/alternate_exact_source_point_audit_reproduction.json` records
the fresh eigenmode/transport/domain self-tests and exact reproduction.
At the saved dyadic physical point

    t=199754288727/274877906944,
    x=3960065407/274877906944,
    v=365541818193/1099511627776,

the exact interval is

    0.317594258229336111318177 <= H_*
                               <=0.317594258229336111318179.

The full mark polynomial is certified nonpositive on its one complete
mark cell. All recorded source and primitive intervals reproduced
identically. The point was selected by the parent's separate floating
continuous search; this audit certifies the displayed exact point and
does not claim global maximization or a global source upper bound.

No correction was requested. This finite-profile obstruction is not a
counterexample to the mathematical target.
