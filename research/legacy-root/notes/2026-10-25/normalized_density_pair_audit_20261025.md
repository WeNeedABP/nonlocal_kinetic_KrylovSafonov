# Whole review of the density-power normalized pair interface

CANDIDATE_VERSION:
`normalized_density_pair_probe_20261025.md`, complete NDP1--NDP4,
whole-file Git blob `356625aaa41416d3491ef8848f78f7bf795e50c7`.
The reviewer read the complete source and verified its bytes.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Manual reconstruction by the separate worker `/root/compactness_rigidity`
at the parent's request. The reviewer shared the research context but did
not derive the source's normalized pair test. After independently checking
the identities, the reviewer received a message from `/root/backward_coupling`
reporting an overlapping reconstruction of NDP1--3 with the same signs and
spatial-integrability checks. That overlap is disclosed; this is not a
fresh-context or formally independent certificate. No proof assistant was
used.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the spatially averaged source-velocity kernel construction, including
joint measurability and evenness; measure-valued velocity laws; endpoint
normalization and its q range; collision coercivity and bounded killing;
both exact transport identities; the q=1 cancellation; the complementary
far-pair estimates; and spatial cutoff removal under the stated first-moment
scope. The note's NDP4 interaction closure is explicitly open and is not
certified. No spatial Lq estimate or target Holder theorem is included.

VERDICT: **NO_GAP_FOUND for the complete stated identities and bounds at
the frozen version. The proposed interaction closure remains unproved.**

ISSUES:
No material gap or required source change was found. The first velocity
moment assumption must be retained in the locally time-integrable sense
used by the weak transport tests and cutoff removal. For the concrete
full-kernel class above sigma one, or the class with large jumps removed
and their bounded killing retained, this follows from the stated integrable
initial moment and the usual jump-moment estimate. Removing large jumps
does not repair a nonintegrable initial velocity law, which is not covered
by the source's explicit moment hypothesis.

The averaged kernel is conditioned on the **source velocity**, not merely
on the source spatial point. Arbitrary spatial/velocity-boundary killing
of the reference law would add a new loss measure and is excluded. These
are retained hypotheses, not extensions inferred by this audit.

MOST_FRAGILE_STEP_RECONSTRUCTED:

## 1. The averaged kernel is a genuine source-conditioned kernel

Let `f_delta(t,x,dv)=int rho_delta(x-y)mu_t(dy,dv)`. To make the averaging
jointly measurable, use the finite even reference increment measure

\[
 \nu_0(dw)=(1\wedge|w|^2)|w|^{-1-\sigma}\,dw.
\]

The measure obtained by integrating
`rho_delta(x-y) k(t,y,v,w) mu_t(dy,dv) dt dx nu_0(dw)` is between lambda
and Lambda times
`f_delta(t,x,dv)dt dx nu_0(dw)`. Its Radon--Nikodym derivative defines
the averaged coefficient jointly in `(t,x,v,w)`. Symmetry of the original
coefficient and of nu_0 implies evenness almost everywhere; replacing the
representative by its average at w and -w gives an even representative
without changing the weak equation or the bounds.

For a bounded smooth velocity test, the centered second difference divided
by `1 wedge |w|^2` is bounded, so this RN construction reconstructs the
actual smoothed forward operator. The same source-conditioned construction
applies to bounded killing. For a retained kernel, the bounds are preserved
on its retained increment region. No derivative of the averaged coefficient
is needed in the subsequent identities.

Spatial smoothing commutes with the linear transport term because v does
not depend on x. It also gives
`|partial_x f_delta|<=C delta^(-1) f_delta` as a velocity measure.
Thus the spatially smoothed law has exactly the structure used in NDP2--3,
even if its velocity marginal has no density.

## 2. Endpoint scaling, collision, and killing have the claimed signs

Since `0<=B<=m^2`,

\[
 0\le I=r^\sigma\int m^{q-2}B
       \le r^\sigma\int m^q
       \le C r^\sigma\delta^{1-q}
\]

for a subprobability law. At `delta=Lr^(1+sigma)`, the dyadic exponent is
`sigma-(1+sigma)(q-1)`, positive exactly in the stated open q range.
That range is nonempty and lies below two.

Collisions conserve m, so they act only on B. The two-copy difference
kernel has coefficient equal to the sum of the two source-conditioned
coefficients (with a sign reversal for one increment, harmless by evenness).
It remains in the doubled ellipticity class. When `|V-W|<=r`, psi is at
its maximum, so all centered increments are nonpositive; a fixed annulus
has both receivers outside its support and gives strict negativity.
The global C2/stable-tail bound pays the complement. This proves NDP2.3
without pair symmetry between the two source velocities. A retained
operator must retain that annulus, as explicitly required in the source.

