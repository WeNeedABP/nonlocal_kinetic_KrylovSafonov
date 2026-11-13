# Root audit: actual product-source adjacent-degree transport countertest

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: SRF v1, exact blob d9a172b0039fb3331317d1c42e23cd515c8590b3.
Source: notes/actual_product_source_countertest_for_adjacent_degree_transport.md.
Verdict: **NO_GAP_FOUND for failure of the stated pointwise adjacent-degree inequality on the actual compact product-source experiment.** The note correctly excludes a native common-profile or target counterexample.

## 1. Product geometry and fixed data

I read the entire source and independently reconstructed its coefficients,
Fourier localization, global output estimates, and positive-Gaussian
restoration. The velocity law is the actual fixed eta_g=r0g/a0 from
SPC-G. It is independent of (X,I); its symmetry and finite fourth moment
suffice. The artificial law rho=c exp(-sqrt(1+y^2)) is fixed as well.
The sum of the two spatial color measures is the same uniform probability
on [-2,2] for every parameter. Their Bernoulli means remain strictly
between zero and one.

The intended assertion is uniform over tau and positive epsilon.
The construction is permitted to choose a smaller positive epsilon
at each fixed (tau,k), and it does so only after establishing continuity.
No claim about an actual evolved native cohort is inferred from a
single product-source experiment.

## 2. Characteristic function and localized oscillation

Gaussian subordination gives exactly

    phi(t)=C int_0^infinity u^(-2)
               exp[-u-(1+t^2)/(4u)]du.

With r=sqrt(1+t^2) and u=rs/2 this becomes a fixed multiple of
r^(-1) int s^(-2)exp[-r(s+s^(-1))/2]ds. The nondegenerate minimum
at s=1 gives phi(t) comparable to e^(-t)t^(-3/2).
Differentiating the positive integral gives the two displayed
expectations of s^(-1) and s^(-2); concentration and exponential
endpoint control give phi'/phi to -1 and phi''/phi to 1.
The same finite-order differentiation proves the stated derivative
upper bounds without differentiating an uncontrolled asymptotic.

For H_j, Fourier inversion gives multiplier
i^j phi^(j)(t+tau xi)/phi(t). At tau=t^(-2), k=t^3, split
|xi| at k/2. On the inner region the argument is between t/2
and 3t/2, and the multiplier is bounded by C exp(tau|xi|).
The Gevrey decay of chi dominates it because
tau sqrt(k)=t^(-1/2) tends to zero. On the outer region its
bounded numerator divided by phi(t) costs at most a polynomial
times e^t, whereas the bump tail contributes exp(-c sqrt(k)).
This proves the full C^r convergence in SRF11, including the
one output derivative used for b'.

On |o|<=1, removing the finite parent interval affects only
|Y|>=1/tau. Its exponential tails and their fixed derivatives
are negligible compared with every displayed signal term.
The uncolored conditional moments therefore have the specified
constant limits.

## 3. Affine and quadratic coefficients

The first three raw colored moment multipliers are, to leading order,

    H_0 ~ chi phi,
    E(V-Y) multiplier ~ i chi phi,
    E(V-Y)^2 multiplier ~ (v2-1) chi phi.

Subtracting the scalar predictor and its M2 moment consequently gives

    b ~ -a chi phi sin(ko)/M2,
    b' ~ -a k chi phi cos(ko)/M2,
    E[R1 D^2|O=o] ~ -a(1+y2)chi phi cos(ko).

The signs agree with the positive leading transport. Normal equations
kill every term in D partial_o p1 except b'D(D-mu), proving SRF17.

At each output, the degree-two increment is the residual projection
onto the monic quadratic orthogonal to 1,D. Its numerator is exactly
E[R1 D^2|O], and its squared norm tends to K. Averaging the sine
and cosine squares and restoring the density 1/4 gives precisely
all three constants in SRF20. In particular B_chi already includes
the factor 1/4, so it is not to be inserted again.

Their ratio is the positive constant in SRF21 times t. Thus no
single C can satisfy the proposed upper bound at degree one.

## 4. Global output control

Conditionally on O, V stays independent of the other variables,
so A=Var(D|O)>=v2. Since Y=(O-X)/tau when epsilon=0 and X has
fixed range, the centered conditional fourth moment of D is at
most C(1+tau^(-4)), uniformly in O.

The conditional Bernoulli noise is orthogonal to every function
of (X,V,Y). It can therefore be removed from the coefficients,
their derivatives, and their score pairings. Applying the
bounded-score identity to the residual of f_k gives
|b'|<=tau^(-1)sqrt(E[f_k^2|O]/A), while the quadratic residual
is bounded by its centered-fourth-moment Cauchy estimate.
Their product is at most C tau^(-3) E[f_k^2|O].

Outside |O|<=1, nonzero f_k requires |Y|>1/(2tau).
This proves the full absolute transport tail estimate SRF18,
so no unfavorable part was discarded. Conditional orthogonal
projection contraction proves the analogous gain estimate.
Both are exponentially smaller than the central signal.

## 5. Positive Gaussian error

At each fixed finite (tau,k), the output moments and their first
derivatives are Gaussian convolutions of the epsilon=0 moments.
Compact convergence and strict Gram positivity give local
convergence of the gains and transport.

For 0<epsilon<=tau, conditioning on (O,X) gives the stated
Gaussian density tilted by rho((O-X-epsilon Z)/tau).
Bounded log derivative of rho compares this with Gaussian
weights times exp(plus or minus |Z|), uniformly in O,X.
Hence its fixed moments are uniformly bounded. The fixed
range of X then gives the centered D fourth-moment bound
uniformly in epsilon. The score argument gives a global
transport tail controlled by C_tau E[f_k^2 1_(|O|>R)],
which tends to zero uniformly in epsilon<=tau.
The gain tails are easier. Thus the local convergence is
indeed global for all three quantities.

Choosing strictly positive epsilon_t sufficiently small at
each fixed parameter preserves the positive ratio divergence.
No uniform rate in t for that choice is required by the
inequality being refuted.

## 6. Exact limitation

The countertest concerns a proposed algebraic pointwise bound
from adjacent polynomial gains and the actual product-mixture
structure alone. Its absolute transport is exponentially small
for the original tau=t^(-2) choice. It does not preclude a
native fidelity remainder, a corrected estimate involving
other terms, or signed spacetime/cross-degree cancellation.
It supplies no common classical near-bit profile and no
counterexample to the original kinetic Hölder estimate.

This is a scoped written audit, not formal verification.
