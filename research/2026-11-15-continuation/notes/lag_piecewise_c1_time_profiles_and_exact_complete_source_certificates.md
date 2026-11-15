# Piecewise C1 time profiles and exact complete source certificates

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Status: exact interface and implemented certificate wrapper; independent
code review requested. No target countersequence is asserted.

The purpose is to permit increasing physical-time complexity through
sparse local cubic coordinates while preserving the target's classical
interface and the complete [0,1] source norm. The already audited SCM
local support engine remains unchanged.

## 1. Exact C1 profile definition

Let 0=t_0<t_1<...<t_K=1 be exact rational knots, and h_j=t_(j+1)-t_j.
On each physical time interval write

    f(t,x,v)=sum_(r=0)^(D_j) B_r^(D_j)(s) F_(j,r)(x,v),
    s=(t-t_j)/h_j,                                 (PWC1)

with real finite Fourier control polynomials having exact rational real
and imaginary coefficients. Degrees and Fourier supports may differ
between pieces. The exact knot conditions are identities of Fourier
coefficients:

    F_(j,D_j)=F_(j+1,0),
    (D_j/h_j)(F_(j,D_j)-F_(j,D_j-1))
       =(D_(j+1)/h_(j+1))(F_(j+1,1)-F_(j+1,0)).     (PWC2)

A constant-degree-zero piece has zero endpoint derivative. The code
checks these identities with exact Fractions BEFORE any interval
arithmetic. It rejects a missing interval, overlap, value mismatch,
or first PHYSICAL derivative mismatch.

These checks imply that f is globally C1 in physical time. Equality
of endpoint Fourier polynomials also matches every spatial and velocity
derivative there, so f is C1 in x and C2 in v with the required continuous
derivatives. Higher physical-time derivatives may jump at a knot; the
target does not require them. Every piece is smooth on its own closed
interval via its polynomial extension.

For sparse cubic optimization, exact shared nodal values U_j and
physical slopes V_j give the four controls

    U_j,
    U_j+h_j V_j/3,
    U_(j+1)-h_j V_(j+1)/3,
    U_(j+1).                                      (PWC3)

Then PWC2 holds algebraically. Rationalizing U_j,V_j once and forming
the controls by exact rational operations preserves the matching;
independently rounding four controls need not do so.

## 2. Physical-time derivatives in the unchanged support engine

For every order a used by SCM Taylor bounds,

    partial_t^a f = h_j^(-a) partial_s^a f.         (PWC4)

The wrapper works with parameter boxes in PHYSICAL t. It stores the
local Bernstein coefficients for partial_s^a f, scales all of them by
h_j^(-a), and evaluates them at s=(t-t_j)/h_j. Thus the existing local
engine's exact derivative formula for

    B=f_t+v f_x-cL_0f

continues to use the correct physical f_t. For a mixed Taylor index
alpha, its f_t contribution contains h_j^(-alpha_t-1), whereas its
collision/transport contributions contain h_j^(-alpha_t). The physical
box half-width in t supplies the corresponding r_t^alpha_t in the
Taylor polynomial/remainder. No local time parameter is substituted
for a physical source derivative.

The extra velocity derivative of v f_x is the same audited
alpha_v D^(alpha-e_v)f_x term. The full-mark support symbols, exact
integer arithmetic, sign-zero treatment of unresolved cells, and
all phase/velocity derivative bounds are inherited unchanged from
the frozen local engine.

Taylor's formula is applied only inside ONE closed physical-time piece.
It does not differentiate the global piecewise function through a
knot. Because f and f_t match, the source expressions B,A and the
optimal signed residual also have matching knot limits. Bounds from
the adjoining closed pieces therefore cover the knot without any
distributional impulse or omitted time face.

## 3. Complete global cover and norms

One global adaptive heap initially contains a complete rectangular
partition of EVERY time piece times the full normalized spatial phase
and target velocity interval. Each split stays in its own piece. The
code checks the final leaf volume separately for every time interval,
equal to 2h_j, and the total volume 2. The global source upper bound
is the maximum over all current leaves, including every piece at
any budget stop.

The solution norm is bounded over every Bernstein control in every
piece, by the coefficient bound and optionally SCM's exact rational
Fejer reconstruction bound. Positivity of each local Bernstein
partition of unity then bounds the complete physical-time profile.
Interior oscillation points use their true physical times, locate
their containing piece, and evaluate at the corresponding local s.
At a shared knot either exact matching endpoint gives the same value.

IRC's one global measurable even selector is defined from this
piecewise C1 f. Its exact residual is bounded by the proved full
source maximum. The unchanged classical f and that residual directly
give a target example; no semigroup, weak-law limit, or PDE existence
bridge is presumed.

## 4. Implementation, format and calibration

The separate wrapper is
`../code/lag_cauchy_piecewise_time_support_certificate.py`, v1 blob
`f73572c65751adf52bcf097202ca2db44beba5b1`. Its frozen local backend is
`lag_cauchy_local_support_certificate.py`, blob
`38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`, with independent audit
`d1649847394fc8a45fbf513b0f0e9f4d8e236e17`.

The JSON retains the original structural metadata, physical `points`,
and `local_support` options. Replace the top-level `f` by

    "time_pieces": [
      {"left":"0", "right":"1/8",
       "f":{"kind":"fourier", "levels":[...]}},
      ...
    ]

Each level uses the same exact Fourier-array convention as FRC.
The output records physical time intervals, derivative factors,
exact knot checks, each leaf's piece index, and the full partition.
All requested source tolerances remain explicit success/failure
tests; exhausting a budget retains a valid possibly wide bound.

Self-test result:
`../results/lag_piecewise_time_support_self_test.json`, blob
`797b28ec80adcb27dae51902415aa4317ba7cadf`. It checks a physical
derivative at h=1/4 independently, rejects all three knot/cover defects,
and confirms that a one-piece wrapper gives IDENTICAL exact source,
norm, oscillation and distance bounds to the frozen local engine.

The full saved mixed calibration represents the SAME global function

    f=t sin(2pi x)+cos(pi v/4)

by local cubic controls on the UNEQUAL intervals [0,1/4] and [1/4,1].
Its input is `../results/lag_piecewise_time_mixed_profile_input.json`,
blob `f1e4e3bfda9f9a8e013c92d3ef7331b0857e1e62`; the full result is
`../results/lag_piecewise_time_mixed_profile_certificate.json`, blob
`340ce3b79d8f1f4b882ee8acf2209b145f0c446e`.
It proves M<=2, H<=7.49252029614526757656770 and interior oscillation
at least 0.530330085889910643300633 with 36 complete parameter leaves.
The independently derived exact source supremum for this function is
sqrt(1+4pi^2)+pi/(4sqrt(2)), as recorded in the preceding implementation
calibration note. These checks exercise physical transport, velocity
collision, unequal time scaling and exact C1 gluing simultaneously.

Increasing the number of pieces makes the temporal complexity grow;
it does not by itself bypass TCG, FSG, or the fixed-tuple quantifier
needed for a full target refutation. Every future profile still needs
its own complete source certificate.
