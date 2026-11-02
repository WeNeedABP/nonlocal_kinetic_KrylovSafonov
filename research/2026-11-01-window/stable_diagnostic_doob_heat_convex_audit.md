# Audit of the one-sided Doob common-heat comparison

Date: 2026-11-02. Auditor: `/root/stable_diagnostic`.
Exact source: `stable_diagnostic_doob_heat_convex_comparison.md`, blob
`aeecc7d57f42f372e737e7a66f44cc77dfd13842`.
Result: NO GAP FOUND in DHC1--5 under its explicit resampled-clock scope.

1. For fixed old m, the second variation of common heat loss is exactly
   integral z^2/(m+n) minus integral (Qz)^2/Q(m+n). Conditional
   Cauchy--Schwarz and conservation of mass prove nonnegativity.
   This supplies numerator convexity, without the false joint convexity
   in both populations. The factors eta and 1-eta in DHC2 are exact.

2. Under a common Student observation, each normalized directional
   score is bounded by C sqrt(A_e), also after further common Gaussian
   heat. Hence relative Fisher is bounded by C mass(c) A_e. The separate
   bounded-ratio entropy cap gives the large-q bound. Integrating
   min(q A_e,1) against q^(-1-alpha) gives exactly
   A_e^alpha/[alpha(1-alpha)], so the claim for any finite upper cutoff
   and for the full q range is valid.

3. For d/m=c and n/m=r the changed-old Fisher formula in DHC3 is
   correct. Common observation of the positive latent old addition
   gives |partial c|<=C c sqrt(A_e). The coefficient change and cross
   term are bounded by C delta N A_e, and the square by
   C delta^2 N A_e. The entropy defect itself lies in an interval of
   width N log(1+delta); consequently its before/after difference,
   rather than either endpoint separately, supplies the stated
   large-q absolute bound. This proves DHC5 with the same min(qA_e,1).

4. The actual prior inequalities and the averaged source mass
   integral B_s ds<=(1-eta)L are sufficient to combine these steps.
   For the possibly nonunit direction (-ell theta,theta), use the
   displayed quadratic A_e directly; homogeneity makes the bound
   unchanged. At S=ell^(1+1/sigma), A_e^(sigma/2)
   <=C(ell^(-1)+R^(-sigma)). The claimed C_R L/h debt follows for
   small h and ell, and the kinetic R=h^(1/sigma), ell=c h calibration
   follows as stated.

5. The auxiliary heat atom must be independent of the actual clock
   on which the Doob future prior was conditioned. Otherwise beta can
   change when q is added, and DHC6 is not the relevant Palm identity.
   The source explicitly retains this restriction. It also fixes the
   observation scale during differentiation and does not discard a
   changing-background derivative.

The resulting strict numerical eta is genuine in this heat comparison,
but does not create a strict coefficient for the target entropy: the
same eta multiplies the leading actual past entropy and Student current.
DST's bounded defect still needs its actual face integral. The signed
fine-current criterion therefore remains unresolved.
