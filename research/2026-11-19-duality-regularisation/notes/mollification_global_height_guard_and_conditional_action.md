# A bounded height guard makes the focusing source global and pays conditional row action

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary theorem candidate; independent audit requested. The
fixed height guard removes the far-copy source region from the current
focusing construction. The retained curvature then pays CONDITIONAL
actual-law action on every preterminal interval. An inverse-likelihood
consequence requires a separate reverse-Hölder argument; it is not
inferred from forward entropy alone.

Complete inputs read: `mollification_remaining_time_stable_smoothing.md`,
blob `c4d19502b439f8e5c936203ae15d5316093458c6` (S), its independent audit;
`mollification_relative_sign_path_equivalence.md`, blob
`5769a666ea8dd0ae5c56fc226b76b6c9ae0417be` (P), its independent audit;
`mollification_focusing_union_colour_retention.md`, blob
`24a8a7425d007f8800d4ca643237b09bca4a0370` (C); the complete native ZBU32
source, blob `13364903477669cc33c67f721b252a011b191c57`, and the earlier
full contact comparison. All original classical indices and receiving
values below are literal.

## 1. Fixed bounded guards, before the classical limit

Use S's already globally nonnegative inward-corrected native fields
`g_(i,j)>=0`, i=0,1. Their own births are zero. At a contact in any fixed
compact phase set, the original classical equation and the full barrier
comparison give a deterministic upper source `S_0+o_j(1)` at fixed alpha.
Here `S_0>=1` may be chosen uniformly for sufficiently small alpha. The
inward spatial cutoff has zero derivative on that fixed compact for
large j, and its full velocity-tail charge is
`O(M_j/(alpha R_j^sigma))=o_j(1)`, since alpha<sigma. The native
approximation residual and any previously declared time correction are
included in this same `o_j(1)`.

Choose a smooth radial function chi with `0<=chi<=1`, chi=0 on B_1,
chi=1 off B_2. Fix the power cap height M>0 and radii R_v,R_x large
enough to contain both original anchors in their inner boxes. Define

    G(x,v)=M[chi(x/R_x)+chi(v/R_v)],
    g_(i,j)^G=g_(i,j)+G.                             (G1)

These radii are FIXED before the classical limit and before any
probabilistic stopping or convolution. The two guarded fields remain
nonnegative and preserve their own exact zero births. Most usefully,

    g_(i,j)^G(x,v)<M
      implies |x|<2R_x and |v|<2R_v.               (G2)

This implication uses global nonnegativity of the UNGUARDED field. It
would not be valid if one merely bounded its negative part on a growing
inner box.

At every contact allowed by G2 the transport contribution of the
spatial guard is at most `C M R_v/R_x`. The full symmetric stable
operator on the velocity guard is bounded in absolute value by
`C Lambda M R_v^(-sigma)`: split the complete radial integral using
`|delta_w^2 chi(v/R_v)|<=C min(|w|^2/R_v^2,1)`. The spatial guard is
constant under velocity receiving shifts. Hence at every active
contact the full additional source is bounded by

    delta_G=C M[R_v^(-sigma)+R_v/R_x].              (G3)

Given M and any desired delta>0, first choose R_v large, then R_x
large compared with M R_v/delta. This makes delta_G<=delta. There is
no factor M_j, no inverse alpha, and no derivative of the original
coefficient in G3.

## 2. Global source for the capped envelope

Use exactly S's inverse-Gramian metric and define the union envelope
from `g_(i,j)^G`, retaining its active original colour and contact.
Choose deterministic

    S_G>=S_0+delta_G+1,
    F(t,z)=min((U(t,z)+S_G(T-t))^beta,M^beta),
    0<beta<min(1/2,sigma/2), S_G T<M/2.             (G4)

For j sufficiently large at each fixed alpha the extra 1 pays all
fixed-compact residuals. If F is below its upper plateau, then
`U+S_G c<M`, so every active contact has `g_(i,j)^G<M` and lies in
G2's fixed compact. The classical source and every full receiving
comparison are therefore valid there. Where F is flat, its time
and transport derivative is zero and every outgoing F increment is
nonpositive; the capped concave source argument applies directly.
Consequently the transformed source is GLOBAL in the output phase,
with no exceptional far-contact term:

    partial_t F+P^- F+phi' R+(ell/2)G_phi
      <=a_0(t)F.                                   (G5)

All quantities have S's exact meaning, now using the guarded receiving
fields. The semiconcavity/BV and transform-before-convolution passage
is the same fixed-stage argument as in S and its audit. No PDE is
assigned to a plateau contact outside the classical domain.

Convolve by the SAME remaining-time stable copy P_c from S and retain
its exact derivative. The full Jensen debit j(c) is unchanged except
for replacing S by S_G. Thus the global smooth source is

    partial_t V+P^-V+a(c)L_(J_c)V+Rbar
      <=a_0(t)V+C j(c).                             (G6)

In particular the earlier noncompact-copy source Bbar_j is now absent.
The convolution may sample arbitrary output phases; G5 is already
valid at all of them. No tail probability or stopped source-domain
comparison is needed to justify G6.

The cap does NOT modify the receiving field before applying the
original operator. The new bounded guard G is explicitly present in
all original receiving values and its complete source is G3. It is
not removed from a jump-gap or silently assigned to a null set.

## 3. Native colour geometry survives the guard

