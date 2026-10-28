# Scoped review of the nonperturbative closure

Date: 27 October 2026.
Read completely: work/np_front.tex, work/np_entropy.tex, work/np_closure.tex.
Inputs independently read: angular_entropy.md AE4--AE5, conditional_holder_bridge.md CB7, projected_hitting.md PH1--PH3, finite_time_nonconcentration.md FT1--FT2, relative_variance.md RV1/RV3/RV6.

Verdict: NO SUBSTANTIVE GAP FOUND in the written finite-radial-field theorem and the uniform-N equivalence, conditional on the inherited growth/covering/tail bridge and constant kinetic density gradient theorem explicitly cited.

Provenance: I proposed the partition-selector/constant-small-jump mechanism to the root and closure author before their complete proof was written. The review reconstructs their written implementation and the additional uniform-N equivalence; it is not an unprompted independent discovery and not formal verification.

## Checks

1. The partition extremals are exactly extremized by the signs of the integrated radial second differences J_(j,theta), not by individual delta_w^2 values. The theta selectors are measurable and even. The sign of the small-jump replacement error is not fixed, because aggregate and pointwise signs can differ. The closure correctly takes its absolute value and adds e_epsilon(t+1).

2. Whole-velocity clipping preserves the essential-bound formulation almost everywhere. The compact velocity cutoff makes all nonzero receiving data classical and keeps exterior changes away from base points. The partition extremals then are continuous by a common quadratic second-difference bound, radial tail domination and dominated convergence. This legitimately repairs the a.e.-source/contact interface.

3. The explicit constant-small-jump + finite-proposal evolution exists for every epsilon with arbitrary measurable base/angle selectors. It admits strong Markov restart and classical stopped comparison. Evenness cancels finite annular compensation drift. No claim about existence for fully rough infinite-scale selectors is needed.

4. The approximation remains a finite-radial-label class. Its extra low-radius constant label has zero posterior energy, and the high-radius restrictions contribute less than the corresponding full N_theta energies. Entropy is therefore uniform in epsilon. It is permissible to count N+1 fields instead, with the same final structural dependence on N.

5. The entropy-to-PO conversion uses the un-killed full law and the inclusion
   1_(t<tau) 1_B(t,X_t) <= 1_(B x B1)(t,X_t,V_t).
   The split at density threshold A gives A|B1||B|+C_N/log(1+A), yielding a modulus. It is not an assertion that killed laws solve the original conservative forward equation.

6. Time reversal of the coefficient and reflection x -> -x put the backward-characteristic process into the same entropy class. Kinetic dilation changes radial cells to r^{-1}I_j, preserving N and all bounds. The growth/covering constants can thus be iterated uniformly within the N-class.

7. In the entropy proof, the Fourier commutator sign is correct:
   xi.partial_eta Phi_h=c psi_0-(c/h)int_0^h psi_r.
   Hence smoothing the forward equation yields the sum of positive restricted generators acting on (a_j-c)mu plus M_h p_h.

8. The short directional posterior estimate first converts direction to isotropic ordinary energy, uses local density ratios to replace its weight by the endpoint minimum, then applies the two-shear path comparison. This does not invoke the false unrestricted per-direction shear inequality ruled out by AE3.

9. For long jumps the overlap comparison pays R_h-R_(A h), whose integrated logarithmic telescope is bounded by (M^2-m^2)log A. The dyadic weights 2^{-k sigma} sum against log A_k for every fixed positive sigma. Radius independence of a label within a fixed cell, and then the finite sum over labels, are precisely what make this argument valid. No contrast smallness is used.

10. The entropy pair inequality and E_J normalization have matching factors: the 1/2 symmetric pairing gives the displayed (m/2)E_A0 coercive term and 1/(4m) posterior-cost coefficient. Whole-space entropy Phi(p)=(1+p)log(1+p) remains integrable for mass-one bounded densities, and initial smoothing entropy has only logarithmic divergence in h, which is integrable.

11. Uniform-N equivalence: for fixed compactly supported classical G and compact base set, small/large increment discrepancies are bounded by C||D_v^2G||a^{2-sigma} and C||G||b^{-sigma}. On the intervening compact annulus delta^2_(r theta)G is uniformly continuous in (z,r,theta). Finitely many interval cells give uniform-in-base approximation of both full extremals by restricted extremals.

12. Clamping TG into the interval [M^-_Pi G,M^+_Pi G] gives a bounded-source residual. The same-function kernel is realized by a measurable base-dependent scalar interpolation of the two endpoint selectors. It is an actual finite-class equation for G, not an application of a solution theorem to an unsupported extremal inequality. This avoids the two-sided viscosity approximation gap.

13. For arbitrary-sign cutoff G=chi f in the uniform-N argument, the commutator is not sign-controlled, but its receiving points are separated from the base by a fixed margin and its size is bounded by C||f||. This justifies H0. Smaller fixed cylinders and a finite interior covering recover the stated original target.

## Scope

The review does not prove the unrestricted theorem. The N-dependent entropy route cannot be made uniform by asserting full-law equiintegrability: FT1--FT2 rule that out. Projected PO and same-evolution same-time spatial overlap remain legitimate, unresolved alternatives. Classical means the explicit local C^1_(t,x), C^2_v a priori class (or the stated uniform absolute second-difference condition), as in CB7.

Minor integration corrections reported to author/root: duplicate np:radial-class label; stray literal commas before measure differentials in closure displays. No mathematical conclusion depends on these typographic issues.

