# Gaussian observed-risk floors at every stable order

Date: 2026-11-04. Author: `/root/communication2`.
Status: complete auxiliary theorem; independent audit requested.
Abbreviation: HGR.

ORF's actual small-only completion has bounded added jumps, hence
conditional moments of every order and a conditional Bernstein bound.
A Gaussian shift comparison uses these bounds without an additive
Hessian error. This removes ORF's restrictions on sigma and gives a
critical power with a logarithmic loss. The remaining sharp-profile
trace comparison is still open.

## HGR1. Exact actual-law class and inherited component

Fix d, 0<sigma<2, 0<lambda<=Lambda, a compact initial phase set,
balanced immutable tags I, and T in [T_-,T_+] with T_->0. The original
law P is an actual kinetic semimartingale with X'=V, no continuous
velocity martingale, zero symmetric-truncation velocity drift, and
an arbitrary predictable increment-even multiplier k_t(w) in
[lambda,Lambda]. Its initial tag/phase law is supported in the fixed
compact set. No Markov or density premise is imposed on P.

For 0<=h<=H let Y_h=X_T+hV_T and let R_a(h) be the ORIGINAL Bayes
misclassification error for reading I from Y_h+aG, where G is an
independent standard d-dimensional Gaussian. Throughout 0<a<=1.

SOC's small-only completion retains the entire original law and adds
the missing intensity Lambda-k_t(w) only on |w|<=r. Call the actual
completed law Q^r and its added velocity martingale M. Its outgoing
error is

    Delta Y_h = integral_0^T M_t dt+hM_T
              = integral_0^T (T-t+h)dM_t.                  (HGR1)

Conditional on the ENTIRE original history, this is a centered Poisson
integral with deterministic intensity bounded by Lambda nu(dw)dt
on |w|<=r. The new independent Poisson noise is the only randomness
in this conditional calculation. This is an analytical conditioning,
not an anticipative construction of the actual law.

The completed row has deterministic baseline Lambda on the core and
lambda outside. Its remainder is nonnegative, supported on |w|>r,
and has potential rate at most C r^(-sigma). TCO/ORF's two tagwise
finite-rate mimics preserve its actual tagged deterministic endpoint
marginals. The last quiet potential-clock interval separately in each
tag gives, for every common Borel F in [0,1],

    E_(Q^r)|F(Y_h^r)-I| >= c r^sigma(h+r^sigma)^sigma.    (HGR2)

No common feedback or likelihood comparison is needed for this uniform
compact-anchor component. The mimics are used only at deterministic T.
In particular set

    p=sigma(1+sigma)             when h=0,
    p=sigma                     when h in [h_*,H], h_*>0.

Then the right side is at least c r^p, with constants in the second
case also depending on h_*.

## HGR2. A good Gaussian shift pays the ORIGINAL noisy error

Let B be a measurable Bayes classifier for the original observation
at width sqrt(2)a, and put F_a=g_a*B, where g_a is the Gaussian
density of covariance a^2 times the identity. For |z|<=a,

    g_a(y-z) <= 2^(d/2) exp(1/2) g_(sqrt(2)a)(y).        (HGR3)

Indeed the logarithm of the nonconstant ratio is
-|y-2z|^2/(4a^2)+|z|^2/(2a^2). The same bound holds after convolution
with B or with 1-B. Since binary absolute loss is linear on [0,1],
on the event |Delta Y_h|<=a it follows pointwise that the completed
loss is at most C_d times the original Gaussian-smoothed classifier
loss of width sqrt(2)a. On the complement use loss<=1. Therefore

    E_(Q^r)|F_a(Y_h^r)-I|
       <= C_d R_(sqrt(2)a)(h)+P(|Delta Y_h|>a).          (HGR4)

The original label remains measurable in the conditioned original
history. There is no equality of raw endpoint densities, no change
of the original observation population, and no regularity assumption
on B. Combining HGR2 and HGR4 reduces the floor to the tail of the
actual added small noise.

## HGR3. All conditional moments: any power above the threshold

For each fixed even integer m>=2, the conditional compensated Poisson
moment estimate gives

    E[|Delta Y_h|^m | original history]
       <= C_m[(r^(2-sigma))^(m/2)+r^(m-sigma)]
       <= C_m r^(m(1-sigma/2)),                  0<r<=1. (HGR5)

The constants are uniform in the original history. The deterministic
integrand T-t+h is uniformly bounded. For completeness the bound may
also be obtained by expanding the scalar conditional Poisson moments:
each cumulant of order j>=2 is bounded by C_j r^(j-sigma), the first
cumulant is zero, and a partition contributing to an m-th centered
moment has at most m/2 blocks. Every resulting power is at least
m(1-sigma/2). Sum coordinates to bound the vector norm. This also
checks the high-order moment estimate without assuming a finite
absolute moment of the ORIGINAL stable velocity.

