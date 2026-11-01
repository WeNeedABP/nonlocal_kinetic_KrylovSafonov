# The future-only clock has a valid fixed-age entropy diagonal

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact entropy-limit lemma and a warning about a different
full-past-label limit. This proves no convergence of spatial currents.

## FCL1. The label convention is essential

At current s retain only the deterministic selected B time/q clock
on (s,s+ell]. Its future increments are independent of the original
physical/A history through s. Fix h>0 and the current rational velocity
observation p_R. Let mu_s,nu_(h,s) be the physical old/recent measures,
with nu_(h,s)<=mu_s/h, and finite masses M_s,N_s. The future clock is
independent of these physical weighted priors.

Given the clock C, let the additional observation be Gaussian with
covariance Sigma_(ell,C). Assume Sigma is nonnegative and tends to
zero in probability as ell decreases to zero. The bounded-q kinetic
Gram satisfies this: for q<=Q uniformly bounded,

    E tr Sigma_(ell,C)
        <=C ell(1+ell^2) integral_0^Q q nu(dq)->0.

The scale-truncated choice Q=Q0 ell^(2/sigma) also satisfies this.
An additional positive spatial base blur can first be removed at each
fixed ell; the entropy below is defined for finite measures and does
not require a spatial density at the limit.

## FCL2. Physical pair and the random approximate identity

Write H for the psi perspective of finite measures. Common observation
contracts it. For a fixed pair after rational observation, every
deterministic sequence of Gaussian covariances Sigma_j->0 obeys

    H(G_Sigma_j mu_R,G_Sigma_j nu_R)->H(mu_R,nu_R).  (FCL1)

Indeed convolution converges weakly to the original pair; lower
semicontinuity of the perspective relative entropy gives the lower
bound, and data processing gives the upper bound. The original cap
makes the limiting entropy finite. This proof also permits singular
covariances and singular spatial priors.

By the subsequence characterization of convergence in probability,
FCL1 applies to the random covariance. Since every observed entropy is
between zero and the fixed finite physical entropy, bounded convergence
in probability gives

    E_C H(G_Sigma_(ell,C) mu_R,G_Sigma_(ell,C) nu_R)
                             ->H(mu_R,nu_R).        (FCL2)

No conditional-tail theorem is used: the physical pair is independent
of this FUTURE clock. On a finite physical-time band, the same limit
integrates whenever M_s,N_s have the inherited bounded mass controls;
the cap gives an integrable entropy bound at this fixed h.

## FCL3. Terminal Doob weights add a uniformly vanishing perturbation

At terminal s+ell, the old Doob multiplier is
`2-exp(-lambda_A ell/2)W_s`; its difference from the physical old
multiplier `2-W_s` is nonnegative and at most C ell times that old
multiplier. The recent Doob weight has the exact form

    exp(-ell/h)Z_h(s)+R_s^(s+ell,C),
    0<=R_s^(s+ell,C)<=K_ell<=C min(ell/h,1).

All comparisons below use the SAME observation and clock. If the old
measure increases by delta m<=C ell m, the psi entropy decreases by
at most C ell N, because its old derivative is log(1+r)-r and its
absolute value is at most r. Attenuating the recent measure by
eta=exp(-ell/h) changes the entropy by at most

    (1-eta)N log(1+1/h).

Adding the positive future remainder, dominated by K_ell times the
old measure, changes it by at most

    C K_ell M log(1+1/h+C K_ell).

These bounds follow by integrating the two perspective derivatives
along their positive segments. They are uniform in the spatial base
blur and in the future Gaussian covariance. They vanish as ell->0
with h fixed. FCL2 therefore identifies the future-only terminal-Doob
entropy diagonal with the UNLABELLED physical rational entropy, in
the ordered limit with the base blur removed first.

This is an entropy convergence statement only. It does not interchange
a derivative with this limit, identify a limiting spatial current, or
give a rate uniform as h decreases to zero. The coefficient-one debt
in the audited entropy/current balance remains.

## FCL4. A tempting full-past-clock argument is false in general

Suppose instead one retains the full-horizon small-q clock and lets
its cutoff decrease to zero. Its marginal Poisson tail sigma field is
trivial. That fact alone does NOT imply its labels become irrelevant
jointly with exact observed phase Y: in general

    intersection_n [sigma(Y) join C_n]
                            need not equal sigma(Y),

even when intersection_n C_n is trivial.

An elementary example uses independent fair bits B_i, the observation
`Y=(B_i XOR B_(i+1))_(i>=1)`, and
`C_n=sigma(B_i:i>=n)`. Kolmogorov's zero-one law makes the tail C_n
trivial. But Y together with B_n reconstructs B_1, so B_1 belongs to
every joined sigma field. It is not measurable from Y alone: global
bit complementation preserves Y and reverses B_1.

Thus a reverse-martingale limit on those joined fields can retain
extra information. The full clock is a legitimate INTERMEDIATE device
for PRV's Hilbert martingale energy, but its passage to the future-only
entropy family must use actual coarsening or the direct coarse test,
not this false tail argument. The same-old Palm Bregman is augmented
numerator relative entropy and contracts under common label coarsening.

## FCL5. Compatibility with the full-clock energy proof

For clarity, retaining the full horizon clock in PRV/TSO is an
INTERMEDIATE conditioning for a martingale estimate. The entropy here
retains only its restriction to (s,s+ell]. Given the complete original
physical/control history and A history through s, past fresh B labels
contain no further information about the original future or later seeds:
their probabilities were functions of that already supplied history
and their seeds were attached after the original law. Future B increments
after s+ell are independent of the complete original/A history through
s+ell. Therefore the conditional future-birth value through s+ell is
the SAME value under the full horizon clock and under this future
restriction once that full incoming history is supplied.

This identifies the martingale value needed in the intermediate
full-history proof; it does not assert that phase alone is Markov.
To recover the future-only phase pair, average the remaining past-label
and history information. PRV's same-old Bregman is the relative entropy
between augmented numerators, and joint convexity/data processing
preserves its upper bound under this common coarsening. The incoming
Palm law uses the same coarsening on both sides, by the fresh-category
incoming-law identity.

For TSO one can avoid a nonlinear-current coarsening claim entirely.
Use the entropy tests formed from the FUTURE-ONLY pair already in
the full-clock jump calculation. At a physical mark these tests are
known once the full clock is fixed and have the same uniform rational
velocity derivatives. Conditional averaging of the predictable terms
returns precisely the coarse old/recent densities; the optional terms
are still bounded by the same Hilbert martingale energy and second
mark moment. At a scheduled B state term, first use TSO8's
postweight reclassification and then this coarse test. RFS/GHC are
applied to the future-only prior pair directly, for which the physical
base pair is independent of the future configuration. Thus no equality
between a nonlinear current of mixtures and a mixture of nonlinear
currents is asserted.

There are two legitimate successive entropy limits. At fixed positive
base blur, ell->0 gives the physical entropy with that blur; then
letting the blur vanish gives the physical rational entropy. Conversely,
FCL1 is a finite-measure argument, so the base blur can first vanish
at each ell and FCL2--3 then give the same final entropy. These are
statements about the actual entropy values. They do not interchange
the limits for a current, a source derivative, or a signed time
identity without its separate convergence proof.
