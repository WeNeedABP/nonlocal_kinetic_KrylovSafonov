# A finite-grid diagnostic for the linked-feature current

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **ESD32**, version 1.
Status: reproducible finite-dimensional calculation, not a continuum
inequality or a native kinetic history.

## Question and scope

ECF32 retains an original-row positive exponential remainder, an
actual-row full-curvature gain, and an adverse observer endpoint.
It is tempting to compare these three terms using only the optimized
Brier posterior and the identity `g0*g1=exp(-kappa)`. The experiment
below checks that restricted algebraic claim with a positive periodic
observation matrix. It does not use the STC causal observer, a complete
stable mark measure, a native sharp modulus, a true-box barrier, or an
actual time history. It cannot refute ECF22 or the target theorem.

Code: `../experiments/endogenous_two_feature_static_current.py`.
Complete numerical records: `../outputs/endogenous_two_feature_static_current.json`.
Console record: `../outputs/endogenous_two_feature_static_current.log`.

## Exact finite problem and analytic minimization

The phase grid has 8 positions and 16 velocities. One common measure
puts mass one half at each of `(2,8)` and `(6,8)`. The raw field at
these two sources is respectively zero and one. Both features are
carried by both sources:

    g0=exp(-kappa W),   g1=exp(-kappa(1-W)).

The original row is one. Its paired vertical marks have sizes
1,...,7 and weights `m^(-1-sigma)`, with sigma=1.4. The selectable
even row lies in `[1/2,3/2]`, giving the exact maximized curvature
gain `|c|/2` before source-mass factors. The endpoint row is 0.49
on marks of size one and two and zero elsewhere. All destinations
are the actual periodic receivers of this finite problem.

Each positive observation column is proportional to

    exp(-(1+(dx+0.35 dv)^2/width^2+dv^2/9)^(shape/2)),

with wrapped coordinate differences and column mass one. The output
derivatives are those of the TRUE Brier optimizer for these two
endogenous source populations. Receiver values W are constrained to
`[0,1]`. They are optimized independently for each sender and paired
mark; this independence is one of the native constraints omitted by
the diagnostic.

For a fixed pair the variable part is the convex function

    c(Wplus,Wminus)+(1/2)|c(Wplus,Wminus)|
       +kappa D(Wplus+Wminus-2 Wsource),

where `c=Aplus(Wplus)+Aminus(Wminus)-2 Asource` and
`A(W)=a0 exp(-kappa W)+a1 exp(-kappa(1-W))`. The max representation
over a scalar q in `[1/2,3/2]` is exact. For fixed q, the unique
unconstrained stationary equation in `x=exp(-kappa W)` is

    q a0 x^2-D x-q a1 exp(-kappa)=0.

The positive root, clamped to `[exp(-kappa),1]`, gives the constrained
receiver minimum. The resulting paired curvature is nonincreasing
in q. A boundary q is optimal if its derivative has the appropriate
sign; otherwise the unique curvature-zero crossing is found by a
scalar bracketed solve. Thus the displayed optimization does not
depend on an unconverged multidimensional numerical optimizer.

## Recorded result and independent identity checks

The script evaluated all 30 combinations of kappa in
`{8,20,48,100,200}`, width in `{0.45,0.8,1.2}`, and shape in
`{0.65,2}`. For example, at kappa=48, width=0.8, shape=2:

| Quantity | Value |
|---|---:|
| True Brier risk | 0.00031957002983478523 |
| Positive original-row remainder | 0.003008317879682788 |
| Maximized additional curvature gain | approximately 2.6e-19 |
| Actual endpoint term | 0.003504427788820267 |
| Remainder + gain - endpoint | -0.0004961099091374786 |
| Signed term divided by risk | approximately -1.5524 |

The original-row remainder was computed from the nonnegative exact
`Phi(r)=r-1-log(r)` expression. A SEPARATE generator calculation
checked that material term plus physical product current minus the
kernel logarithm equals that remainder. A separate output-generator
calculation checked the endpoint identity. Both absolute errors were
below 2e-11 in every recorded case. The saved arrays include every
receiver, scalar dual, and numerical residual.

These are floating-point finite-sum observations, not interval-certified
continuum theorems. The broad shape-0.65 cases in this particular scan
had positive signed terms; no positivity theorem is inferred from them.

## What still has to be imposed

A negative finite sum does not supply the missing inner stable marks,
the causal relation between the observer and its birth row, or the
global sharp native constraints across different receiver fibers.
Nor does it produce a bounded classical solution throughout a time
strip. For instance, a field at a literal zero minimum with zero
barrier and positive original velocity action cannot remain
nonnegative under its backward material equation without spending a
real source or changing immediately. Native fields have a small but
nonzero barrier budget, whose actual history must be retained.

The useful conclusion is restricted: a proof of ECF22 must use more
than the linked two-feature identity and unconstrained finite-snapshot
Brier optimization. A follow-up with the actual STC multiplier is
being run separately, with its own quadrature and native limitations.
