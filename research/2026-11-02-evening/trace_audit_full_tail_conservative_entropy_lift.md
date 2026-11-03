# Independent audit of the full-tail conservative entropy lift

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Source: `root_full_tail_conservative_entropy_lift.md` (FRC),
frozen blob `f4c49150c1bf1fc194388b05cb0734cc6911ab0a`.
Result: **NO_GAP_FOUND** in FRC1--6 in the stated scalar, sigma>1
actual-law scope. The existence or whole-graph properties of a law
for the unrestricted target are not supplied by this theorem.

## 1. The local second moment and raw convexity

For a bounded primitive F of a nonnegative compact spatial test,
the product rule for V F(X) has only the displayed martingale term
and the nonnegative streaming term `V² F'(X)dt`. Localizing both the
martingale and its transform gives zero expected stochastic integral.
The endpoint is dominated by `||F||_infinity sup|V|`, which is
integrable by the actual-law assumption. Fatou first pays the
streaming term, and monotone convergence then gives the exact
expected identity. Its bound extends from smooth nonnegative tests
to the asserted time-collapsed spatial measure bound by the usual
positive-measure approximation. No global second moment is assumed.

For the smoothed spatial hinge, differentiate its first time
derivative `-E[V F_e(x-X)]` by this same product identity. This
gives positive `H_tt=P`, with the other derivatives `H_tx=-j` and
`H_xx=rho`. It fixes the spatially constant integration term directly;
one has not integrated a conservation law from minus infinity with
an uncontrolled P-flux. The resulting positive Hessian and bounded
first-moment gradient give the global convex resolvent.

Free endpoint extensions preserve the same first-moment and local
streaming identities. Their possible focusing outside the actual
slab is explicitly allowed. The source therefore does not require
global C1 regularity of that extension; its continuous forward chart
is identified only on the actual nonatomic slab, as in the already
audited RCC construction.

## 2. Exact full-tail threshold bound

For the scalar positive-part hinge,

    delta² eta_a(v;w)=(|w|-|a-v|)_+.

The factor one half in the even generator cancels the two symmetric
halves of the increment integral. Thus its stable majorant is
exactly `Lambda |a-v|^(1-sigma)/[sigma(sigma-1)]` away from a=v.
The singularity is locally integrable in a, and the integral over
[-L,L] is largest when v=0. This yields precisely the coefficient
in FRC13. Integrating over all thresholds would diverge and is
neither asserted nor used.

The threshold-integrated current test
`f(v)=integral psi'(a)(a-v)_+ da` is bounded, smooth, and has compactly
supported derivatives. If the original weak phase equation is first
given only for compact velocity tests, insert a smooth velocity cutoff
in f and then let it recede. The cutoff family has uniform bounded
sup norm and second derivative, so its even generator is dominated
by an integrable multiple of `min(|w|²,1) K`. The transport part is
paid by the finite global first velocity moment, and the signed
phase source by its finite mass. Dominated convergence therefore
gives the bounded-test identity used in FRC14. The pointwise hinge
infinity at a=v creates no omitted term.

## 3. Local chart compactness and compact entropy products

Compact common base mollification makes every local moment finite
and preserves the positive moment matrix. The smooth chart is
globally invertible: its derivative is at least Id and its gradient
correction is globally bounded. Zero observed phase density is
harmless, because Id remains in the Jacobian.

RCC's compact-entropy pair estimates depend only on compact eta and
the positive moment matrix, not on a velocity support bound. Its
symmetric threshold-integrated horizontal estimate therefore remains
valid. FRC13 supplies the needed full-tail vertical bound on the
same compact threshold strip. Its pushed base variation is dominated
by `C rho/J`; this domination passes to any identified limiting active
chart density. Finite signed source and true time faces pay the full
normal boundary.

Consequently the inverse-resolvent physical pushback, compact-entropy
Lipschitz bound, and whole-current product rule from RCC apply with
these local estimates. The proof preserves the original large marks
and the vertical sign. It does not factor unrelated weak pressure
and potential limits, or claim that the vertical derivative has
separately finite variation.

## 4. Full-tail source tilts and exact scope limits

For `1<p<sigma`, the usual full upper-row maximal tail gives finite
conditional p-th supremum moments. A finite annular source has
bounded marks. LMT/PCT's source-by-source conditioning and predictable
compensation therefore pay the corresponding tilted p moments,
including the incoming velocity; no global second moment is needed.
Equivalently their chronological realizations retain the original
noise and one distinguished bounded jump, together with the stated
initial-age branch when present. Evenness keeps the actual velocity
a true martingale. A divergent conditional terminal hazard causes
no extra jump count: the distinguished event occurs only once.

Their original-K signed phase source still has compact-entropy
time-density bound `C_eta(1+c)`, so it fits FRC3 at each fixed h.
The original non-atomicity, and any separately supplied ordinary
whole-graph premise, transfer by the actual path-law absolute
continuity. This is a conditional application, not a new selection
theorem for the main problem.

The final limitation is necessary and correctly stated: the
time-collapsed local P estimate does not on its own pay a uniform
`integral beta P` when beta is of size 1/h on a shrinking slab.
Thus the full-tail raw lift does not automatically inherit HST's
h-uniform H1 compactness. The sigma<=1 first-moment/hinge issue and
the source-tag/current identification remain separate obligations.
