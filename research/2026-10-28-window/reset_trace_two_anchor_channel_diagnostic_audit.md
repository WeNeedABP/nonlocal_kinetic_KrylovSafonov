# Independent audit of the two-anchor and posterior-complexity diagnostics

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Verdict: **NO_GAP_FOUND** in the exact diagnostics and their stated scope.

Frozen source: `entropy_approximation_two_anchor_channel_diagnostic.md`,
blob `80d0ea9e222235d395f5caab4497db09d6f0ab8d`.
The complete source was reconstructed, using the already read RCH
channel representation and its orthogonal-projection lower bound.

## TACA1. The channel test is necessary, not a factorization theorem

For the SAME base probability mu, the centered orthonormal R_j satisfy
Bessel's inequality against each bounded channel label A(.,s):
sum_j|E R_j A(.,s)|^2<=M^2. The deterministic increment correction
has zero projection. Conditional Jensen in pi_r and the exact channel
disintegration convert the reference's j-th projected square on its
unit log block into an integral against
`int_block r^sigma kappa_s(dr)<=C_sigma C_s`.
Summing and applying Bessel gives C M^2 C_tot. Orthogonal projection
contracts the remainder norm; the Hilbert-space triangle inequality
then yields TAC1.2 exactly. Its time-integrated version follows by the
same triangle inequality in time/block L2, with the stated measurable
orthonormal families. No sufficiency or measurable optimizer is inferred.

The sharp color bound instead controls projections of U-I. Centering
R_j within each tag kills E R_j I, so Bessel gives TAC2.1. It supplies
no algebraic estimate of the different projections E R_j k_w.

## TACA2. The initial two-anchor construction is exact

For beta=alpha/(1+sigma), concavity of the beta power gives both
`||x|^beta-|x-1|^beta|<=1` and the required beta-Hölder increment bound.
Thus TAC3's U_alpha has range [0,1], values 0 and 1 on the two entire
receiving velocity fibers, and exactly the stated constant-one sharp
same-time modulus. Its velocity increments and velocity jump energy
are identically zero.

A diffuse compact receiving-velocity law supports finitely many independent
Rademacher bits. The common coefficient a0+epsilon R_j(v) on finitely
many finite log blocks is even and elliptic. An additive deterministic
stable-comparable baseline below this coefficient plus finite proposals
on their finite union constructs the actual law. At its initial state,
U_alpha(X_0,V_0)=I, while the independent coefficient projections are
epsilon on their respective blocks. Hence K_N=epsilon^2 N.

The field is not classical at the anchors, and v partial_x U_alpha is
not canceled by its zero collision operator. The note explicitly confines
the conclusion to the INITIAL law and geometry. It supplies neither an
ancient solution nor a positive-time sharp failure family. Those scope
limitations are essential and are correctly retained.

## TACA3. Full coefficient complexity can be irrelevant to the observed tag

At the initial law, (I,X_0) is independent of V_0. Independent Gaussian
spatial and velocity observation preserves this product factorization.
The coefficient depends only on V_0, so its posterior covariance with
I is exactly zero; the tag posterior is independent of observed velocity.
Both tags still have positive posterior probability at every finite
spatial observation. The velocity-displacement and coefficient/tag
terms in the specified passive and centered-Shannon currents consequently
vanish. This is a valid distinction between full coefficient complexity
and the information seen by this particular tag, with no all-time claim.

## TACA4. Global orthogonality is not conditional orthogonality

For independent fair B and xi_j, A_j=B xi_j are globally orthonormal,
and E BA_j=E xi_j=0. After conditioning on all xi_j, however,
Cov(B,A_j|G)=xi_j and Var(B|G)=1. Thus the squared covariance sum is N.

The finite-mixture realization is also exact. Encode the xi vector by
separated compact coarse atoms z_J and set Z=z_J+delta B. At delta=0,
B is independent of the observation, so the conditional covariance is
E[xi_j|Y]. Small positive Gaussian observation noise recovers the finite
coarse index with probability tending to one. At fixed noise, as delta
tends to zero, the mixture densities converge in L1 and the bounded
posterior covariance/variance formulas converge pointwise. Splitting
the integral into the density change and the bounded posterior change
proves convergence of their integrated functionals. A small positive
delta makes all atoms distinct, so B and A_j are Borel functions of
the actual observed underlying phase variable, while retaining TAC6.3.

For S_h the same argument uses only: its small-h velocity marginal is
an approximate identity; its fixed-h kernel is positive and continuous;
and translations of that probability density are continuous in L1.
These are exactly the inherited triangular smoother properties. The
coarse index is recovered as h decreases, while the fine B displacement
can remain hidden at each fixed positive h.

For any prescribed finite logarithmic length D, choose h_high sufficiently
small and set h_low=h_high exp(-D). At delta=0 the auxiliary posterior
variance ordering keeps the recovered-bit covariance norms large over
this entire interval. Bounded finite-mixture convergence and dominated
convergence against its finite dh/h measure permit one positive delta
retaining a lower bound of order N D. The final wording correctly fixes
the interval LENGTH before choosing its absolute scale.

This only concerns covariances integrated ALONE. It omits the actual
increment displacement in the centered current, which can be small while
B remains hidden. The note does not claim a divergent full centered
entropy current or any positive-time PDE counterexample.

## TACA5. Scope of the suggested next action

The exact missing input is the positive-time global sharp-profile equation,
or another quantitative relation between the coefficient/tag covariance,
the actual increment displacement and the transport/source balance.
The source's proposed signed-current and WSB residual tests retain these
factors. Its static constructions show that neither anchor geometry nor
global Bessel orthogonality alone can supply the missing estimate.
No unrestricted target conclusion is inferred from this audit.