The guarded sum is at least the original sum, so the native separation
`g_0+g_1>=s_alpha/alpha` is strengthened. Each individual difference
receives at most

    |G(z)-G(z')|
      <= C M[R_x^(-1)|x-x'|+R_v^(-1)|v-v'|].       (G7)

On C's fixed phase comparisons this only adds an explicit finite
Lipschitz term to C_B. It can be made small by the same radius choices.
Thus C's strict low-colour exclusion and full receiving-gap proof
apply with the guarded fields and adjusted displayed constants.

At the focal time the guarded original sets
`{g_(i,j)^G(T,.)<=h}` are still disjoint for small alpha and fixed h.
Both low-contact coordinates focus exactly as in S. The guard changes
neither the common row for the two entrances nor its common transition
family. There is no source-domain killing to remove from that family.
If an independent phase-box stopping is used for another purpose, its
literal overshoot remains an additional obligation; this construction
does not identify a stopped law with its conservative continuation.

## 4. A retained full curvature reserve

One can keep a quantitative part of Rbar which directly pays the
observed curvature. Here is an explicit coefficient check. Take the
widened interval

    ell=lambda/2, u_*=Lambda+lambda/2.

At an unsmoothed active contact write `a=delta^2 U` and
`d=delta^2 g^G` at its ORIGINAL velocity receiver. Quadratic penalty
invariance along J_c gives `d-a>=0`. For every original
`lambda<=k<=Lambda`, both signs of a give

    q_min(a)a-kd
      <=-(lambda/2)|a|-lambda(d-a).                (G8)

The generator has factor one half. Thus the untransformed source
reserve contains `(lambda/4)int |a|nu`. On applying phi, write
`r_++r_-=phi' a-delta^2 F`, with each concavity remainder nonnegative.
Their full integral is `2G_phi`. S's metric payment leaves
`(ell/2)G_phi=(lambda/4)G_phi`. Hence the surviving costs contain

    (lambda/4)phi' int|a|nu +(lambda/4)G_phi
       >=(lambda/8)int|delta^2 F|nu.                (G9)

On the plateau phi'=0, `delta^2 F<=0` and its integral in absolute
value is `2G_phi`; the same inequality holds. The cap-boundary passage
retains this nonnegative inequality in the same local L1 sense.

After convolution the triangle inequality gives

    Rbar(t,z)>=c_R C_V(t,z),
    C_V=int|delta_(J_cw)^2 V(t,z)|nu(dw),
    c_R=lambda/8.                                  (G10)

One may reduce c_R if reserving an additional fixed portion for another
annular cost. The displayed version spends exactly the retained
curvature/concavity portion in G9; original contact-gap costs remain
available in addition. The Jensen debit is separately on the right
of G6 and does not erase G10.

## 5. Conditional action under the actual global law

Use P's relative selector with reference multiplier `b(t)=m+a(c)`:

    q=b-r_* D_w/sqrt(D_w^2+e(c)^2 V^2),
    D_w=delta_(J_cw)^2 V.

Its globally valid source now reads

    partial_t V+L_q V+Rbar <=a(t)V+j_0(t),
    a=a_0+a_e, j_0=Cj,                              (G11)

where a and j_0 are deterministic integrable functions and all earlier
sign-source charges are retained. At every preterminal time

    (S_G c)^beta<=V<=M^beta.                         (G12)

The elementary inequality `x^2/(x^2+y^2)<=|x|/(2y)` and G10 imply

    int|q-b|^2nu <=C C_V/(e V)<=C Rbar/(e V).        (G13)

Unlike the global action bound from relative kernel derivatives, this
is an ACTUAL source-reserve bound with no explicit `l(c)^(-sigma)`.
Stable interval constants also make it comparable to the quadratic
action of `b/q-1` against the q compensator and to both instantaneous
relative-entropy integrands.

Fix t_0<T, put `m_0=(S_G(T-t_0))^beta` and
`e_min=min_[0,t_0] e(T-t)>0`. The log chain rule gives

    (partial_t+L_q)log V
      <=a+j_0/V-Rbar/V-Gamma_log,
    Gamma_log=int q[V'/V-1-log(V'/V)]nu>=0.          (G14)

At finite annuli this is an exact chain calculation. On the fixed
preterminal interval V is bounded above and away from zero, smooth in
phase, and has the full derivative/action bounds in P. Pairing and
localization therefore pass the full mark integral; nonnegative
remainders pass by Fatou. The already constructed actual P-law is used
throughout.

For EVERY stopping time tau<=t_0, its conditional Dynkin estimate yields

    E_q[int_tau^t_0 Rbar/V dt | F_tau]
      <= log(M^beta/m_0)
         +int_0^t_0 [a(t)+j_0(t)/m_0]dt.            (G15)

The bound is uniform over the state at tau. Combining with G13 gives
the conditional quadratic-action bound

    E_q[int_tau^t_0 int|q-b|^2nu dt |F_tau] <=K,
    K=(C/e_min)[beta log(M/(S_G(T-t_0)))
                   +int_0^t_0(a+j_0/m_0)dt].        (G16)

There is no source-validity exit or hidden future event in this bound.
Its dependence on a_e, e_min, M, and the smoothing/Jensen choices is
explicit. G16 is stronger than an entrance-only expected-action bound.
It does NOT by itself assert an inverse likelihood moment; that needs
a conditional reverse-Hölder construction for the actual inverse
stochastic exponential. A small exponent there can be exponentially
small in K, so replacing it by an unproved `c/K` would be material.

## 6. What remains for the colour-retention gate

The global guard removes the previous need to compare an alive
reference component with a source-stopped population. G16 supplies a
uniform conditional-action resource without the explicit negative
power of the kernel scale. However a_e and j_0 still depend on that
scale, and the colour-retention source budget is not automatically
small compared with a resulting common component. The exact C17
parameter inequality must still be verified after any likelihood
improvement. No target closure or arbitrary measurable-row endpoint
regularity is claimed here.
