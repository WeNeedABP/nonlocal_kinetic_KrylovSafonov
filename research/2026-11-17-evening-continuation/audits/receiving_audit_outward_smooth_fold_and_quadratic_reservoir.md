# Independent audit of OHR28 v2, SFR28 v1, and QBR28 v1

Date: 2026-11-18 UTC. Reviewer: `/root/receiving_exit`.
Verdict: **NO_GAP_FOUND in the three written auxiliary scopes below.**
This review does not certify a Gaussian-current closure or a target theorem.

Exact candidates:

* OHR28 v2, `notes/product_outward_raw_row_and_two_hinge_risk.md`,
  blob `c2f42ef9e90a6543b4bff4cf436664d85c125702`.
* SFR28 v1, `notes/material_smooth_fold_and_outward_hinges_common_row.md`,
  blob `b3463c7ec530b48965e3a94d01c6c2ec6dc478bc`.
* QBR28 v1, `notes/material_outward_quadratic_bracket_reservoir.md`,
  blob `e4ed05d63e1c9db71cbfa14a058bc88de2456720`.

## 1. OHR: new law and outward signs

I read OHR v1 completely and the exact v1-to-v2 diff; v2 adds the
explicit positive continuous selector smoothing and does not change
an estimate. The actual row is newly declared, remains increment-even,
has bounds [lambda/2,Lambda+lambda/2], and depends on the common raw
field rather than the initial bit or a Gaussian observation.
Its fixed-classical-stage continuity is the premise needed for the
same inherited common Hunt realization.

The midpoint error satisfies |k*-m|<=(Lambda-lambda)/2. Combining it
with D psi(D/a)>=|D|-a proves both outward inequalities with the
stated lambda/2 mark coefficient. The paired generator contributes
the additional 1/2, giving lambda A_W/4. On the lower active hinge
the sign is -bW; on the upper it is +bW. Inactive hinges have zero
material derivative and nonnegative complete arrivals. Their actual
convex jump remainders are retained.

For H_delta=delta-u0-u1, the slope has the corresponding outward sign
on each active tail, and is zero on the plateau. Its paired concavity
remainder has coefficient at least lambda/4. From
-H_delta<=O_* and H_delta<=delta, the claimed first and second
moments follow from the upper-row range moments and the small initial
near-bit error; no future old-law fidelity is needed.

The square estimate uses the TWO individual hinge brackets.
Because u0 u1=0 at every phase,
u0^2+u1^2=(delta-H_delta)^2. Expanding that expression, retaining the
correct signed initial term, and using the raw overshoot moments
gives O(alpha delta+alpha^2). It does not identify the bracket of
u0+u1 with the sum of the two brackets.

## 2. OHR: exact faces and source scope

If a set of real labels has diameter below 1-2delta, it cannot contain
both a value below delta and one above 1-delta. Hence one of the two
one-sided hinge coordinates vanishes on the entire good set. This
argument needs no absolute range localization.

The bad Gaussian-noise set is independent of the underlying latent
field, so integrating the raw square bound
u_i^2<=(delta+O_*)^2 against its indicator gives the stated Gaussian
tail times the actual overshoot moment. The true box debit is first
kept with its actual receiving square, then sent to zero at fixed
alpha by the cutoff moment. Initial square fidelity costs
O(alpha/delta+alpha^2/delta^2): on [0,1] the hinge-square derivative
is at most 2delta, while the raw overshoot square costs alpha^2.

For SGS, the output-selected index is removed from the quadratic
debt by domination by the SAME two fixed hinge brackets before
integrating the Gaussian score. Deterministic output padding bounds
the actual first-variation coefficient. The resulting inverse-log
debt is explicitly unpaid. No conclusion about arbitrary true
receiving entropy loss is inferred from endpoint closeness.

## 3. SFR: compatible smooth fold and outward row

