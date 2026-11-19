# Independent audit of RMO32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: `notes/receiving_subquadratic_raw_optimizer_and_endpoint_log_bound.md`,
Git blob `7b2db2463e6aa4e2fad6881c1396a8e98f831071`.
Verdict: **NO_GAP_FOUND in the stated actual-optimizer, own-noise and
conditional scalar-clock scope.**

The complete candidate was read, including the revised amplitude
hypothesis and annular passage. CMM32 was independently audited by
this reviewer; NQF/HLS/HLC were derived or fully read in this window.
The exact LHE endpoint identity was independently audited earlier.

## 1. Compensated powers and the constrained optimizer

For u in [1/2,1], the logarithmic derivative of the left side of
RMO4 is decreasing in x=2u-1, and its value at zero is exactly
-(2-r)/2. This proves the key inequality. The chosen B is at least
kappa/2, so the negative Y part is uniformly bounded by the two
displayed overshoot powers. For positive Y, the two cases
zeta<=theta(u-1/2) and its complement give exactly the claimed
compensation and overshoot bounds.

For u>=1, the alternative lambda controls the positive part when
zeta<=u; the other case and the negative part are bounded by a
larger fixed C_r. Reflection covers u<=1/2. Thus the pointwise
inequality is uniform over the entire expanded decision range,
including values outside [0,1].

At the lower constrained decision boundary the derivative is
nonnegative and lambda is negative; at the upper boundary the
derivative is nonpositive and lambda is positive. Interior decisions
have zero derivative. Therefore lambda E Y<=0 in every case, which
is the precise sign needed after taking the conditional expectation.
The subsequent integration uses the SAME posterior and returns the
original unconditional overshoot distribution. No conditional
moment hypothesis has entered.

The binomial estimate at n=ceil(rp) yields RMO7. The identity
ell=(1/2)|Y|^(Q/(Q-1)) then proves the actual optimized Ls bound
for every fixed s<2 by choosing r>s and Q large. This improves on
the centered competitor moment without contradicting CMM's endpoint
L2 countercalibration.

## 2. Exact generator scaling and upper own-noise tail

The hard-cap causal commutator at a delta input is
v.grad_x K_h=partial_h K_h-L_bh K_h. The kinetic scaling derivative
has divergence d(1+2/sigma) and the two stated anisotropic factors.
Subtracting the transport term gives RMO10 with its exact signs and
the additional v.grad_x term. The physical age factor in RMO9 is
therefore exactly 1/h.

The HLS score bound gives the R log R growth of J_+. Bounded jumps
and a finite second Levy moment give the cumulant estimate used in
Chernoff; choosing a small multiple of log R yields the stated
exp(-c R log R) own-noise tail. Their composition gives the
exponential J_+ tail and a positive exponential moment. HLC's
paired lower kernel bound uniformly bounds the negative part.
The revised source explicitly retains the fixed admissible intensity
t>=T0.

## 3. Vertical saddlepoint lower tail and its exact coefficient

Integrating the original birth age first gives the factor
1-|w|^sigma in C(R). The two-cap Laplace bounds have radial and
transverse volume factor R^(-(d+1)/2), with one additional R^-1
from that factor. Scaling in the birth-age integral gives exactly

    C(R)=sigma int_0^R E_end(y)dy/y,
    R C'(R)=sigma E_end(R).

The saddlepoint rate therefore has I_R/(t E_end(R))->sigma.
At its vertical saddle, the x-score has no leading tilt, and
RMO10 has leading term (t/sigma)R C'(R). Its remaining terms are
O(|z_R|)=O(I_R/R). Hence I_R/J(z_R)->sigma as claimed.

The positive lower and upper Fourier bounds give logarithmic density
-I_R+O(R), because the Hessian norm is at most C exp(R) and its
smallest eigenvalue has a fixed positive lower bound. On a ball of
radius 1/R the log density changes by O(1). Differentiating RMO10
with HLC's bounded logarithmic Hessian gives only o(I_R) variation
of J on that ball. Its volume has a negligible logarithmic cost.
These estimates justify both the exponential-moment divergence for
eta>sigma and the stated lower coefficient 1/sigma for arbitrary
bounded weights. That coefficient is a necessary bound supplied
by this particular tilt, not a claimed optimal coefficient over
all possible tilts.

## 4. Full endpoint and same-prior logarithm

The exact annular domination included in the revised source is
essential and sufficient. The removed small-mark generator is at
least -C r^(2-sigma), and every retained annulus generator is at
least -C. Thus |J_(>r)|<=J_++C uniformly. The actual optimized Ls
bound and the own-noise exponential moment dominate these generators
against the real loss on the same joint observation measure.
Dominated convergence identifies the full signed expression with
the monotone nonnegative regret representation.

Splitting its positive part at J_+=R gives R B/h below the threshold
and C exp(-cR)/h above it. The logarithmic choice of R proves RMO18
with constants uniform in the prior, stage and native parameter
under the stated moment condition. At zero B the loss vanishes
almost everywhere on that same joint measure, justifying the zero
convention.

## 5. Scope and scalar comparison

Solving the hypothetical scalar differential inequality along
h=T-t gives RMO19 with the exponent (T/h)^gamma. The stated fixed
power noise cutoffs have a smaller exponent than 1/sigma, so the
displayed certificates do not beat that lower scale when gamma
is at least 1/sigma. The source correctly retains all other faces
and paid errors and does not equate this comparison with a no-go
theorem for the combined native current. In particular arbitrary
bounded own-noise weights are not claimed to be actual optimized
hinges or a complete native source history.
