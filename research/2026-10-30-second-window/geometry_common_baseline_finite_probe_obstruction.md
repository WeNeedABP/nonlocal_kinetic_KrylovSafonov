# A common baseline: finite smooth tests and the exact measurable separator

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: exact occupation-payoff separator and static finite-moment
diagnostic. The latter is not a kinetic law. Neither is a counterexample
to the authoritative Holder problem.

This follows FPS's fixed-family scalarization theorem. Its laws may all
be equivalent to one limiting tagged baseline, with density bounds
depending on the family. The issue is whether the common baseline label
itself supplies one finite smooth contradiction. The results below
identify exactly what is and is not supplied by that equivalence.

## CBF1. One bounded MEASURABLE occupation payoff separates the classes

Let P be an actual limiting baseline on [0,T], with both initial tag
masses positive and

    I=chi(t,X_t) for dt times P-almost every point.

Let mu be its initial tagged phase law. Fix 0<t0<t1<=T and let Q_m
be the scalar kinetic law from the SAME mu. Define

    d_chi(t,i,x)=|chi(t,x)-i|,
    A_chi(i,z)=E_(m, initial (i,z))
                   [(t1-t0)^(-1)integral_t0^t1 d_chi(t,i,X_t)dt],
    F_chi=(t1-t0)^(-1)integral_t0^t1 d_chi(t,I,X_t)dt
                                                   -A_chi(I,Z0).

The payoff is bounded in [-1,1] and E_(Q_m)F_chi=0. For EVERY
Q absolutely continuous with respect to P and with the same initial
joint law,

    E_Q F_chi=-E_mu A_chi.                              (CBF1)

The right side is strictly negative. To see this, let h_i(t,x) be the
scalar law's unnormalized spatial density of tag i. The scalar position
noise has characteristic function

    exp[-c_(d,sigma)m |xi|^sigma t^(1+sigma)/(1+sigma)].

Its integrable Fourier transform gives a continuous density. A single
globally positive finite-channel jump, on a time interval bounded away
from the terminal time, gives a positive lower density component on
every compact; hence this density is strictly positive everywhere.
Mixing over any initial tagged measure preserves that positivity.

For each t, writing B_t={x:chi(t,x)=1},

    E_(Q_m)d_chi(t,I,X_t)
       =integral_(B_t) h_0(t,x)dx+integral_(B_t^c)h_1(t,x)dx
       >=integral min(h_0(t,x),h_1(t,x))dx >0.

The initial positive masses and compact containment also give a
uniform positive lower bound on a common compact for t in [t0,t1],
as in FPS's scalar transition argument. Therefore

    E_mu A_chi>=eta_(mu,t0,t1)>0,
    E_Q F_chi<=-eta_(mu,t0,t1).                          (CBF2)

Using an occupation band avoids every exceptional deterministic-time
trace issue. This is an exact single bounded-payoff separation from
the scalar law. It does NOT belong automatically to FPS's finite
smooth generator-probe class.

The bounded-payoff global-value constructions do not contradict CBF2:
the enriched/equivalent law class need not contain a scalar law, and
minimizing a bounded payoff over that class cannot change its already
immutable bit. To turn CBF2 into a contradiction, one would have to
extend scalarization to this particular measurable payoff or control
its approximation error under the MATCHING constructed law.

## CBF2. Why scalar backward smoothing does not silently solve the trace

One might replace chi by a scalar backward extension or smooth
approximation, use FPS, then remove the smoothing. This changes the
payoff. A bounded measurable source is not a compact smooth generator
test, and convergence under the scalar law does not imply convergence
under P or its differently weighted equivalent laws.

For the simplest terminal illustration, suppose a baseline-good
terminal section has chi(T,x)=1 only on a Lebesgue-null set carrying
the entire tag-one spatial marginal. The scalar backward extension
of 1_(chi(T,.)=1) is identically zero at every earlier time, while
its exact baseline terminal value is I. Replacing the terminal trace
by that backward extension discards the full tag-one mass.

For the occupation payoff, a scalar backward potential with bounded
Borel source d_chi is bounded but need not be a classical phase-time
test. Even smooth approximations can have nearly degenerate scalar
Gram matrices or rapidly growing annular approximation costs. The
uniformity in alpha of FPS is not uniformity over such approximants.

## CBF3. Full-support singular baselines can match EVERY finite smooth family

