# Arbitrary Borel focal clocks: finite-head original realization

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete proper-class strengthening; independent audit requested.
The finite-head realization interface was independently discussed with
`/root/binary_current`; this file freezes its full argument for review.

Exact inputs:

- RSH, `root_reciprocal_sparse_local_holder.md`,
  `0068a879fb27a210bcb8cea35635da2ae98b4b0f`, with scoped closure audit
  `coupling_audit_reciprocal_sparse_holder.md`,
  `872ed1d05fc93e5d88b5dc8fbf9305c1c641085c`.
- CMS, `coupling_critical_mark_sobolev_entropy.md`,
  `6eb65bf51ef6c5830d713226ca219a5dbd142e3f`.
- PEA, `root_factorized_power_occupation.md`,
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`, with full independent
  `coupling_audit_factorized_power_occupation.md`,
  `4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f`.
  Only its scalar actual-law phase occupation AC consequence is used.
- SCH, `trace_sparse_spectrum_holder_class.md`,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`, and its exact inherited
  STF/STE/DSC/OCM/OLU/TFS chain. Their hypotheses remain as in RSH.

## BCR1. Strengthened statement

Keep the supplied GLOBAL coefficient class and positive live cone of
RSH, with a fixed common bounded even annular profile in H^(sigma/2)
as permitted by CMS. Allow each finite real function m_j(x) to be
arbitrary Borel measurable. No countable-reset continuity assumption
is needed for the local classical Holder conclusion on J1.

The smooth positive scalar prefactor g has fixed upper/lower bounds,
as in RSH's fixed smooth global data. The
velocity cutoff chi vanishes in a neighborhood of zero; the original
RSH cutoff and its bounded global data are retained. The global formula
and its a.e. agreement with the equation coefficient are still supplied
hypotheses. Arbitrary shell phases are permitted exactly as in RSH.

This conclusion does not assert existence or uniqueness of the full
arbitrary-Borel original state martingale problem. It realizes every
classical prelimit with a finite-head original coefficient, pays its
test-equation debit, and then uses stable controlled compactness.

## BCR2. A scalar reference law and its phase occupation

The reference multiplier is

    k_base(v,w)=a0 g(v).

It has a conservative actual kinetic realization from every initial
probability. Choose 0<lambda_0<inf_v a0g(v). The approximating multiplier

    lambda_0+[a0g(v)-lambda_0] 1_(|w|>delta)

has a literal construction: an additive lambda_0-stable reference plus
finite dominating Poisson proposals on |w|>delta, accepted with the
displayed state-dependent bounded excess ratio. Every approximant is
even and has the same stable bounds. The smooth-test generator error
from a0g is at most C||partial_vv phi||_infinity delta^(2-sigma).

The already established stable controlled compactness therefore gives
a conservative subsequential actual limit. Here the prescribed scalar
test generator is continuous in phase, because g is continuous. Thus
the uniformly vanishing test error and the usual localized martingale
passage identify the limit with the exact scalar state generator.
No exceptional-base issue arises in this scalar construction. Stable
maximal bounds give compact containment; arbitrary initial probabilities
follow by first restricting the initial law to large compact sets.
The limiting drift is zero and the continuous velocity martingale is
zero, by the same stable characteristic compactness used in RSH/OLU.

This existing reference law satisfies PEA with the one-dimensional
factorization b(v)=a0g(v), c(w)=1. Thus its phase occupation is AC on
every finite time horizon. The quantitative power estimate is more
than needed here. The conclusion also holds with either initial tag
and after an initial mixture, since PEA permits any initial probability.

## BCR3. Every finite original head has an equivalent actual law

For N<infinity retain exactly the first N original shell terms:

    k_N(t,x,v,w)=g(v)[a0+epsilon chi(v) sum_(j<=N)
           cos(n_j t+m_j(x)/v+theta_j)rho(M_j w/v^2)].

The convention at chi=0 is the one in RSH. The multiplier ratio
gamma_N=k_N/(a0g) lies between 1-epsilon/a0 and 1+epsilon/a0,
strictly separated from zero. Its difference from one is supported
away from w=0, uniformly in the state for this N. Indeed, wherever
chi(v)!=0, |v|>=v_* for a fixed v_*>0, and an active head term requires

    |w|>=v_*^2/M_N.

