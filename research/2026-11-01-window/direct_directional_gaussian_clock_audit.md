# Independent audit of the directional Gaussian clock

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `root_directional_gaussian_clock.md`, Git blob
`cea4259591a9bd749e1465d7bcd0d142b16dc053`.
Outcome: **NO GAP FOUND in DGC1--DGC3**, as a causal marking of an
already existing pure-jump law with the stated predictable compensator.
No kinetic regularity estimate or two-time entropy comparison is established.

## 1. Constants and endpoint normalization

For scalar Gaussian variance Q, the substitution u=r²/(2Q) gives

    ∫ Q^(-1-alpha) gamma_Q(r)dQ
      =2^alpha Gamma(alpha+1/2)/sqrt(pi) |r|^(-1-2alpha).

Integrating over signed r and probability surface measure counts every
nonzero w twice. Polar Lebesgue measure has surface area omega_d, hence
the coefficient omega_d/(2c_sigma) is correct, including d=1 where
omega_1=2 and the sphere consists of the two equally weighted signs.
Multiplication by predictable k_z(r theta) preserves the identity.
The quantities a_z are between lambda and Lambda; their normalized
endpoint densities are even and satisfy the stated Gaussian comparisons.
In particular the conditional first moment is exactly zero and the
second moment lies between (lambda/Lambda)Q and (Lambda/lambda)Q.

## 2. Tail reparametrization

For each predictable state and direction,

    (lambda/alpha)Q^(-alpha) <= A(Q)
       <= (Lambda/alpha)Q^(-alpha).

Strict positivity makes A continuous strictly decreasing onto (0,infinity).
The measurable inverse exists and gives the quoted Q/q bounds.
For each b>0, the preimage of {Q>b} has q-clock mass A(b), because
A(Q(q))=q^(-alpha)/alpha. Equality on upper intervals determines the
entire sigma-finite measure. This proves the pushforward identity without
differentiating a merely measurable a(Q).

For a globally bounded C² test function with bounded Hessian, the even
endpoint law makes the centered increment at most C Q in absolute
conditional expectation. The bound Q<=Lambda^(1/alpha)q therefore gives
integrability against q^(-1-alpha)dq at zero precisely because alpha<1.
All large-q clock sets have finite intensity. Changing between symmetric
physical-increment truncations and symmetric scalar-clock truncations
introduces no odd drift: each truncated first moment is zero by evenness.

## 3. Marking an existing jump measure

At a nonzero physical jump w, its direction is one of the two signed
polar representations. Conditional on that representation, Q has density
proportional to Q^(-1-alpha)gamma_Q(|w|); the multiplier k_z(w) cancels.
The fresh auxiliary randomization can be made causal, using independent
marks revealed only at that jump. Applying the predictable inverse
Q↦q then yields exactly the deterministic projected compensator in DGC2.

On a set bounded away from q=0 the clock has finite intensity. Its
counting process is simple, since each physical jump receives only one
clock mark and distinct physical jumps have distinct times. The usual
conditional exponential-martingale calculation therefore identifies its
Laplace functional as that of the deterministic-intensity Poisson random
measure. Applying this jointly to finitely many disjoint mark sets gives
independence of those counts and of future increments from the causal
past. A countable exhaustion extends the statement to the sigma-finite
clock. Future endpoint marks remain predictable-law-dependent and are
not independent Gaussian noise. No uniqueness or existence of the
underlying rough-kernel martingale problem is needed for this marking.

## 4. Limits of what was audited

Fiberwise scalar Gaussian convolution on a fixed affine line is a valid
Fubini disintegration for positive integrable densities. Applying a
particular scalar entropy theorem still requires its exact hypotheses,
its endpoint convention for singular priors, and every coarse-q term.
An oblique line direction changes the physical coordinate scale and
cannot silently retain a fixed upper clock cutoff.

The deterministic clock does not make the terminal recent component
independent of an earlier clock atom. Such an atom can affect subsequent
accepted births through the state. Thus DGC does not remove the
two-time response/source terms identified in the source's final section.
Those remain actual mathematical obligations.