If the averaged killing rate is k, put `a=int k f<=Km`. Then
`m_t=-a` and
`B_t=-int int psi(k(v)+k(w))f(v)f(w)<=0` for this part of the evolution.
The negative density exponent contributes

\[
 (q-2)m^{q-3}(-a)B\le(2-q)K m^{q-2}B.
\]

This is the claimed upper killing cost. Its sign is not incorrectly
declared favorable; it is paid by `Kr^sigma int m^q` and may be absorbed
only at sufficiently small r.

## 3. The coefficient 3-q and the complementary q=1 cancellation

During transport, `m_t=-(bm)_x` and, by symmetry of psi,

\[
 B_t=-2\iint\psi((v-w)/r)v\,f_x(dv)f(dw).
\]

Separate `v=b+(v-b)` and use
`B_x=2 int int psi f_x f`. The first two transport pieces in the
normalized derivative are

\[
 -(q-2)\int m^{q-3}B(b_xm+bm_x)
                 -\int b m^{q-2}B_x.
\]

Integration by parts of the second term cancels the `b m_x` pieces and
leaves `[-(q-2)+1] int m^(q-2)B b_x`, namely the factor `3-q`.
The residual term is exactly the last term of NDP3.1.

For the complement zeta, the full constant test gives

\[
 \iint(v-b)f_x(dv)f(dw)=m(j_x-bm_x)=m^2b_x.
\]

Substituting `B=m^2-B_zeta` and replacing the psi residual by this full
term minus its zeta residual changes the coefficient of `m^q b_x` to
`(3-q)-2=-(q-1)`. This reconstructs every sign in NDP3.2. At q=1 and
psi identically one, both complementary terms vanish and the remaining
coefficient is zero, exactly as mass conservation requires.

## 4. The far-pair upper bound uses only a first moment

The smoothed derivative bound gives

\[
 |b_x|\le C\delta^{-1}E|V-b|
       \le C\delta^{-1}E|V-W|.
\]

Let `K_r=E[|V-W|1_(|V-W|>r/2)]` under the two independent posterior
copies. Because zeta is zero on `|V-W|<=r`,

\[
 E\zeta\,E|V-W|\le C K_r.
\]

Indeed the near part of the second expectation is at most r/2, and
`r P(|V-W|>r)<=K_r`; the far part is bounded directly by K_r.

For the residual term, introduce an independent posterior U and use
`|V-b|<=E_U|V-U|`. In
`E[zeta(V-W)|V-U|]`, the part `|V-U|<=r/2` is bounded by
`(r/2)P(|V-W|>r)<=K_r/2`. On its complement, discard zeta and use the
same pair-law first moment K_r. This proves NDP3.3 without pretending
that the two factors involving V are independent. The coefficient
`q-1` on the remaining mass-compression term gives NDP3.4. Multiplying
by r^sigma at the kinetic scale leaves the pure near contribution
`C(q-1)/L` and the explicitly unpaid far factor `C/(Lr)`.

## 5. Measure laws and spatial cutoff removal

For fixed r and delta, B is a bounded smooth two-copy test in velocity,
with the spatial smoothing factors included. The weak equation and the
first moment justify its transport derivative. On compact spatial sets,
the positive smoothed mass is bounded below over compact time intervals,
so the normalization has the ordinary local chain rule. The resulting
global derivative terms are integrable: for example,

\[
 \int m^q E_{\pi_x}|V|\,dx
       =\int m^{q-1}\int|v|f(x,dv)\,dx
       \le\|m\|_\infty^{q-1}\iint|v|f(x,dv)dx.
\]

This pays the derivative terms and the boundary flux
`b m^(q-2)B`, whose magnitude is at most `m^(q-1) int|v|f`.
Smooth spatial cutoffs therefore disappear by dominated estimates.
The same check remains valid at the q=1 consistency test. An arbitrary
boundary-loss measure of a killed reference law is not among these
transport/collision/killing terms and cannot be silently added.

SOURCE_AND_HYPOTHESIS_CHECKS:
Every displayed NDP identity and estimate was reconstructed directly from
its stated profiles, the actual weak equation, and the kernel bounds.
No external theorem or a new conditional-mean regularity assumption was
used. The source's RN construction and weak two-copy testing were made
explicit above. The actual-law first-moment and no-physical-boundary
scope is essential and is preserved.

The endpoint exponent does leave room for a fixed q above one, but neither
the signed q=1 defect nor the far posterior fraction has been paid. The
source correctly notes that broad regular velocity distributions already
prevent an all-state `O(r)` bound on the far first moment. Taking absolute
values therefore does not close the identity. This review validates an
open coercivity interface, not an Lq theorem or a target resolution.