The reference stable intensity of this mark region is finite and
uniformly bounded in the state. No regularity of m_j is needed.
The likelihood changing the reference jump intensity by gamma_N is
a true L2 martingale by the localized square/Gronwall argument with
this deterministic finite rate. Its log is a finite sum of bounded
log ratios plus a finite compensator integral, so its terminal value
is strictly positive. The finite-horizon path laws are equivalent,
and the original initial law, including its tag, is preserved.

Under the new law the actual jump compensator is exactly k_N nu dt.
The drift correction is the integral of

    1_(|w|<=1) w [k_N-k_base] nu(dw),

which is absolutely convergent for this finite head and is zero by
increment evenness. The identity X'=V remains unchanged. Thus this
constructs a genuine original finite-head state law, for arbitrary
Borel phases, not only a relaxed or averaged coefficient.

Equivalence transfers zero occupation of every joint time/phase null
set from the scalar reference. In particular the new finite-head law
has phase occupation AC. The equivalence and its constants need NOT
be uniform in N. Only this exact null-set conclusion is used here.

## BCR4. The original classical equation debit tends to zero

In the inherited inner classical construction fix a prelimit index j
and its compact smooth test cut from the ORIGINAL classical function,
as in OCM. Keep its supplied global coefficient and omit only shells
above N. On a stopped compact phase region the resulting generator
debit is bounded by

    C_j ||partial_vv test_j||_infinity
                           sum_(l>N) M_l^(sigma-2).   (BCR4.1)

For sufficiently fine shells this is the centered second-difference
bound: the receiving marks have size O(1/M_l), their stable mass is
O(M_l^sigma), and the velocity prefactors are bounded on the stopped
region. The bounded profile suffices. Geometric growth and sigma<2
make the series tend to zero. After a kinetic normalization the
individual constant may depend on its fixed scale; no uniform bound
in j is needed before choosing N.

Choose N=N_j so large that BCR4.1 is at most 1/j on the required inner
stopping region. The original receiving-tail cutoff error is retained
unchanged. The original PDE and the global extension agree almost
everywhere in the base and mark variables. BCR3's exact phase occupation
AC pays all their exceptional bases under the finite-head law. Thus
the integrated source bound is precisely the inherited original source
plus the receiving-tail error plus 1/j.

It is unnecessary to upgrade the equation at exceptional points by
generator continuity. Arbitrary Borel m_j are permitted. No PDE for
the solution with a newly selected limiting coefficient is substituted.

The actual overshoot, stable beta moments, square uniform integrability,
tag retention, and stopped test martingale passage are now exactly the
OCM/RSH original-classical argument. The limit is an actual uniformly
stable controlled law with the required sharp-field martingale. The
full original Borel coefficient is not identified in that limit and
does not need to be.

## BCR5. Uniform reciprocal comparison survives the realization

Each finite-head coefficient is still the same original reciprocal
formula, with coefficients of all later shells set to zero. CMS gives
the two reciprocal entropy rates with constants independent of the
number of retained shells, their first scale, and the Borel m_j.
BCS likewise allows missing shells and arbitrary measurable clock
phases and velocity frequencies, with the same variation budget and
digit cost. Its constants are uniform in that head and in the spatial
lattice scale.

Consequently RSH3's conditional comparison holds for these EXACT
finite-head original futures with a head-independent error
O(ell^(sigma/2)+ell^sigma). Conditioning on a retained past event
does not require a uniformly bounded likelihood from BCR3: after the
law is constructed its actual finite-head characteristics suffice
for CMS/BCS, uniformly over its conditioned initial probability.

On the inner original blowup scales ell_j tending to zero, that error
vanishes. The local conditional L2 estimate passes first to each
fixed-alpha sharp law and then to the outer immutable-tag law, by the
already audited RSH4--5 dual and past-cylinder arguments. Tagged full
support and local density-cylinder communication give the same
contradiction. This proves BCR1's strengthened proper-class conclusion.

The original unrestricted target still permits unrelated rough radial
profiles, unbounded spatial frequency complexity, and kernels lacking
the supplied reciprocal sparse representation. Those cases are not
covered by this theorem.