Put gamma=1-sigma/2>0. Markov's inequality, HGR2 and HGR4 give

    c r^p <= C_d R_(sqrt(2)a)(h)+C_m a^(-m)r^(m gamma).
                                                               (HGR6)

Choose an even m with m gamma>p and let
r=kappa a^[m/(m gamma-p)]. A fixed sufficiently small kappa absorbs
the last term into half of c r^p. Thus

    R_a(h) >= c_m a^[p m/(m gamma-p)].                 (HGR7)

Replacing sqrt(2)a by a changes only constants and the sufficiently
small range. As m increases the exponent tends downward to
2p/(2-sigma). Consequently EVERY exponent strictly larger than
2p/(2-sigma) is an available lower-bound exponent, for every
0<sigma<2. Larger exponents give weaker floors for a<=1.

## HGR4. Conditional Bernstein estimate and the critical power

There is a sharper direct optimization. For any coordinate of HGR1,
conditional on the original history its jumps have magnitude at most
C_(T,H) r and its conditional variance is at most C_(T,H)r^(2-sigma).
For a scalar centered Poisson integral S with jump bound b and variance
bound v, its conditional logarithmic moment generating function obeys

    log E exp(theta S)
       = integral (exp(theta z)-1-theta z) dmu(z)
       <= theta^2 v/[2(1-theta b/3)],       0<=theta b<3.

This follows by the power series inequality
exp(y)-1-y<=y^2/[2(1-|y|/3)]. Optimizing the exponential bound and
then taking the union over signed coordinates yields, uniformly in
the original history,

    P(|Delta Y_h|>a | original history)
       <= C_d exp[-c a^2/(r^(2-sigma)+ra)].             (HGR8)

All conditional Poisson exponential moments here exist because the
added marks are bounded and their compensated second moment is finite.
The full original velocity tail is untouched by this estimate.

Set L=log(e/a) and choose a fixed small kappa>0, then

    r=[kappa a^2/L]^[1/(2-sigma)].                     (HGR9)

For sufficiently small a, r<=1 and

    ra/r^(2-sigma)=a r^(sigma-1)
       = kappa^[(sigma-1)/(2-sigma)]
         a^[sigma/(2-sigma)]
         L^[(1-sigma)/(2-sigma)] ->0.

This holds for EVERY 0<sigma<2, including sigma<1. Therefore the
tail in HGR8 is at most C exp(-c L/kappa), a power of a whose exponent
can be made arbitrarily large by the fixed choice of kappa. Choose
it larger than 2p/(2-sigma)+1. That tail is o(r^p), so HGR2--4 imply

    R_a(h) >= c a^[2p/(2-sigma)]
                         [log(e/a)]^[-p/(2-sigma)].    (HGR10)

The sqrt(2) observation-width rescaling again changes only constants.
For h=0 this reads

    R_a(0) >= c a^[2sigma(1+sigma)/(2-sigma)]
                   [log(e/a)]^[-sigma(1+sigma)/(2-sigma)].

For each fixed h_* in (0,H], uniformly for h in [h_*,H], it reads

    R_a(h) >= c_(h_*) a^[2sigma/(2-sigma)]
                   [log(e/a)]^[-sigma/(2-sigma)].

The statements initially hold for sufficiently small a. Gaussian
data processing makes R_a nondecreasing in a, so decreasing the
constant extends each displayed floor to 0<a<=1. Constants depend
only on the stated fixed parameters (and h_* where appropriate).

## HGR5. Scope and remaining comparison

This improves ORF's quadratic weak-error optimization by exploiting
the entire added small-noise distribution. It concerns the SAME
original Gaussian-observed Bayes error for a general actual stable
kinetic law with compact tagged initial support. It proves neither
unobserved endpoint density nor generic unobserved color overlap.
Singular terminal-law examples are compatible with these floors.

The current sharp-profile copy-risk upper bounds decay logarithmically
with observation resolution, much more slowly than HGR10's powers.
They therefore do not contradict these improved floors. The unrestricted
Holder target and the prelimit positive-core-response obligation remain
unresolved.

Exact inputs: SOC `c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`;
OAI `b36fdf7ac51bc6d10f082b8a3b68926d1d68f938`;
ORF `50b680b3380d645af154b5e7ff7656c2e63df26c`;
TCO `ac64e198416dad58199eb8a0957fe9c14f280ffb`.
The actual coupling, two tagwise deterministic-marginal mimics and
uniform last-slab component were independently audited in the current
window. Only their stated deterministic endpoint scope is used here.
