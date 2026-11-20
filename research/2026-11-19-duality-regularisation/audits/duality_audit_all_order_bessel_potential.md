# Independent audit of the all-order Bessel matrix potential

Date: 19 November 2026 UTC.
Reviewer: `/root/adjoint_duality`.

CANDIDATE_VERSION:
`notes/challenge_all_order_bessel_matrix_potential.md`,
Git blob `8a6002d80add612cf5c4febb6b79dec46162d6fd`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate worker read the complete candidate, the complete SDK source and its
matching audit, the complete PMP source, and the earlier BP source. The new
Gaussian mixture, generator decomposition, transport commutator, and scale
perspective identity were recalculated. This is written mathematical
scrutiny, not formal verification or a proof of the unrestricted target.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked: B1--B21 as exact kernel, generator, forward-measure, and auxiliary-scale
identities in the declared finite-measure/test classes; the uniform positive
matrix premise was reconstructed from SDK's explicit secant construction.
Not checked as a new theorem: all historical martingale realization machinery,
a kinetic entropy absorption estimate, joint occupation integrability, or any
claim that the signed remainder itself generates a positive process.

VERDICT: **NO_GAP_FOUND in the auxiliary extension and exact identities.**

## 1. The Stein matrix premise is explicit and valid

SDK splits an even bounded Gaussian tilt p=fG into a retained positive Gaussian
component plus a centered density r dominated by a structural multiple of G.
For independent centered Y,Y' with density r,

    (1/2) E[(Y-Y')(phi(Y)-phi(Y'))] = E[Y phi(Y)].

Integrating the gradient along the segment and changing variables to its
current point yields the symmetric positive secant matrix M_r and
div M_r=-zr. Gaussian domination gives M_r<=K² M_G.

For Z_t=Y'+t(Y-Y') under Gaussian inputs, the conditional mean of
D=Y-Y' is (2t-1)z/v_t and its covariance is I/v_t, with
v_t=t²+(1-t)². The Gaussian ratio estimate and
|z|² integral exp[-t(1-t)|z|²]dt<=4 yield the stated pointwise upper
bound M_G<=C_d G I. Adding the retained Gaussian matrix before dividing
by p gives both a positive structural lower bound and a finite upper bound
for tau. Thus the candidate does not rely on a merely L² or nonsymmetric
Stein kernel.

Only the weak first-divergence/dilation identities are used in B12; no
stochastic bridge realization is needed there.

## 2. Modified Gaussian mixture and signed finite remainder

Put a=sigma/2, b=1-a. The derivative identity

    -(1/a) d/dQ [Q^(-a) exp(-mQ)]
       = Q^(-1-a) exp(-mQ)(1+mQ/a)

proves the candidate's exact tail integral. Consequently substituting r=Qu
into the common scalar kernel gives

    J_m=(c/a) integral_0^infinity r^(-a) exp(-mr) G_r dr.

Its total mass is (c/a)Gamma(b)m^(-b). Division by this mass yields the
gamma Gaussian mixture with multiplier (1+|eta|²/(2m))^(-b) and noise
covariance (b/m)I. The exponential factor removes the coarse-variance
divergence in every dimension and every sigma in (0,2). Its velocity
density can be singular at the origin; local integrability and positivity,
not boundedness, are the relevant properties.

The complement 1-exp(-u)(1+u/a) is O_a(u) near zero and bounded at infinity,
so its absolute u^(-1-a) integral is finite. After Q=u/m, the remainder
rate is bounded by Lambda c m^a B_a. It is an EVEN SIGNED finite kernel.
The gain-plus-loss adjoint TV bound has the correct factor 2.

The unweighted integral of the complement is zero:
the (1-exp(-u)) contribution is Gamma(1-a)/a, exactly canceled by
a^(-1) integral exp(-u)u^(-a)du. Multiplying the kernel by an arbitrary
mark-dependent departure row need not preserve zero total mass. The candidate
states this correctly and does not treat the remainder as a Markov channel.

## 3. Generator and forward equation

At each Q, SDK's dilation formula for the normalized tilted Gaussian contains
a_k(Q)^(-1). Multiplying by a_k(Q)cQ^(-1-a)q_m(Q) cancels that normalizer.
After the dilation substitution, the frozen original row is evaluated at
w/sqrt(u), exactly as in B8. The prefactor Q/2 yields the factor 1/2 in B12.

