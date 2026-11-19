# Independent audit of the moving-forecast density-power denominator

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.
Candidate: `../notes/root_moving_forecast_density_power_bound.md`,
Git blob `cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`.

Verdict: **NO_GAP_FOUND** in the original-law estimate R1--R10 and
the stated source formula R14. The relative comparison R12--R13 is
correct conditional on its explicitly separate weighted-deficit
lower ledger R11. This is an auxiliary positive-noise theorem.

Disclosure: root suggested the moving-focus cancellation during the
auditor's development of the companion density-weighted collision
theorem. This is an independent written reconstruction of the frozen
denominator proof, not a claim of blind review.

## 1. Correct carrier in the absolute paired estimate

For a Gaussian of covariance delta squared, its absolute Hessian is
bounded by C delta^(-2) times the Gaussian of twice that covariance.
The exact integral second-difference formula therefore gives R3's
small-displacement bound, including the triangular weight of total
integral one. After integrating the actual source measure nu, the
wider density is a translate of G_delta*rho. Its Lp norm is at most
that of rho; Holder against the ACTUAL rho^(p-1) gives precisely R_p.
No changed source density or pointwise comparison of an arbitrary
prior is inserted.

For large displacements, the two translated densities and twice the
original one give the bound 4 R_p, again by Holder. The absolute
value is taken before the actual row multiplier is bounded by Lambda.
Thus R3 legitimately controls arbitrary source-dependent rows, not
only a constant-coefficient signed convolution.

Polar integration of min((|c||w|/delta)^2,1) gives the two terms
1/(2-sigma) and 1/sigma in R4. The statement at c=0 is exact and
requires no limiting convention for a nonzero integral.

## 2. Moving focus and the chain rule

With c'=−1, the finite-variation term V dt in dX cancels the derivative
of cV. The remaining forecast jump is c(t)w on the SAME trajectory,
with the SAME predictable compensator. There is no Markov requirement.

The first variation of int rho^p is p G_delta*rho^(p-1). Pairing its
actual jump generator by evenness gives R5, including its factor p/2.
The source density in R3 is exactly the actual forecast marginal at
that time. Therefore R6 follows with the asserted factor p and with
no lower ellipticity assumption.

The same-history retained-mark approximation is legitimate: the
removed small compensated martingale has quadratic rate bounded by
C Lambda r^(2-sigma), and symmetric-annulus drift is zero. The initial
phase may have arbitrary tails because only the difference of paths
is estimated. Its forecast error is bounded by a finite constant
times the small velocity error on the declared finite interval.

At a fixed mark cutoff, one may use the exact positive-segment power
formula on time partitions after convolving the explicit weak source
with the Gaussian. This avoids any unjustified inference that a
TV-Lipschitz measure curve has a TV-norm derivative. The convolution
source also has an explicit Bochner-integrable L1 kernel representation
at that fixed cutoff; separability alone is not needed as a substitute
for that representation.

Gaussian translation continuity gives the asserted L1 and uniform
convergence of densities. Their common upper bound controls rho^p
and rho^(p-1), including when 1<p<2. The first-variation tests and
their first two derivatives consequently converge and remain bounded.
The paired full-mark bound min(|c w|^2,1) is integrable uniformly on
the finite focus interval. Passing the unchanged original k under this
bound proves the integrated identity and absolute continuity.

## 3. Focus averaging and normalization

For a=T_*+hu, c(t,u)=T_*−t+hu stays within 2h on the stated interval.
The relative bound R7 is therefore uniform in u. Averaging gives R10
directly. No derivative of omega appears; free transport was canceled
pathwise before the average. The L^(-sigma) factor is genuine because
the observed jump-to-blur ratio is |c|/(Lh epsilon).

For z=Dbar/(F_delta Rbar), the exact derivative retains
−z Rbar'/Rbar. Its adverse sign is controlled by the UPPER relative
bound on Rbar, yielding R12. Solving the linear differential inequality
gives R13 with the correct exponential and C0/F_delta factor.
Rbar is positive and finite, so the quotient is legitimate. The
candidate explicitly keeps the companion lower deficit estimate as
an input rather than proving it by this denominator argument.

## 4. Sources and scope

An actual signed forecast source contributes its pairing with
p G_delta*rho^(p-1). Since the Gaussian is a probability kernel and
rho<=M(2pi delta^2)^(-d/2), the absolute source bound R14 follows.
Its inverse spatial scale for p>1 remains present. Killing is favorable
for the upper reference-mass bound, but does not remove the separate
weighted-deficit killing cost in the normalized quotient.

The candidate correctly refrains from a zero-noise density claim or a
future-event conditioning argument. The verified result supplies the
denominator control for the same-history moving-focus weighted gap.
