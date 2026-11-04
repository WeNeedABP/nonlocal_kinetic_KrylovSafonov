# Independent audit of faithful velocity observation and horizontal flux

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Audited source: `regularization_velocity_observation_horizontal_flux.md`.
Frozen source blob: `1604c8c4a3612bb53d0aa69b42ff5ad29a15a338`.
Verdict: **NO_GAP_FOUND within the explicitly stated auxiliary scope.**

The audit reconstructed every displayed identity and the deletion scaling.
It did not assume that the unpaid local rigidity statement is valid.

1. The physical transport calculation has the stated sign. Differentiating
   the spatial observation gives minus the actual V times its spatial
   gradient; adding the observed v transport leaves `div_x B`. The exact
   second-order Taylor segment formula in v gives `D_v^2:G` with no remainder.
   The predictable compensator and initial tag can remain history dependent.

2. The bounded logarithmic derivative of the heavy-tail velocity density
   compares every segment shift by at most `exp(C epsilon/delta)`. Applying
   the covariance bounds inside the expectation gives the two-sided matrix
   bound against the observed tagged density. Positive spatial smoothing
   makes that density strictly positive; omitting it gives the stated
   measure-in-x formulation instead.

3. Conditional Cauchy--Schwarz proves the quadratic action bound. Its
   integrated right side is exactly the second moment of the independent
   velocity observation noise, multiplied by tag mass. The zero first
   velocity moment and the second moment identity for B follow by the
   substitution `v=V+delta h`. No pointwise bound on B/rho follows, and the
   note correctly declines to use one.

4. In the receiver argument, the even J average of the two receiver losses
   is bounded by source loss, the absolute centered raw curvature, and the
   literal receiver overshoots. Also J is bounded by a constant times nu's
   density. For |V|<=L and u in B_L, the uniform receiver density is at most
   `C L^sigma J(u-V)`. The second velocity moment pays the complementary
   event by `C L^-2`. Minimizing `L^sigma D+L^-2` gives precisely
   `D^(2/(sigma+2))`. The resulting decoder depends only on time and x.

5. For each fixed profile and its finite L, that decoder is continuous and
   bounded. Ordinary dominated convergence therefore permits an arbitrarily
   small spatial observation chosen AFTER the field and law are fixed.
   This preserves the claimed integrated decoder loss, without asserting a
   uniform modulus or a uniform lower bound for the spatial observation
   scale. Velocity observation changes no spatial decoder value.

6. Under the bounded-jump deletion, the normalized covariance and second
   moment are structural on the changed law itself. The density martingale
   has conditional mean one at the initial sigma field, so it preserves the
   initial tagged distribution. The rescalings give
   `epsilon=N^-1/2` and the full curvature factor `N^(sigma/2-1)`.
   The normalized time-integrated color loss has the additional 1/N time
   factor cancelling the physical integration horizon. The range envelope
   and the spare moments of J pay the stated receiving overshoots.

The four simultaneous limiting properties in VOF5 consequently follow from
the stated actual TSC/AHB input and BOD's paid deletion. The exact unresolved
issue is the proposed incompatibility of those properties with the local
kinetic forward equation containing the horizontal flux. Uniform ellipticity
of G/rho and small quadratic action alone have not been shown to remove that
flux, yield full phase L^p bounds, preserve tag information under a further
spatial observation, or establish an overlap bound.

The complete original mathematical target remains unresolved.
