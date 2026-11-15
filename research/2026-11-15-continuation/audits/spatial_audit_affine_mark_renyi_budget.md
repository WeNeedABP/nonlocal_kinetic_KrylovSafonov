# Independent audit of the affine holding-clock mark Renyi budget

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND in the written auxiliary scope.**
This is a mathematical review, not formal verification or a target proof.

## Exact version and independence

Reviewed in full:
`../notes/lag_affine_holding_clocks_have_a_partition_independent_mark_renyi_budget.md`,
HMR v1, blob `9db27a26fd33e34c0d8368073f8977ee08c5ad4d`.

The reviewer did not derive HMR's tail mechanism or its
reference-to-mixture conversion before this audit. The note discloses
contributions from /root and /root/independent_route. The reviewer had
previously audited DWG and, for QFO, inspected FAE; both exact source
texts were reopened for this review:

- DWG `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- FAE `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`.

The new claim concerns the auxiliary frequency holding clocks of the
actual Fourier expansion. It does not claim the same clock law for
physical kinetic trajectories.

## 1. Probability normalization and continuous-mark majorant

The normalization of nu_sigma makes
P_eta=(1-cos(eta.w))nu_sigma/|eta|^sigma a probability for eta!=0.
For a nonconstant or nonzero constant affine frequency, the integrated
rate J tends to infinity, so c|eta(s)|^sigma exp(-cJ(s))ds is a
probability. Isolated zeros of eta have zero holding probability. The
identically zero case has no transition and is separately excluded.

The reference m_R is normalized by stable scaling: setting u=Rw
cancels its prefactor R^(-sigma) against the scaling of nu_sigma.
Writing theta=|eta|/R, the density ratio is bounded by

    2 Z_sigma theta^(-sigma)
           min(theta^2 |u|^2,1)/min(|u|^2,1).

The quotient is at most one for theta<=1 and at most theta^2 for
theta>=1. This proves HMR2 with a structural constant and requires
no lower bound on the oscillatory numerator.

## 2. Both normalized affine tails, including small slopes

The change z=sR^sigma is correct and gives
|a|+|b|^(1/(1+sigma))=1. In particular |a|,|b|<=1.

If |b| is bounded below, projection on its direction bounds the time
spent in a ball of radius r by 2r/|b|. Multiplication by the maximum
clock rate c r^sigma proves the required r^(1+sigma) bound. If b is
small, then |a|>=1/2. For r<=1/4, no visit is possible before
1/(4|b|), and the norm during that initial interval is at least 1/4.
The survival factor exp[-c 4^(-1-sigma)/|b|] uniformly absorbs the
factor 1/|b| in the visit-length estimate. The ranges r>=1/4 and b=0
are handled correctly by increasing the structural constant.

For L>=2 the first outward crossing time z_L is at least L-1 because
|b|<=1 and |a|<=1. The affine norm cannot return below L after this
crossing. A direct verification of the endpoint action lower bound is
to restrict to the final quarter of [0,z_L]: there the affine norm is
at least L/2 by the triangle inequality and |a|<=1. Hence the action
is at least 2^(-sigma-2) z_L L^sigma. This proves the stated
exp[-c' L^(1+sigma)] upper tail. No convexity at sigma<1 is needed.

Layer cake then gives the two power excesses over one bounded by
C delta for 0<=delta<=1/2. The small-radius denominator
1+sigma-sigma delta stays positive, and the large-radius integral is
uniformly finite. Thus HMR4 has the important near-one form exp(C delta),
rather than a fixed constant which would survive at delta=0.

## 3. Renyi conversion to the actual mark mixture

HMR5 follows from int L_s dm_R=1 and the pointwise density ratio
bound raised only to the extra power r-1. All constants are independent
of the effective incoming radius and the mark partition.

For HMR6 write q=p-1 and use the JOINT law dmu(s)P_eta(s)(dw).
Holder with exponents 1/(1-q) and 1/q gives

    E_joint (L_s/barL)^q
      <= [E_joint L_s^(q/(1-q))]^(1-q)
                               [E_joint barL^(-1)]^q.

The second expectation equals m_R{barL>0}<=1. The first equals the
reference moment of order r=1/(1-q)=1/(2-p). Its exponent after
Holder is C(r-1)(1-q)=Cq. The left side is exactly the pth likelihood
moment against dmu(s)barP(dw). Thus all powers in the conversion are
correct for 1<p<=4/3; a direct Renyi chain-rule equality is not used.
Zero-mixture-support sets are null under the joint law.

Restriction to a finite remaining holding horizon preserves these
upper bounds because the integrand is nonnegative and the reference
mixture is kept equal to the COMPLETE-holding mixture. The explicit
warning against renormalizing this restriction is essential and correct.

## 4. Routing, finite-word iteration, and final survival

Jensen on every physical cell gives the mark-weighted likelihood
moment. Splitting its probability equally between two cosine signs
does not alter that moment. This is invariant under subdivision of a
cell with identical phase data because it comes from the continuous
physical-mark probability before routing.

DWG3's prefactor is A_j/2 evaluated at the incoming affine frequency.
Consequently allocating damping c to that holding interval gives
exactly rho_c dmu(s)pi_j(s)/2, with rho_c=|epsilon|/c. The corresponding
reference uses dmu(s)barpi_j/2. HMR8 is therefore the correct likelihood
moment for one step, including the power rho_c^p.

At every prefix the reference law is allowed to depend on the actual
incoming prefix state. Conditional integration proves HMR9 by induction
on the finite word length. Restricting to ordered ages within the true
horizon only decreases these nonnegative integrals. If W_K includes
the last free interval's c-survival factor, that factor is at most one
and also decreases the likelihood moment; it need not be turned into
an additional transition. Missing marked outcomes can terminate the
reference tree. No infinite-tree construction or nonexplosion assertion
is needed.

At p=1 the multiplier is exactly rho_c<1, while the excess Renyi
constant tends to one. Hence a p>1 with a strict geometric multiplier
exists at every fixed reserve |epsilon|<c. Choosing c<a_0 leaves the
positive unused stable action claimed in the note.

## 5. Precise surviving limitation

The result supplies a genuine partition-independent finite-word
likelihood budget. It does not make the reference word measure Q_K
independent of the common observation parameters (n,t). Its incoming
affine center and slope retain that dependence. Therefore HMR9 cannot
be multiplied directly by DWG's unweighted fixed-word lattice/time
localization estimate. A common-output bound for the reference family
remains required.

No physical-law replacement, arbitrary-age-prior theorem, all-order
occupation density, or unrestricted target regularity follows from
this audit. The note states these restrictions accurately. No change
to the frozen source was required.
