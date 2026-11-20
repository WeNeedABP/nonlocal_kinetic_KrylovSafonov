# Audit: bounded conditional entropy and its physical current

Date: 2026-11-19. Auditor: `/root`.

Candidate: `../notes/challenge_bounded_conditional_entropy_budget.md`, Git
blob `096c0f5904c76ccc7a8250ef7087f7cff63ceb4f`.

Verdict: **NO_GAP_FOUND at the explicitly stated scope.** Sections 1--5
give moment-free auxiliary and common-source estimates for an arbitrary
finite nonnegative original phase measure. Section 6 is a smooth physical
identity with a locally integrable original first absolute velocity moment.
The note does not prove an unweighted physical transport estimate or the
target theorem.

## Independent checks

1. Disintegration at fixed x gives `g/rho=J nu_x`, where `nu_x` is a
   conditional probability. Jensen for
   `eta(r)=(1+r)log(1+r)-r` gives
   `integral rho eta(g/rho)<=M integral eta(J)`. The kernel integral is
   finite both at a Bessel singularity and in its exponentially decaying
   tail. No entropy of the spatial marginal is needed.

2. Both `g` and the lifted `rho` solve the same auxiliary constant matrix
   heat equation. The Hessian of the perspective is
   `rho/(1+r) |grad r|_B^2=(rho+g)|grad log(1+r)|_B^2`.
   This proves the displayed dissipation with the stated sign. Although
   the lifted marginal has infinite velocity mass, the perspective and
   its Hessian are integrable; the proof never subtracts two separately
   infinite reference entropies. Gaussian conditional Fisher estimates
   justify positive-h cutoff limits, and nonnegativity passes h down to
   zero in the integrated bound.

3. For a perturbation of g, the derivative is `ell+a(x)`, where
   `ell=log(1+r)` and `a=integral[log(1+r)-r]dv` lies in `[-1,0]`.
   Pullback through the common original-source observation is exactly
   `S_h^*[J ell+a]`. The conditional velocity covariance of S_h is
   `h^p I/2`, so the Gaussian mixture bound on r yields the logarithmic
   source norm. This does not charge the numerator and marginal as
   independent signed sources. The positive interpolation argument also
   avoids an unjustified derivative through zero or outside the cone of
   positive measures.

4. The shift functional is the average relative entropy between the two
   infinite-background densities `rho+g` and its velocity translate,
   expressed by a finite nonnegative integrand. Translation leaves rho
   unchanged. In the difference of the two full logarithmic gradients,
   `grad_x log rho` cancels. This gives the correct carrier `rho+g` in
   (C17)--(C18); it is not the generally false reverse-score budget for
   `f/(Jf)`.

5. In the actual positive-matrix representation, the v-independent
   source-test component a has zero velocity Hessian. Integrating the
   remaining term once by parts gives the main negative square using
   `grad_v g=(rho+g)grad_v ell`. The matrix-gradient terms are controlled
   by `g|grad_v A_h|^2`, and the shift error by
   `(rho+g)|J grad_v ell-grad_v ell|^2`. Young's inequality leaves the
   stated half of the elliptic main square. The h weight needed to pay
   those two errors is explicitly retained.

6. The physical observed current is `j=S_h J(V mu)`. Commuting the two
   observations with the original continuity equation gives (C22) in
   current form; it does not give transport velocity v. Differentiating
   a gives `grad_x a=-integral r grad_x ell dv`. Consequently the
   transport production is exactly
   `integral g(beta-bar_beta).grad_x ell`, including the subtraction of
   the conditional spatial mean current. The added first-moment
   hypothesis is sufficient to define this current, and is not silently
   imported into the earlier auxiliary or source conclusions.

## Remaining obligation

The available auxiliary spatial square carries `h^(p+1)`. Bounded
original velocities alone do not pay the physical covariance current
uniformly as h tends to zero. A later argument must prove the missing
kinetic coercivity or another explicit signed cancellation. Dropping
that current, treating the two marginals as sharing physical transport,
or inferring spatial absolute continuity from the bounded conditional
entropy would exceed this audit.
