# Fresh input audit: the nonkinetic same-Haar segregation theorem

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND in the inherited nonkinetic theorem used by KES.**

## NIA1. Frozen inputs, prior audit, and present scope

The complete section *A nonkinetic warning about arbitrary martingale
laws* was read and reconstructed in
`research/2026-10-28/manuscripts/all_order_kinetic_compactness.tex`:
whole-file blob `de4537743958d9bcd5c4b2971a7469c1bfc03243`;
section bytes, from its section command through immediately before
the next section command, have blob
`20f6085dad90bb66538e325307c27225128027ef` (12,210 bytes).

The finite-shell input was checked directly in
`invariant_measure_probe.md`, blob
`f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`: the operator formulas,
finite-process construction, invariant-law uniqueness and core,
Fourier smoothness, microscopic bias and conditional two-scale limit.
The finite-N entropy consequence is not needed for this audit.

An earlier complete scoped reconstruction already exists in
`research/2026-10-28/AUDIT.md`, blob
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, Section 6. Its scope
includes the full circle theorem and explicitly excludes an exploratory
real-line lift. That limitation does not weaken the circle antecedent
needed by KES; KES's new real and kinetic lifts have their own audit.

The present check is a fresh reconstruction by a separate agent of
the exact load-bearing circle antecedent, with extra detail on the
marked flip compensator and common-Haar restart. Prior audit conclusions
were visible. It is internal mathematical scrutiny, not formal verification.

Checked conclusion: for every 0<sigma<2 and every STRICT contrast
0<lambda<Lambda, one common Borel even stable-comparable circle
generator has two actual cadlag martingale laws, both initially Haar,
whose time occupations lie on disjoint Haar-null Borel carriers.
No common Markov selection or classical kinetic counterexample is asserted.

## NIA2. Finite shells, core, and the exact microscopic law

Write a_*=(lambda+Lambda)/2 and e_*=(Lambda-lambda)/2. The shells
[1/n_j,2/n_j) in |w| are disjoint when n_(j+1)>2n_j, so at most
one cosine term contributes at each nonzero increment. This proves
the exact original ellipticity interval and increment evenness.

For a fixed finite list, the coefficient below its smallest shell is
constant. Additive small stable noise plus finitely many upper-intensity
large proposals with state-dependent acceptance constructs a conservative
Feller process. The large operator maps C(T) boundedly into itself,
because the state dependence is a finite sum of continuous cosine
coefficients and its jump rate is finite. Compactness gives an invariant
probability by time averaging.

The fixed even channel J=j_0 1_(P<|w|<2P), P=2pi, lies below one
half of the lower stable density for the stated choice of j_0.
Its two increment intervals each cover a full circle period, so its
circle operator is exactly q(H-I), q=2Pj_0. It can be implemented
by a constant-rate clock and an independent absolute Haar destination.
Couple two finite-shell laws at that reset, and use identical future
residual drivers. They agree thereafter, giving the exponential
coupling bound and uniqueness of the invariant probability.

For the constant small-jump convolution generator, Fejer convolution
of a domain element converges in its graph norm: it approximates
both the function and its generator uniformly. The convolutions are
trigonometric polynomials. The finite-rate remainder is a bounded
operator, so the same polynomials remain a core for the full generator.
If a probability annihilates these tests, it annihilates the domain.
Differentiating its integral of P_t phi for a domain test, and then
using density, proves invariance. Thus the Fourier equations really
characterize the unique invariant law.

The Fourier identity has the correct sign and shifts:

       a_* c_sigma |k|^sigma m_N(k)
        +(e_*/2) sum_j Q_(n_j)(k)
                    [m_N(k+n_j)+m_N(k-n_j)]=0.

For fixed n_j the multipliers Q_(n_j) are bounded in k. Starting
from |m_N(k)|<=1, this identity improves polynomial decay by sigma
at each iteration, since the finitely many shifts are comparable
to k outside a fixed finite set. It follows that the invariant
measure has a smooth density; no density theorem is being assumed.

At the microscopic one-shell law pi, the k=1 equation gives

       m=pi(-cos)=e_*Q(1)[1+pi(cos2v)]/(2a_*c_sigma)>0.

The bracket is nonnegative. If it vanished, pi would be carried by
the finite zero set of 1+cos2v, contradicting its smooth probability
density. Strict contrast is used exactly through e_*>0. Every fixed
sigma in (0,2) gives finite positive c_sigma and Q(1).

For one newly added n, Q_n(k)=O(k^2 n^(sigma-2)) at fixed k, so
the old marginal of a two-scale limit annihilates the old generator.
At frequency k+ell n, divide by n^sigma: all old-shell terms vanish,
and the new terms converge to the microscopic Fourier equation.
After disintegration, varying the countable integer k gives that
conditional equation for almost every old state, for each integer
ell. The core and uniqueness just proved imply that each conditional
microscopic law equals pi. Hence the product two-scale limit is exact.
No uniformity in a simultaneously changing old list is used.

## NIA3. One wholly singular invariant measure, not only entropy growth

At each stage the required first, mixed, old-moment and low-frequency
Fourier tests form a finite list, so the two-scale limit permits all
the prescribed errors epsilon_j at once. Choose them with
delta_j=sum_(ell>=j)epsilon_ell and sum_j j delta_j<infinity.
Preservation of low Fourier moments makes every fixed Fourier
coefficient Cauchy. Compactness and uniqueness of a measure from
its Fourier coefficients give one weak limit mu.