Here is a general static lemma. Let K be a compact metric space and
let mu,nu be probability measures with FULL support K. For every
finite family of continuous real functions f_1,...,f_n on K there
is a density r with respect to mu such that

    0<c<=r<=C<infinity,
    integral r dmu=1,
    integral f_j r dmu=integral f_j dnu for all j.        (CBF3)

The constants can depend on the family. Proof: remove affine
dependencies from the vector F=(f_1,...,f_n). The target moment
b=integral F dnu is in the relative interior of conv(F(K)). If it
were on a proper supporting face, the corresponding continuous
nonnegative defect would have integral zero under full-support nu,
so would vanish everywhere, an excluded affine dependence.

Choose finitely many points whose F-images surround b with a positive
margin. Small pairwise disjoint neighborhoods U_l have positive mu
mass, and their conditional F-means v_l remain close enough that
their convex hull still contains a neighborhood of b. Choose a small
eta>0. The point

    b_eta=[b-eta integral F dmu]/(1-eta)

still belongs to that convex hull; write b_eta=sum lambda_l v_l.
Then

    r=eta+(1-eta)sum_l lambda_l 1_(U_l)/mu(U_l)

has the required moments, a positive lower bound eta and a finite
upper bound. This proves CBF3 constructively.

Now take mutually singular full-support probabilities mu_0,mu_1 on
K=[0,1], carried by disjoint Borel sets A_0,A_1. Put I=i on mu_i
with both tag masses one half and chi=1_(A_1). Apply CBF3 separately
to each tag with the SAME uniform Lebesgue target nu. Every finite
tagged continuous family is matched exactly by bounded two-sided
reweightings of this SAME baseline, while I=chi(X) remains exact.

Taking successively larger finite subsets of a uniformly dense
countable family in C(K), these reweighted tagged measures converge
weakly to one half Lebesgue for EACH tag. The common bit is lost in
that weak limit. The density bounds cannot remain uniformly integrable:
otherwise a weak L1 subsequence of the densities would make the
Lebesgue limit absolutely continuous with respect to the singular
baseline. In particular a uniform relative-entropy bound is impossible.

## CBF4. The static baseline can also be nonatomic and Frostman

For completeness the full-support singular baselines above can have
uniform positive Frostman exponent. Choose a two-digit Cantor set C
with contraction 1/R, R>4, and gamma=log(2)/log(R)<1/2, carrying
its usual gamma-Frostman probability.

Enumerate a countable interval basis in [0,1] for each of the two
tags. Place a small scaled translated copy r_k C+a_k inside the kth
requested basis interval, choosing it disjoint from every previously
placed copy. This is always possible: for any r,s>0, the difference
rC-sC is Lebesgue null, since its k-level cover has at most 4^k
intervals of length O((r+s)R^(-k)). The excluded translations are
a countable union of null sets, while the allowed translation range
contains an interval.

Give these copies positive weights proportional to 2^(-k)r_k^gamma
within each tag. Their sums are finite and nonzero. The resulting
mu_i have full support, are nonatomic, live on disjoint Lebesgue-null
carriers, and satisfy mu_i(B(x,r))<=C_i r^gamma because
sum_k weight_k r_k^(-gamma)<infinity.

If desired one may also retain a logarithmic noisy-label rate like
OLU's. Let D_N be the separation of the opposite-tag compact copies
in the first N terms, and L_N=log(e/D_N), enlarged to be increasing.
Multiply the kth weight by L_k^(-theta) for any fixed theta>0.
The Frostman and full-support assertions persist. The tail after N
is at most C L_(N+1)^(-theta). A nearest-finite-head classifier with
Gaussian noise scale r has error bounded by this tail plus
P(|rG|>=D_N/2). Choosing N with D_N>=sqrt(r)>D_(N+1) gives

    risk(r)<=C[log(1/r)]^(-theta)+C exp(-c/r).

Thus full support, non-atomicity, a positive Frostman exponent and a
logarithmic baseline classifier rate still do not make finite moment
matching close under increasing families. This is a static diagnostic;
it asserts no kinetic generator or ancient PDE realization.

## Exact remaining gate

FPS's finite scalarization is substantive, but a single finite smooth
family cannot be extracted from common-label equivalence by general
moment-separation arguments alone. CBF1 provides the exact measurable
occupation payoff which WOULD separate it from the scalar law. The
unpaid step is matching-law control of that measurable payoff, or an
infinite-family limit with uniform integrability/entropy of its densities.