The mollified concave fold is exactly affine on the endpoint thirds,
positive on the middle third, and equals minus the raw overshoot
outside [0,1]. Put z=chi(W)D. The selector inside psi yields

    chi(W)(q-k*)D
      <=((Lambda-lambda)/2)|z|-(Lambda/2)(|z|-a)
      =-(lambda/2)|chi(W)| |D|+(Lambda/2)a.

This is the exact reason SFR controls the transition region without
claiming an unweighted A_W bound where chi=0. The full chain rule has
the negative concavity term -int q R_h/2, giving the written global
fold inequality. On the endpoint thirds, oddness of psi makes the
row identical to OHR.

The timed barrier uses only the common upper row bound, so its
nonpositive drift and range domination are valid on this new law.
The sum h(W)+B is positive and has nonpositive drift after the explicit
error is paid. Its initial expectation, also weighted by either
original bit event, is O(alpha).

The global clipped fidelity proof retains both crossing mechanisms.
A first arrival in the middle has height at least c0 and is paid by
the nonnegative-supermartingale maximal inequality. A jump directly
from below 1/3 to above 2/3 has the exact one-sided remainder
2W_receiver-1>=1/3, even for a raw overshoot. The full paired remainder
budget controls its actual compensator using the fixed row bounds.
The initial wrong-side event is O(alpha). The reflected argument
covers the other bit. True box exits remain explicit o_j events.
Thus SFR8 is a new-law statement, not an imported change of measure.

The later normalized BSH hinge fidelity is only O(alpha/delta);
SFR does not upgrade a shrinking margin to an exponential error.

## 4. QBR: full stable square bound and positive reservoir

The identity J=delta^2-u0^2-u1^2=2delta H_delta-H_delta^2 is exact.
For every raw receiver J>=-2delta O-O^2. The product rule gives

    bJ<=-Gamma u0-Gamma u1+2e_j(u0+u1),

with both complete brackets and their true overshoots.

I checked the full stable proof of Gamma B_alpha<=C alpha^2,
including the logarithmic-square singularity in the tail rescaling
and the fixed positive integrability gap 4alpha<sigma. An independent
short proof gives the same estimate: R=sqrt(Q)>=1 is uniformly
Lipschitz in v; since r->r^(2alpha) is increasing and concave,

    |Q(v+w)^alpha-Q(v)^alpha|
       <=(1+C|w|)^(2alpha)-1
       <=C alpha log(1+C|w|)(1+C|w|)^(2alpha).

Its squared stable integral is bounded by C alpha^2 when, for
example, 4alpha<=sigma/2. The velocity cutoff adds
C M_j^2 R_j^-sigma; the position cutoff and the phase-constant
time term have no velocity jump. This includes all stable marks.

Because bB<=0,
b(2delta B+B^2)<=Gamma B. The further deterministic decreasing-time
term therefore makes the quadratic barrier's drift nonpositive.
Combining B>=O+alpha with the exact lower bound on J gives
Z2>=2delta alpha+alpha^2 at every receiving phase.

Its mean is O(alpha delta+alpha^2), using the OHR capped-height
estimate and the first two barrier moments. The remaining source
2e_j U is O(alpha^2(delta+alpha)) after the fixed-alpha classical
limit. All cutoff first and second moments have the correct
M_j R_j^-beta and M_j^2 R_j^-beta factors.

## 5. Shared scope and unresolved current

These constructions keep each newly declared row fixed before
varying prospective observation horizons. They preserve the original
bit, actual prior, complete mark family and true stop values. The
classical limit is always first at fixed alpha.

QBR is a valid alternative unshifted reservoir; BSH is a separate
cleaner inside-shifted construction. A constant reservoir subtraction
pays a native bracket but does not automatically satisfy the risk's
Gaussian clock. The exact matching coefficient r^gamma weakens the
reserve at the fine face, and a negative reservoir cannot be inserted
into PKC's positive-first-variation inequality without a new argument.
All three notes retain this distinction correctly.

Additional sources read at their use points: DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`; SGS28 v1
`fa1231816ea54067088e3007fc58c480fcb75fef`; BSH28 v1
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`.
