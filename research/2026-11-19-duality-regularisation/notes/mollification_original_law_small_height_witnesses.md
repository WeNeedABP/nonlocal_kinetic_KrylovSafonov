# Original own-law witnesses give uniform small-height contact confinement

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary consequence of the new small-floor barriers and the
inherited original martingale laws; independent audit requested. This
is an ordinary-population witness argument, not a relative rare-cohort
or communication estimate.

Complete inputs:

- `root_small_floor_barriers_and_two_colour_contact_compactness.md`,
  blob `dbcd04ebd430f3ff726be9009ba895f32bc24c99`, independently
  audited at `a2f7f5d3756943d43e8cb45be70758c25189965f`;
- MAP29, blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, and its
  complete audit `a58028c2d0efe333b45b133ed3beffce84c4996d`;
- the quantitative cone gap, blob
  `4a6711adc189d4be761ff27f1fc9906d98a22a21`, with independent
  audit `b086cdd1f707c991b7d5205d074340bf8fbc441d`.

Retain the OLD structural beta,tau of that cone theorem. Choose the
NEW barrier floor c_delta and height H as in the small-floor theorem,
for instance c_delta<=beta/16 and 0<H<=beta/16. All new barrier
constants are finite after that choice. They are allowed to depend
on delta, which was fixed after beta.

## 1. Source height on the actual original own histories

MAP/MRP supplies, from each exact native anchor z_i, an ORIGINAL
conservative kinetic law Z^i=(X^i,V^i) such that

    U(t,Z_t^i) is a genuine uniformly integrable martingale,
    E_i U(t,Z_t^i)=i,
    dX_t^i=V_t^i dt,

with the unchanged predictable source-even stable bounds. The two
laws may differ and need not belong to a common Markov family.

Use exactly the new small-floor fields

    h0=(U-1+B_1+C_* alpha t)/alpha,
    h1=(B_0-U+C_* alpha t)/alpha.

On its own actual path, the centered opposite barrier has material
derivative `(V-v_opposite).grad_x B`, bounded in absolute value by
C alpha, and full vertical stable generator bounded by
C alpha A_sigma(delta). It starts at exactly one. Consequently,
for a structural C_w depending on the fixed delta,

    E_i h_i(t,Z_t^i)<=C_w t,       0<=t<=1.           (W1)

The same upper estimate holds at every bounded OWN stopping time:

    E_i h_i(theta,Z_theta^i)<=C_w E_i theta.         (W2)

This follows by subtracting the true U martingale and using the
barrier's actual upper drift bound. The full receiving tails and
literal exit values are justified by the same subcritical UI passage
as MAP. A nonnegative submartingale convention is not required for
(W2); the upper compensated drift is sufficient. Increasing C_*
could also make the slacks submartingales, but is unnecessary here.

## 2. A bounded whole-path witness exists for each color

Let theta_i be the first time h_i(t,Z_t^i) reaches H/2. Global
nonnegativity and (W2) give the honest maximal estimate

    P_i(theta_i<=T0)<=2 C_w T0/H.                    (W3)

The field along the original cadlag path is cadlag. The endpoint of
an upward jump is kept, so its overshoot only strengthens this bound.

The original upper stable estimate, with no change of row, also gives

    P_i(sup_(t<=T0)|V_t^i-v_i|>1)<=C_v T0.          (W4)

Choose once

    0<T0<=min(1,H/(8C_w),1/(4C_v)).                 (W5)

The event on which BOTH the height stays below H/2 and the velocity
increment stays at most one throughout [0,T0] has positive probability
(at least one half, up to the immaterial equality convention at the
threshold). One may decrease T0 or use H/3 if a strict numerical margin
is desired.

Choose one actual path from that event for each color. This proves the
existence of witness curves z_i^w(t) such that for EVERY t in [0,T0],

    h_i(t,z_i^w(t))<H/2,
    |v_i^w(t)|<=|v_i|+1,
    |x_i^w(t)|<=|x_i|+T0(|v_i|+1).                  (W6)

The phase compact in (W6) is independent of alpha. Choosing one path
here is only a deterministic existence argument; it does not construct
or reweight a new law. One could instead use (W1), (W4) separately at
each deterministic time if no whole-path witness is needed.

For every |c|<=C_f, the SAME witnesses have bounded forecast
coordinates `a_i^w=x_i^w+c v_i^w`, with a bound depending only on
C_f and the anchor compact. Thus they can be used for any bounded
forecast strip after enlarging its fixed output bound to contain them.

## 3. Unconditional uniform small-height confinement on those strips

Fix arbitrary finite A_f,C_f. For every sufficiently small alpha and
every t<=T0, consider ANY original point

    z=(a-cv,v),      |a|<=A_f, |c|<=C_f,
    h_i(t,z)<=H.                                     (W7)

Pair it with the bounded opposite-color witness z_(1-i)^w(t). Both
points lie in one fixed enlarged forecast strip and both have height
at most H. The independently audited small-floor paired theorem gives

    |v|+|x|<=R(A_f,C_f,H,delta,d,sigma,lambda,Lambda), (W8)

uniformly as alpha decreases. Therefore every small-height contact of
either color in a bounded forecast strip is uniformly confined through
the same structural short horizon T0. The witness existence premise
has now been supplied by the actual ORIGINAL own laws.

In particular set c=0. On every bounded original-position set,

    {v:h_i(t,x,v)<=H},     t<=T0,

lies in one velocity ball independent of alpha. This is useful for
the literal focal velocity infimum and for original full-receiver
averages. The radius need not be small, and the theorem is only for
the structural SMALL height chosen above.

The same conclusion follows directly from the cone gap and the bounded
witness: for a far point in (W7), the pair is in the velocity cone,
the new opposite barrier floor contributes at most c_delta, and

    beta D^alpha<=H+H/2+c_delta+o_R(1)<beta

for large D>=1. The paired theorem's first-bounded-witness step is
not needed in this corollary because (W6) already gives that bound;
its proof remains a stronger purely deterministic result without
an actual-law witness premise.

## 4. Classical approximations and source buffers

For the complete corrected classical fields h_(i,j), use a strict
height threshold below H. At each fixed alpha choose j so the
uniform approximation error divided by alpha is smaller than the
height margin, and so the witness compact lies inside the original
approximation and source boxes. The same points z_i^w(t) then have
classical height below H. Corrected low candidates in the approximation
box inherit a native low-height bound with the same harmless margin;
outside twice that box the unchanged 2M_j correction excludes them.

Applying (W8) puts every such classical contact in the common uniform
compact, eventually inside the original equation box. The source
correction and every true original receiving value remain exactly
those of the new-barrier ZBU construction. The classical index is
still chosen at fixed alpha before the outer native limit.

## 5. What this does not estimate

The original witness paths were selected from a high-probability
ordinary event. Their existence does not imply that a particular
rare reset cohort meets the low-height event with any fixed relative
probability. Bounds such as C_w T/H cannot be subtracted from a much
smaller T^(1+sigma) or T^P cohort without another argument.

Likewise, a common terminal spatial point supplies no free curvature
cost at that single time. The new result provides a uniform original
contact/source buffer at small height; it does not itself provide a
common receiving population, immutable color retention or a complete
proof of the target theorem.