The mixture of the positive Stein matrices is bounded above and below by
the SAME scalar J_m times structural constants. On disintegrating a positive
actual population over its original (t,x) and departure histories, this gives

    matrix flux = Z_m A g,    g=Psi_m *_v mu,

with structural ellipticity of A. It does not interchange sender and receiver
or identify the original population mu with g.

The original forward equation is therefore T mu=(Z_m/2)div_v²(A g)+S_m.
All pre-existing source, exit, and terminal measures remain in S_m, as does
the signed finite complement. For a population having additional evolving
weights, their actual source terms must also remain in S_m; “averaging
histories” alone does not erase such terms.

The core operator identity is justified for bounded C² velocity tests with
bounded Hessian; compact smooth spacetime tests provide the distributional
forward version. Finite N mass and finite signed remainder justify Fubini.

## 4. Transport signs and weak extension

Using the Fourier convention exp(-i eta.v),

    Fourier[z Psi_m] = i grad_eta Psi_hat
       = -(b/m) i eta (1+|eta|²/(2m))^(-1) Psi_hat.

Thus F=(z Psi_m)*mu=-(b/m)grad_v P_m g, including its sign.

Direct convolution of streaming gives

    Psi_m(v mu)=v g-F,
    Psi_m T mu=Tg-div_x F.

Hence

    Tg=Psi_m T mu+div_x F
       =(Z_m/2)div_v² Psi_m(A g)
          -(b/m)grad_x.grad_v P_m g+Psi_m S_m.

This proves the signs in B16 and B17. The operator conjugation may first
be read on Schwartz tests; on the stated smoothed finite-measure class it
is the same distributional identity.

No moment of the original V is needed. For a compact smooth test, convolving
in velocity with the exponentially decaying Bessel kernel gives a test whose
streaming factor v.grad_x remains bounded and integrable against a finite
measure. The posterior-noise expression gives the same weak extension.
The added noise itself has finite moments.

The bound integral |SF|²/(Sg)<=db mass(mu)/m is exactly conditional Jensen
for this added noise, followed by any mass-preserving positive probability
smoothing S. When the original (t,x) projection is singular, the quotient
is a Radon--Nikodym/perspective expression over that base projection; it
does not assert a Lebesgue phase density.

## 5. Auxiliary scale flow and the perspective factor

For fixed ORIGINAL mu, r=1/m and
g_r=(1-r Delta_v/2)^(-b)mu, direct multiplier differentiation yields

    partial_r g_r=(b/r)(P_r-I)g_r.

P_r is a positive probability convolution. The finite rate b/r is harmless
on r-intervals separated from zero; the candidate does not assert a finite
total event count from r=0.

For a fixed signed nu with |nu|<=M mu, the observed pair (g_r,z_r)
has |z_r|<=M g_r. Let theta=z/g. Differentiating the perspective gives
2theta partial_r z-theta² partial_r g. Writing the gains at their
original sender v yields

    (b/r) integral g(v)P_r(dw)
      [2theta(v+w)theta(v)-theta(v+w)²-theta(v)²].

This is -(b/r) integral g(v)P_r(dw)|theta(v+w)-theta(v)|².
There is NO extra factor one half. The candidate's B20 is correct.

The perspective is Lipschitz on the cone |z|<=Mg with gradient bounded
by constants depending on M; this and finite-rate TV differentiability
justify the chain calculation on every positive r interval. Positive
velocity smoothing removes denominator zeros on each nonzero base fiber.
Approximation and monotone integration then bound the accumulated
dissipation by M² mass(mu).

This auxiliary equation cannot be applied to A_r as though it were a
fixed passive label: the Stein-mixture numerator changes with r. The
candidate retains that distinction.

## 6. Projected-occupation transfer and unresolved coercivity

If an original velocity belongs to U and the added noise has size at most
R0, its receiving velocity belongs to U+B_R0. Positivity gives B21.
Therefore suitable joint integrability of the observed g on enlarged finite
velocity strips would control original (t,x) occupation. The statement does
not imply or require universal Lebesgue phase integrability of mu.

The decisive unresolved term is still the deterministic mixed kinetic
commutator. Its linearity and explicit multiplier do not make it lower order
or prove entropy absorption. The resulting local-matrix equation acts on
g in its flux but on mu in its original time/streaming derivative. Replacing
one by the other would be a different equation.

The candidate is therefore a valid all-order exact analytic representation,
with a potentially useful Markov scale flow, and not a completed local
Aleksandrov reduction. A joint physical/auxiliary-time functional must pay
the moving numerator, true source measures, and mixed commutator before
an occupation theorem follows.

