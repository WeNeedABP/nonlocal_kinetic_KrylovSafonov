# A singular spatial carrier forces recent-birth entropy to diverge

Date: 2026-10-30. Author: /root/scalar_defect.
Status: proved quantitative source/trace obstruction; independent audit
requested. This identifies an exact uniform-integrability obligation.
It does not assert that the current hypotheses pay that obligation.

## RSE1. Exact positive source and recent-cohort setup

Use the actual positive population beta and finite Gaussian source
restriction lambda_0 of RCD1. Let

    tau=pi_(t,x) beta,       M=tau(all)<infinity,
    L=lambda_0(all)>0,

and suppose lambda_0 is absolutely continuous with respect to tau.
In the GRS/OBS/CVR application this follows from the self-source form
lambda=a tau, with a positive and bounded in the fixed CVR truncation.
Choose lambda_0 on a birth window with a fixed positive remaining
horizon, so all sufficiently short recent-age cohorts are available.

Let C_delta be the normalized age-in-(0,delta) cohort in RCD1. Then

    C_delta(all)=L,          delta C_delta<=beta.

Therefore its BASE marginal has a density

    r_delta=d(pi_(t,x) C_delta)/d tau,
    0<=r_delta<=1/delta,       integral r_delta d tau=L.         (RSE1.1)

Use Xi(v)=exp(-|v|^2)(1,v) tensor (1,v) and let M_eta be its moment
matrix measure. Its operator norm satisfies ||Xi(v)||<=1, since
(1+|v|^2)exp(-|v|^2)<=1. Actual right-continuity at each birth and
bounded convergence give the UNSMOOTHED weak moment limit

    M_(C_delta) -> A_gamma lambda_0,
    A_gamma=3^(-d/2)diag(1,(1/3)I_d),               (RSE1.2)

against continuous compactly supported matrix tests in the base.
This is also the fixed-test limit of RCD2. No age compression or
Borel-test passage is included in that weak convergence.

## RSE2. The singular-base null direction

Suppose S is a Borel base set on which the conditional phase population
is supported on an affine velocity hyperplane. Equivalently, choose
a Borel vector u(t,x) in R^(d+1) with

    |u|=1 on S,       u=0 off S,
    u(t,x).(1,v)=0       for beta-almost every (t,x,v) over S.
                                                            (RSE2.1)

PSH supplies such a normalized vector on the singular component of
the projected occupation, with its exact actual-current hypotheses.
The normalization remains bounded even if an unnormalized hyperplane
center is large. A Borel representative is chosen relative to the
finite base measure.

Assume lambda_0(S)>0 and set

    D=integral u^T A_gamma u d lambda_0
                      >=3^(-d/2-1)lambda_0(S)>0.    (RSE2.2)

Because C_delta is dominated by beta/delta, the SAME null direction
annihilates every recent-cohort matrix:

    M_(C_delta)u=0       relative to tau,             (RSE2.3)
    0<=M_(C_delta)<=r_delta I                        (RSE2.4)

as matrix densities relative to tau. This uses phase domination, not
an unproved statement that a newborn velocity itself lies in the
limiting hyperplane.

## RSE3. A fixed amount of recent mass enters arbitrarily small base sets

For EVERY eta>0 there exists a Borel set B with tau(B)<eta and

    liminf_(delta->0) integral_B r_delta d tau >=D/16.           (RSE3.1)

Here is the exact continuous-test argument. Fix 0<zeta<1 with
zeta^2 L<=D/4. Approximate u in L^2(tau+lambda_0) by a continuous
compactly supported vector q, with |q|<=1. Continuous compactly
supported functions are dense for a finite Radon measure; radial
projection onto the unit ball retains the bound and convergence.
Choose the approximation so well that

    integral q^T A_gamma q d lambda_0 >=D/2,
    tau{ |q-u|>zeta }<eta.

Set B={|q-u|>zeta}. By (RSE2.3)--(RSE2.4),

    integral q^T M_(C_delta)q
       =integral (q-u)^T M_(C_delta)(q-u)
       <=zeta^2 L+4 integral_B r_delta d tau.

The left side tends to integral q^T A_gamma q d lambda_0 by (RSE1.2).
Thus the liminf of the last integral is at least
(D/2-D/4)/4=D/16, proving (RSE3.1).

