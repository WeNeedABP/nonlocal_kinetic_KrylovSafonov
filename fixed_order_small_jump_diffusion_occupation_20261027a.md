# Fixed-order small-jump diffusion limit and the exact occupation gap

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: CHECKED by the author's written reconstruction, conditional only on the
existence of each explicitly specified jump semimartingale. This is a finite-scale
occupation theorem, not the missing full-class projected occupation estimate.
No target hypothesis is changed and no full-target conclusion is claimed.

The exact target is `launch_message.txt`. The saved sufficient hitting mechanism
is CB1/CB7 in `conditional_holder_bridge.md`, through PH1 in
`projected_hitting.md`. The argument below tests a new possible bridge:
suppress jumps above a small cutoff and use local kinetic Krylov estimates.
It proves precisely what this bridge supplies and records the remaining limit.

## SD1. Uniform diffusion compactness at fixed order

Fix d >= 1, sigma in (0,2), 0 < lambda <= Lambda, and T > 0.
For each epsilon in (0,1), let V^epsilon be a cadlag pure-jump local martingale,
with V^epsilon_0 = 0, jump sizes at most epsilon, and predictable compensator

    epsilon^(sigma-2) 1_{|w|<=epsilon} k^epsilon_t(w)
       |w|^(-d-sigma) dw dt,

where k is predictable, even in w, and lambda <= k <= Lambda. No Markov,
coefficient-continuity, or state-dependence assumption is imposed.
Let X^epsilon_t = integral_0^t V^epsilon_s ds.

The family of joint laws of (X^epsilon,V^epsilon) is C-tight as epsilon tends
to zero in D([0,T]) with its J1 topology. Every convergent subsequence has a
continuous limit, and a Skorokhod representation of that subsequence converges
uniformly on [0,T]. Every subsequential limit is a kinetic continuous-martingale process

    X_t = integral_0^t V_s ds,
    dV_t = sqrt(2 A_t) dW_t,

possibly on an extended probability space, with progressively measurable A and

    a_lambda I <= A_t <= a_Lambda I,
    a_c = c |S^(d-1)| / [2d(2-sigma)].

In particular every limit belongs to the local kinetic Ito class, although its
coefficient need not be a measurable function of the present phase state.

### Proof

The predictable quadratic variation has density 2A^epsilon_t, where

    A^epsilon_t
      = (epsilon^(sigma-2)/2)
          integral_{|w|<=epsilon} w tensor w k^epsilon_t(w)
                  |w|^(-d-sigma) dw.

For every vector e, polar coordinates and the two bounds on k give exactly the
displayed matrix bounds. The exponent cancels because
integral_0^epsilon r^(1-sigma) dr = epsilon^(2-sigma)/(2-sigma).
Consequently E|V_t|^2 <= C t and the stopped-increment estimate
E|V_(tau+h)-V_tau|^2 <= C h holds for bounded stopping times, with the usual
truncation at T. Doob's inequality bounds E sup_{t<=T}|V_t|^2 uniformly.
Aldous tightness follows; the deterministic jump bound epsilon makes all limit
paths continuous. The time integrals X are tight and converge to integral V.

Augment the laws by B^epsilon_t = integral_0^t A^epsilon_s ds. These paths are
uniformly Lipschitz and satisfy, for s<t,

    a_lambda (t-s) I <= B^epsilon_t-B^epsilon_s
                       <= a_Lambda (t-s) I.

They therefore have joint convergent subsequences and the inequalities survive.
The martingale identities for V and V_i V_j - 2B_ij pass to the limit.
Uniform integrability needed here follows either by bounded stopping and then
the preceding L2 bounds, or directly from the uniform fourth moments:
the fourth-moment jump contribution is at most C epsilon^2 T, while the
quadratic-variation contribution is bounded by C T^2. Thus V is a continuous
martingale with bracket 2B. B is absolutely continuous, and its predictable
derivative A retains the same matrix bounds almost everywhere.

Since A is invertible, W = integral (2A)^(-1/2) dV has bracket t I and is a
Brownian motion in the limiting filtration. This gives the asserted
representation. These steps concern already existing processes; no existence
for a raw measurable target kernel is inferred.

## SD2. The uniform finite-scale Krylov consequence

Primary source inspected: Zimo Hao and Xicheng Zhang, *Harnack estimates for
nondivergence kinetic equations*, arXiv:2609.15534v1, 14 September 2026,
Section 2.1, Theorem 2.7 and its hypotheses (2.1)--(2.2).
Primary text: https://arxiv.org/html/2609.15534v1#S2.SS1 .
The theorem permits progressively measurable uniformly elliptic covariance;
it does not require a Markov coefficient. Its zero-drift initial-origin version
therefore applies to every SD1 limit. The shear (X-tV,V) has determinant one.

It gives a p>1 and C<infinity, depending only on d,a_lambda,a_Lambda,T, such
that the spacetime occupation measure of every SD1 limit has a density rho with

    integral_0^T integral rho(t,x,v)^p dx dv dt <= C.

Fix a compact phase-time box K. Let mu_epsilon be the expected occupation
measure dt Law(X^epsilon_t,V^epsilon_t). Uniformly over all admissible
coefficients, its bounded-Lipschitz distance from the class of occupation
measures of SD1 limit processes tends to zero. Equivalently, there is a
structural function kappa(epsilon) -> 0 such that, for each mu_epsilon, there is
a measure nu with the displayed Lp bound and

    d_BL(mu_epsilon,nu) <= kappa(epsilon).