For a_i=mu(psi_i), psi_i=-cos(n_i v), telescoping gives
|a_i-m|<=delta_i. For i<j, the creation error plus all later mixed
moment errors is at most delta_j. Replacing the old mean by a_i
costs at most delta_j, and replacing m by a_j costs at most delta_j.
Thus the claimed covariance bound 3delta_j is correct.

Consequently

       Var_mu(S_N)<=1/N+(6/N^2)sum_(j<=N)(j-1)delta_j,
       |mu(S_N)-m|<=N^(-1)sum_(j<=N)delta_j.

These imply mu((S_N-m)^2)<=C/N. Haar orthogonality gives
H(S_N^2)=1/(2N). Applying Chebyshev and Borel--Cantelli on dyadic
N, for a countable sequence of positive error thresholds, proves
S_(2^k)->m mu-almost surely and S_(2^k)->0 Haar-almost surely.
Since m>0, the stated Borel carrier A has mu(A)=1 and H(A)=0.
This establishes full singularity, rather than merely unbounded entropy.

For every smooth periodic phi, centered cancellation gives the
uniform generator tail bound

       ||(L_infinity-L_N)phi||_infinity
          <=C||phi''||_infinity sum_(j>N)n_j^(sigma-2)->0.

The geometric separation and sigma<2 make this summable. Each finite
test generator is continuous, hence the limiting test generator is
continuous too, and mu annihilates it. Fubini in the translation
parameter produces theta with mu_theta(A)=0. Gluing k_infinity on A
to k_theta on A^c preserves the bounds. The translated carrier
A_1=(A+theta)\A is disjoint from A_0=A and has full mu_theta mass.

## NIA4. Actual tagged limit and the reset mark after that limit

The product of a finite invariant law with a fair flag annihilates
the tagged generator: averaging its two flag equations cancels the
subtracted J channel against q(H-I). The finite Feller/core argument
therefore makes this product an invariant distribution of the actual
tagged process.

The embedding (cos v,sin v,flag) has uniformly bounded drift and
jump second-moment rate. The finite-shell laws consequently satisfy
the displayed stopping-time increment bounds, giving compact-state
cadlag tightness and no fixed-time jumps in a limit. Smooth tagged
test generators converge uniformly to bounded continuous generators.
Their time integrals pass under Skorokhod convergence, and bounded
martingale tests are uniformly integrable on finite horizons. The
limit is an actual tagged martingale law with every deterministic
marginal mu times a fair flag. This happens BEFORE the Borel gluing.

The marked reset compensator can be recovered from this martingale
problem, rather than presumed to survive as an unrecorded Poisson
driver. Here are details. Write theta_t for the flag and N_t for
its flip count. A cadlag path in {−1,1} has finitely many flips on
every finite interval. The test identities give

       G theta=-2q theta,       G(theta^2)=0.

The square identity shows [theta]_t-4qt is a local martingale.
Since [theta]_t=4N_t, N has compensator qdt. Localization at its
kth flip and monotone convergence give EN_t=qt.

For smooth periodic phi(v), direct algebra gives

       G(phi theta)=theta Lphi-2q theta H(phi),
       G(phi theta)-phi Gtheta-theta Gphi
                           =2q theta[phi-H(phi)].            (NIA4.1)

The cross-variation at a flip is
-2theta_(t-)[phi(V_t)-phi(V_(t-))]. Multiplying its compensated
identity by the predictable -theta_(t-)/2 shows that the flip-mark
increment phi(V_t)-phi(V_(t-)) has compensator
q[H(phi)-phi(V_(t-))]dt. Adding phi(V_(t-)) times the compensated
flip count proves

       sum_(s<=t:flip) phi(V_s) - qt H(phi)

is a martingale. Predictable multiplication, smooth approximation
and a monotone-class argument identify the full marked compensator
as qdt H(dv'). This verifies exactly the first-reset input used in
the manuscript and in KES, without Markov uniqueness.

Constant marginals and Fubini give zero bad-time occupation on each
original carrier. On that carrier the glued generator equals its
unglued generator, for every smooth tagged test. Replacing generator
integrals by the glued Borel coefficient is therefore legitimate
pathwise. No weak limit is passed through a discontinuous coefficient.

## NIA5. The common Haar source and subsequent pure occupation

For the first flag flip S, constant hazard q gives the survival
integral equation, hence P(S>t)=exp(-qt) and ES=1/q. The exact marked
compensator above yields, for every bounded continuous phi,

       E phi(V_S)=E integral_0^S q H(phi)dt=H(phi).

Thus both shifted laws begin at the SAME Haar probability, not at
their different singular invariant probabilities. Smooth tests and
their glued generators are bounded. Their martingales, stopped by
S+T, are dominated by 2||phi||+C(S+T), an integrable variable.
Optional sampling at S+s and S+t therefore proves the original
circle martingale problem for the shifted law, including against
bounded past tests of that shifted path. No strong Markov property
is invoked.

For each original law, the zero bad-time occupation on [0,n] holds
almost surely simultaneously for all positive integers n. On those
paths it holds on EVERY subinterval, so in particular on [S,S+T].
This proves pure occupation after the common-Haar restart. The
instantaneous reset value need not belong to its carrier: one time
point has zero Lebesgue duration, fully consistent with the theorem.

## Exact KES interface

The inherited circle antecedent is supported for every strict
contrast and every 0<sigma<2. Its actual laws, singular carriers,
common generator and common Haar initial source are all verified.
The prior audit already covered this scope; the present note makes
the marked-reset identification and restart integrability explicit.

The real lift and terminal kinetic transformation are separate KES
arguments, audited in
`entropy_approximation_kinetic_endpoint_segregation_audit.md`.
This input audit does not assert occupation segregation in (t,x),
a shared Markov selection, or a counterexample to the classical
Holder target.
