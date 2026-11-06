# Separate audit: Gaussian early free-flight layer

CANDIDATE_VERSION:
gaussian_free_flight_layer_20261025b.md
Git blob 54d3b8426d4c6920ec2b296eecf1d0d17a490362.

DEPENDENCY_INSPECTED:
future_free_flight_entropy_20261025b.md
Git blob 689c4ce2c5d1002fc5fbf1e6200224bcb1081745.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate LLM worker /root/signed_transport/entropy_algebra, 2026-10-25.
I did not author GFL and read its complete frozen proof. I did author its
FFE dependency; that dependence is disclosed rather than presenting this
as an independent audit of FFE. I independently recomputed the Gaussian
conditional law, the oblique collision formula, all asymptotic exponents,
and the weighted transport derivative. This is written mathematical
scrutiny, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED:
GFL1--4 for fixed radius r>0, the specified monotone smooth plateau bump,
a fixed constant full stable kernel, Gaussian initial packets, and fixed
virtual-time weights. No density-adaptive radius/weight theorem, critical
nonintegrable renormalization, positive-age actual-law estimate, AT_theta
verdict, or full-target result is claimed or checked.

VERDICT: NO_GAP_FOUND.

## 1. Gaussian conditioning and the first variation

Let X and V be independent centered Gaussians with variances epsilon^2
and 1. For Y=X+sV,

    Var(Y)=epsilon^2+s^2,  Cov(V,Y)=s.

Hence the conditional mean is b_sY with
b_s=s/(epsilon^2+s^2), and its residual variance is

    q_s=1-s^2/(epsilon^2+s^2)
       =epsilon^2/(epsilon^2+s^2).

The posterior pair difference has variance 2q_s, which verifies GFL1's
coherence G(s/epsilon) and its factor two. FFE's fixed-radius first
variation is 2U_s-J_s. Here J_s is independent of y and
U_s(y,v)=(psi_r*gamma_qs)(v-b_s y), giving exactly the stated A_s.

Both forward generators are legitimate at this initial datum: the
transport derivative is Schwartz and integrable, and the full stable
collision derivative of the Gaussian density is integrable. The bounded
first variation of fixed-radius coherence justifies pairing with these
initial generator derivatives. No positive-time second velocity moment
for a full stable process is needed or asserted.

## 2. Oblique collision and strict negative constants

An actual velocity jump preserves X and sends future variables to

    (Y,V) -> (Y+s w,V+w).

The posterior residual therefore changes by

    w-b_s s w=(1-b_s s)w=q_s w.

The coefficient is q_s, not sqrt(q_s). Averaging the first-variation
increment over the Gaussian residual R of variance q_s gives

    C E_s
      =2 lambda integral
        [(psi_r*gamma_(2q_s))(q_s w)
                 -(psi_r*gamma_(2q_s))(0)] |w|^(-1-sigma) dw.

Rescaling z=q_s w gives the exact factor q_s^sigma in GFL2.2.
The outside factor two comes from differentiating the two posterior
sample factors; lambda is already included in the definition of L in
the second form. No additional coefficient is missing.

The convolution-generator interchange is valid because L psi_r is
bounded and continuous: the centered local second difference is O(w^2),
and the large-jump rate is finite. This also proves continuity in
q in [0,1] by the approximate-identity property at q=0.

For q>0, the Gaussian convolution of a nonzero even nonincreasing compact
bump is strictly decreasing for positive arguments. One direct verification
writes the bump as a positive superposition of centered interval
indicators; for each nontrivial interval, the Gaussian convolution has
strictly negative derivative on the positive half-line. Thus the centered
stable generator at the origin is strictly negative. At q=0, the plateau
does not invalidate strict negativity because the function is smaller
than its maximum on a positive-measure tail. Compactness of [0,1] gives
uniform negative lower and upper constants. These constants may depend
on fixed r and the bump, exactly as stated.

## 3. Unweighted and integrably weighted layer estimates

The exact comparison reduces to

    I_sigma(epsilon)
      =epsilon integral_0^(tau/epsilon)(1+u^2)^(-sigma)du.

For large u, the integrand is comparable to u^(-2sigma). Therefore the
three regimes are:

- sigma>1/2: a finite limiting u integral, giving order epsilon;
- sigma=1/2: logarithmic divergence, giving epsilon log(1/epsilon);
- 0<sigma<1/2: power divergence, giving epsilon^(2sigma).

All constants are independent of epsilon sufficiently small, with tau
fixed. In every regime the collision derivative tends to zero.

For an arbitrary fixed w in L^1(0,tau), the collision integrand tends to
zero at every s>0 and is bounded by C|w(s)|. Dominated convergence proves
GFL4.1 even for signed w. The assumption that the weight is fixed and
independent of epsilon or the density is essential to this argument and
is stated in the candidate.

For w(s)=s^(-a), 0<=a<1, rescaling gives

    epsilon^(1-a)
       integral_0^(tau/epsilon)u^(-a)(1+u^2)^(-sigma)du.

The integrability at zero uses a<1. The large-u exponent is a+2sigma.
The three orders in GFL4 are consequently correct, including the
logarithm when a+2sigma=1. None has a nonzero limit.

## 4. Physical transport derivative and its different scaling

The semigroup relation E_s(S_t f)=E_(s+t)(f), applied at the Gaussian
packet, gives

    T P_w
      =integral_0^tau w(s)epsilon^(-1)G'(s/epsilon) ds.

For the unweighted case this is exactly
G(tau/epsilon)-G(0), tending to 1-G(0)>0. Strict positivity holds because
psi_r is not identically one and a nondegenerate Gaussian has positive
mass where psi_r<1.

For s^(-a), the same rescaling gives

    epsilon^(-a)
       integral_0^(tau/epsilon)u^(-a)G'(u)du.

The derivative G' is strictly positive on u>0 because decreasing the
variance increases the expectation of a nonconstant even decreasing bump.
Near zero, q'(u)=O(u) and smoothness in q give G'(u)=O(u). At infinity the
fixed plateau gives exponential decay. More explicitly,
partial_q(psi_r*gamma_(2q))(0)=(psi_r''*gamma_(2q))(0);
psi_r'' vanishes on the plateau, so this derivative is bounded by a
polynomial in q^(-1) times exp(-c/q). With q=(1+u^2)^(-1), multiplication
by q'(u) retains exponential decay in u^2.

Thus c_a=integral_0^infinity u^(-a)G'(u)du is finite and strictly positive
for all 0<=a<1, proving the stated asymptotic c_a epsilon^(-a).
At a=0, c_0=1-G(0), as required. The transport and collision scalings are
different; the candidate correctly does not cancel them.

## 5. Scope of the obstruction

The example uses a genuine full stable kernel and smooth initial
probability data. It excludes a uniform strictly negative coherent-core
collision source for these bounded fixed-radius virtual-flight averages,
including every fixed integrable weight. The early layer has been
quantified rather than simply discarded.

The argument does not refute the time-integrated signed transport
premise AT_theta, does not apply without extra terms to density-adaptive
weights or radii, and supplies no counterexample to backward Holder
regularity. A critical nonintegrable virtual-time weight would require
renormalization and separate endpoint estimates; it lies outside GFL's
claim. No material issue was found in the frozen scope.

