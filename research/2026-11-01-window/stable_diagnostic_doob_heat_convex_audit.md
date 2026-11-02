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

## Second audit: DHC6--11 and the arbitrary-fine full-Gram upgrade

Audited the expanded exact source blob
`34023acdb3d75c80074aa4853735d9f052e1271e`.
Result: NO GAP FOUND in DHC6--11. The initial DHC1--5 proof is unchanged.

The two partial derivative formulas DHC9 have the stated signs:
partial_s eta=eta/h cancels the physical death coefficient, and
partial_t eta=-eta/h cancels the same leading entropy against the
terminal Doob death. There is no residual coercive F0/h in the defect
equations.

The actual-cap Gaussian old-addition estimate follows independently
from the two elementary integral bounds in DHC10. In particular
int m|partial(d/m)|^2<=4 delta^2 M A, and the weighted cross term
is paid by Cauchy--Schwarz with n<=K m. This gives delta K M, not
the false cap-free mass bound refuted by GOA. The actual factors
delta=O(ell), K=1/h exactly cancel the inverse-Gram scale 1/ell.

For DHC16 the bounded latent label is the Radon--Nikodym derivative
of the latent old addition with respect to the latent old measure.
Its conditional mean is the observed d/m. Its derivative is the
old-posterior covariance with the Gaussian score. Lifting n/N through
that same posterior has KL exactly D; the Gaussian exponential moment
then pays the noise square by C(D+1). This verifies the entropy-paid
refinement. Its joint dependence on a random Gram is correctly retained.

The improved actual joint cap DHC17 is an inequality only. It follows
from hZ<=1-W, and cannot be differentiated as an identity between the
observed ratios.

DHC10 keeps the actual and auxiliary clocks separate. The actual
conditional priors are fixed before the independent auxiliary Gram is
averaged. A positive Gaussian base is retained for the finite-band limit;
at that stage inverse moments have a deterministic majorant. The full
Gram's small-q lower floor then supplies its uniform inverse moments,
before the Gaussian devices are removed. At fixed positive lag this
justifies arbitrary-fine extra spatial blur. It does not justify a
zero-lag current limit or a uniform inverse bound for empty finite clocks.

For the two-sided upgrade, the attenuation Fisher difference is bounded
by (1-eta) times reverse Fisher. The latter is at most 4(M+N)A by
ordinary Gaussian score Jensen and m<=m+n. The positive recent-addition
coefficient term is at most k J_rev; its cross term is controlled by
sqrt[J_rev int m|partial(b/m)|^2], and the square uses the bounded k.
The independent entropy-defect widths supply the large-q caps. Adding
these two estimates and the cap-paid old estimate proves DHC21.
Time averaging uses only the actual finite old mass and integrated
recent source mass. Thus DHC22 is uniform in fine spatial blur at fixed
master cutoff for every sigma in (0,2), with absolute heat differences
inside the averaged time integral if desired.

This is a genuine strengthening of the common-heat comparison. The
chronological identities still cancel its leading eta from both the
entropy and current; no final target estimate follows.