The small set B is fixed before delta tends to zero. It may depend
on eta and on the measurable normal field. No uniform geometric
modulus for that field has been assumed. This is stronger than merely
saying that some subsequence lacks weak L^1 compactness.

## RSE4. Necessary divergence of relative entropy

Normalize the two base measures to probabilities:

    P_delta=(pi_(t,x) C_delta)/L,
    Q=tau/M.

Their relative entropy is well defined and finite for each delta,
because (RSE1.1) gives

    dP_delta/dQ=(M/L)r_delta <=M/(L delta).

In particular

    Ent(P_delta|Q)<=log[M/(L delta)].                (RSE4.1)

Nevertheless (RSE3.1) forces

    Ent(P_delta|Q)->infinity        as delta->0.     (RSE4.2)

To see this without an abstract compactness theorem, fix an arbitrarily
small set B from RSE3. Its P_delta mass is eventually at least
p_0=D/(32L)>0, while Q(B)=tau(B)/M can be arbitrarily small. Convexity
of z log z on B and its complement, or the two-cell log-sum inequality,
gives

    Ent(P_delta|Q)
      >=P_delta(B)log(1/Q(B))-log 2
      >=p_0 log(1/Q(B))-log 2.                       (RSE4.3)

For any prescribed lower bound choose B first, then take all sufficiently
small delta. This proves the full limit (RSE4.2), not just an unbounded
subsequence. A set of Q mass zero cannot carry the required P_delta
mass because of absolute continuity, so no zero-denominator ambiguity
occurs in this use of the inequality.

Thus any bound that makes the normalized recent-base densities uniformly
integrable, in particular a UNIFORM relative-entropy bound, rules out a
positive source on an affine-hyperplane carrier. If lambda=a tau with
a>0 tau-almost everywhere on the relevant window, such a bound would
eliminate its singular projected component via PSH.

## RSE5. The earliest unpaid estimate remains explicit

CVR's bounded self-source and exact cohort representation give
r_delta<=1/delta and hence only the logarithmic upper bound (RSE4.1).
They do not give a uniform entropy bound. The argument provides no
prescribed numeric divergence rate in (RSE4.2): its proof depends on
approximating the Borel normal, with no quantitative modulus.
Consequently an o(log(1/delta)) estimate alone
would not contradict what has been proved.

NGB controls moments/densities after an independent position observation
at scale epsilon, retaining its explicit scale loss. Relative entropy
after observation is at most the unobserved entropy by the elementary
data-processing inequality; an upper bound for that smaller quantity
cannot be reversed into the required upper bound for (RSE4.2).
RCD's direct moment trace also retains the 1/delta domination and
delta/epsilon comparison error. Neither estimate currently pays the
uniform-integrability condition identified here.

This proof never restricts a normal current to S and differentiates it;
it uses only a bounded Borel matrix multiplier against phase-dominated
cohort measures. Hence no missing normal trace is hidden in RSE3.
It also does not infer that two disjoint spatial colors make the whole
population singular. Its hypothesis is exactly the stated hyperplane
component supplied by PSH on the actual singular projected part.

## Sources and continuation point

- RCD, scalar_recent_cohort_covariance_trace_budget.md,
  883317ab28d93ef52cc9f03d30dc763028048fb6: exact actual recent cohorts,
  matrix comparison and scale debt.
- CVR, cutoff_cohort_volterra_and_reset_germ.md,
  1f97f4d468bbab5e517fc7915cbe6a75963b1b65, read in full: fixed bounded
  self-source, actual birth-continuation kernels and positive population.
- PSH, projected_singular_velocity_hyperplane_20261027a.md,
  cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07, read in full: the precise
  singular-base affine-hyperplane conclusion.
- NGB, scalar_noisy_position_arbitrary_hyperplane_bound.md,
  4c9f15064d9f5327c4c54b5ef6d42d48163d9508, and its independently
  audited smoothing/PWI conclusions.

The next exact task is to prove, or refute within the full original
stable class and sharp family, uniform integrability of these BASE
recent-age densities on a positive source window. A phase-only version
would be stronger and is already obstructed by phase-singular examples.
No such estimate, spatial absolute continuity, color overlap, or complete
Holder resolution is claimed here.
