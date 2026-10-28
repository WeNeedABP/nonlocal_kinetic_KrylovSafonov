# Independent audit of the partial-Legendre pressure defect

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in PLD at Git blob
`4117388d323db5f3274ecb4916f9ffb25daebeec`.

The full source `source_partial_legendre_pressure_defect.md` was read
and its direct argument reconstructed independently. In particular:

1. The true L2 martingale and the integrated-position equation justify
   U_tt=e after smoothing the call payoff. The integrand multiplying
   dV is bounded, so its stochastic integral is a true L2 martingale;
   the position has finite variation and contributes no cross variation.
   Conditional Cauchy--Schwarz makes the Hessian positive semidefinite.
   The continuous call expectation is therefore the convex W^{2,1}
   representative. All moment measures used are locally integrable
   densities under the explicitly assumed spatial occupation AC.

2. The partial conjugate identity has the correct normalization:
   F(t,p)=integral_0^p Z(t,a)da, with no missing additive time function.
   Partial minimization of U(t,x)-px at fixed p is convex in t, so F
   is concave. On compact time and mass rectangles the second-time
   concavity measures have locally bounded mass and integrate against
   dp to give nu=-F_tt.

3. The actual coupling bounds the squared L2 distance of the monotone
   quantiles. Integrating the resulting difference-quotient estimate
   proves Z in H1_t L2_p. The canonical quantile is continuous in L2
   because the actual coupling makes Law(X_t) continuous in W2. Thus
   the H1 representative and the canonical quantile agree as L2
   functions at EVERY fixed time. This justifies the countable
   rational-time deletion used in PLD3. For each remaining p, the AC
   time path Z and continuity of U pass the subgradient inequality
   from rational times to all times. Atoms at exceptional times and
   vacuum gaps therefore cause no hidden evaluation assumption.

4. The quantile and original currents are finite signed spatial
   measures almost every time and have identical spatial derivative.
   Their difference is zero: a nonzero spatially constant distribution
   on the whole real line cannot be a finite measure. At almost every
   time, spatial AC makes the quantile injective modulo null sets, so
   current equality identifies u=Z_t with b composed with Z. Commuting
   distributional derivatives gives Q_p=-u without composing a rough
   physical momentum equation with the CDF.

5. The substitution dt dp -> rho dt dx is precisely strong enough to
   transfer every physical Lebesgue exceptional set in the Alexandrov
   expansion. At the retained mass point rho>0, U_x=p, and the actual
   quantile derivative gives displacement k=b h+o(h). The exact
   conjugate identity cancels the linear k term, so the quadratic
   coefficient is e-2mb+rho b^2=e-m^2/rho. The remainder remains o(h^2).
   No unproved estimate for nearby arbitrary conjugate maximizers is
   needed. The one-dimensional concavity measures on almost every p
   slice then identify the joint AC part of nu as stated.

6. PLD5 is valid with its additional directional-measure hypothesis.
   Disintegrating both nu and D_p nu against one positive time measure
   gives D_p nu_t=sigma_t almost everywhere, using countably many
   compact smooth spatial tests. In one dimension a measure with
   measure derivative is a BV density: subtract a BV primitive of
   sigma_t and use that a distribution with zero derivative is constant.
   A joint null carrier has null p slices for dt-almost every t, so
   these densities vanish on the AC part of the time control measure.
   Their derivatives vanish there as well. The remaining time measure
   is carried by one null set. Localization on slightly larger
   rectangles pays the boundary issue.

7. The pair-distance identity has the correct factors:
   integral F dp=E X/2-E|X-X'|/4. The mean position is affine under
   the true martingale hypothesis, giving G''=4 pi_t#nu. Joint
   singularity does not imply singularity of this time projection.

The finite spatial and velocity moments, the WHOLE spatial occupation
AC, and (for singularity) the WHOLE monokinetic premise are substantive
hypotheses. Neither actual pathwise BV velocity nor the physical
entropy identities have been shown to imply D_p nu is a measure.
Even that extra hypothesis still needs a legal connection to the
actual source. The audit does not remove either remaining obligation
or identify a binary spatial tag with a velocity graph.
