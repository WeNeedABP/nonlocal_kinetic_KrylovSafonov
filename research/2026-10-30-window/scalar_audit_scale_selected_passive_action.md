# Independent audit of scale-selected passive-action approximation

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Source: `current_scale_selected_passive_action.md` (SPA),
git-blob hash `6f3ddba66cad3ff8ad77808e56ee05545b4fd61f`.
Verdict: NO_GAP_FOUND in the stated analytic lemma, conditional on its
explicit positive-copy score and shift-comparison bounds. No actual
changed law or scale-uniform coefficient entropy budget is inferred.

The even cell averages preserve the exact scalar interval. Their
weighted row error integrates to zero on each paired cell for EVERY
hidden sample, so subtracting that sample's center value of A is
legitimate even when its row, phase and color are correlated. The
constant term c can be regarded as one extra Hilbert coordinate if a
literal single inner-product factorization is needed; the displayed
finite-rank-plus-constant representation is exact as written.

Posterior quotient differentiation gives uniform first and second
velocity derivative bounds at scale r=h^(1/sigma). The paired A has
size C min(1,|w|^2/r^2) and derivative C/r. Integrating the two tails
and the middle cell oscillation gives precisely h^(-1) times
a^(2-sigma), b^(-sigma), and ell a^(-sigma). The selected ell equals
a fixed constant times zeta^(2/(2-sigma)), so ell<a/10 for a sufficiently
small fixed prefactor. The ratio b/ell yields the stated feature count
exponent d[1/sigma+2/(2-sigma)], independent of h.

For the risk refinement, centering F before quotient differentiation
gives |Dm|^2<=C r^(-2)Var(F|o). The Hessian identity has the two
gradient-product terms (written compactly in the source); both are
controlled by the same variance bound, giving the stated second
derivative estimate. The shift comparison also holds for p and in
both directions, so it transports the integrated derivative norms
with only C_b. Cauchy--Schwarz then makes the small paired term LINEAR
in R, rather than sqrt(R): one factor is the color variance and the
other is the centered posterior Hessian variance.

The identity
E|F-m(o+w)|^2=R+int p|m(o+w)-m(o)|^2 is exact because the cross term
has conditional mean zero at o. Differentiating the unpaired increment
gives 2[F-m(o+w)]Dm(o+w). Its expected absolute value is at most
C_b R/r. Fixed cell segments stay inside a bounded multiple of the
b-ball, so integrating this derivative proves the middle-cell risk
term. Only absolute row bounds are used after that estimate; no
independence from the posterior has been assumed.

Freezing cells on a single dyadic h interval preserves their labels
and changes scale constants only by structural factors. Moving to a
different interval changes the raw-mark averages and therefore the
hidden labels. The source correctly retains the cost of a new
coefficient-potential boundary; a finite number of labels per interval
does not make an arbitrarily long sum of boundaries finite.

Finally W_h=min(h,|w|^2 h^(1-2/sigma)) is continuous through its moving
interface. Its first h derivative has no extra boundary delta term.
The positive large-mark derivative and negative small-mark derivative
have equal integrals, each |S^(d-1)|/(sigma h), hence total absolute
derivative 2|S^(d-1)|/(sigma h). This verifies the logarithmic
scale-motion debit. Weight normalization alone gives no sign after
inserting the mark-dependent posterior squared norm.

The lemma therefore pays the claimed SAME-prior operator error and
its color-risk refinement. Controlling the moving-feature boundaries,
or the equivalent signed mark-weight term, remains a separate
sharp-field obligation.