The metric is for finite measures on [0,T] x R^(2d); all have mass T.
If this failed, a sequence of offending processes would have an SD1 convergent
subsequence, whose occupation measures converge weakly to an admissible nu.
The uniform second-moment bound supplies tightness, so bounded-Lipschitz
distance tends to zero, a contradiction. One may define kappa by the supremum
of the infimal distances and enlarge it to a nondecreasing envelope.

For a Borel B subset K and eta in (0,1), put B^eta for its Euclidean eta
neighborhood. The bounded Lipschitz majorant
b(z)=max(0,1-dist(z,B)/eta), with dist(z,B)=dist(z,closure B), gives

    mu_epsilon(B)
       <= C^(1/p) |B^eta|^(1-1/p)
             + (1+eta^(-1)) kappa(epsilon).                 (SD2.1)

For sets of positive-measure closure, B^eta is still the correct quantity;
no replacement by |B| has been made. A harmless enlarged compact box contains
B^eta, and b has support there.

Thus for every FIXED geometric resolution eta, the small-jump class has
uniform local-diffusion occupation bounds up to an error tending to zero.
The theorem does not give a rate for kappa.

The same statement for projected (t,X) sets follows by first restricting the
velocity to a fixed compact ball and paying its elementary second-moment tail.
That extra projection does not remove the enlargement B -> B^eta.

## SD3. Exact physical normalization and the suppression cost

Consider a target-order small-jump martingale with unamplified compensator

    1_{|w|<=a} k_t(w) |w|^(-d-sigma) dw dt

on a physical horizon h. Set

    b = h^(1/2) a^(1-sigma/2),
    epsilon = a/b = h^(-1/2) a^(sigma/2),

and use time t = h u, velocity V/b, and position X/(h b), after subtracting the
initial ballistic trajectory. The transformed jump density prefactor is

    h b^(-sigma) = epsilon^(sigma-2),

exactly, so SD1--SD2 apply when epsilon tends to zero.

If this small-jump law is obtained from an original admissible law by suppressing
all jumps |w|>a, the original discarded intensity is at most

    R_a = Lambda |S^(d-1)| a^(-sigma)/sigma.

The standard finite-intensity likelihood used in CB2 is exp(integral R_actual)
on the no-discarded-jump event. Thus any event of Q-probability q under the
suppressed law has original probability at least

    q exp(-R_a h) >= q exp(-C epsilon^(-2)).                 (SD3.1)

The last identity h a^(-sigma)=epsilon^(-2) is independent of sigma.
This is a genuine positive number at each fixed epsilon. It tends to zero
as the diffusion approximation is refined. The claim is conditional on the
same-law finite-intensity change of measure; it does not replace a target
process by an unrelated diffusion without a likelihood.

## SD4. Why this still does not prove critical density

PH1 needs a bound on arbitrary small-measure sets in physical (t,x), uniform
down to every receiving-set scale. SD2 instead bounds an eta enlargement,
and its limits have the order

    first epsilon -> 0 at fixed eta; then eta -> 0
    for a fixed receiving set.

For a sequence of receiving sets B_epsilon of vanishing measure, their
eta enlargements may fill K at every fixed eta. Therefore SD2 does not imply
uniform integrability. Also, even if the second limit could be taken with
a quantified epsilon(eta), the positive mass in SD3 decays as
exp(-C epsilon(eta)^(-2)); a scale-independent hitting probability does not
follow automatically.

An elementary diagnostic makes the first issue exact. Partition a unit cube
in m dimensions into N^m equal subcubes, put a smooth probability bump of mass
N^(-m) in a ball of radius N^(-3) about the center of each, and let rho_N be the
sum. Then rho_N dz converges weakly to uniform measure. Its mass is entirely
on a set B_N of volume O(N^(-2m)), while B_N^eta fills the cube for every fixed
eta once N is large. Every weak limit has an excellent density, but the
approximating measures are not uniformly integrable. This is a measure-level
counterexample to the inference, NOT an admissible kinetic process or a
counterexample to the target.

The currently unproved step is a uniform bridge from the finite-scale bound
(SD2.1) to the same original law's arbitrary-set occupation, or an alternative
one-sided growth proof that can retain eta and the probability cost.
The source's local theorem and jump-process diffusion compactness alone do
not discharge that step.

## Reopening conditions

This route becomes useful for the exact target if one proves either:

1. a coefficient-uniform small-scale occupation bound that can be combined with
   SD2 without losing all probability in SD3; or
2. a genuine PDE mechanism forcing the relevant near-extremal receiving sets
   to have controlled eta-enlargements at an affordable eta, with the original
   solution and both tail/source signs retained.

No such premise is proved here. This note is not an alternative wording of
the near-local sigma->2 theorem: sigma is fixed throughout SD1, and the
diffusion limit comes from a truncated, accelerated kernel and is paid for
separately in SD3.

## Review provenance

The separate worker `/root/near_local_audit` inspected SD1--SD3 and the
measure-level non-UI diagnostic. It reported no material gap, while identifying
the unsafe original wording about the uniform topology on cadlag path laws.
The statement above incorporates its precise C-tight/J1 correction. This was
a short focused written review, not formal verification or a whole-target audit.

