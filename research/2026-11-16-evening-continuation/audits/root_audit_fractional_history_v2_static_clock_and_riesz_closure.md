# Audit: history provenance revision, first clock and Riesz closure

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen targets:

- FHR26 v2, `../notes/fourier_fractional_history_resolvent_and_single_mode_decay.md`,
  **5c45da62c6108f0ef9aba5a040f00ac82d5c19df**.
- FST26 v1, `../notes/fourier_first_clock_static_phase_timewise_decay.md`,
  **edb9153fd0014ce5ad07adbdbce46a678c7a5c36**.
- FHE26 v1, `../notes/fourier_riesz_energy_and_countable_full_law_closure.md`,
  **e75e629568e900b84f3a21cef611699948618f74**.

Verdict: **NO_GAP_FOUND in the mathematical rebinding of FHR v2,
FST2, and FHE2--4 with its actual-law countable-band passage**, at their
stated proper-class scope. I read the complete new proofs, compared the
FHR versions, and checked the exact FMP existence/uniqueness hypotheses.
FMP-A/B remains an inherited independently reviewed input; this review
does not purport to reconstruct its complete probability proof again.
These conclusions do not provide the missing unweighted spatial column
estimate or the unrestricted target. This is written mathematical review,
not formal verification.

## FHR provenance-only revision

The exact diff from preserved v1 (25e41ea8f0be6185da6a0e23cf4d4edb15ab789b)
changes the status and provenance paragraphs only. Every mathematical
hypothesis, formula and proof step in Sections 1--6 is unchanged. Thus
the full review ca0380dc4b2849c4355430df143126cb08e54f4e binds to v2 as
well. The new text correctly distinguishes its direct true-history
fractional seminorm from the already inherited, broader FMP14 mode-decay
consequence. No new coefficient regime is attributed to FHR2--3.

## Static first-clock parameter

The first full stable clock has the displayed density g_N, with scale
L=N^(-sigma/(1+sigma)); its integral is one by differentiation of the
survival function. The normalized mark channel is computed directly,
and subtracting its numerators and normalizers gives FST5. This avoids
an invalid inference of a conditional variation estimate from a joint
one. The scaled density has integrable derivative even at zero for
every sigma>0; the translation bound proves alpha D_alpha(g)<=C.

For a retained static history the exact frequency is
eta_j(a)=(a+d_j)(n+S)+Z-sum_r(a+d_r)e_r n_r=a n+A_j.
Thus its slope with respect to the FIRST true age is n, regardless of
the later routing. All later retained data and physical-mark gates are
independent of this parameter once a history is fixed. The already
audited FHR channel inequality applies with the corresponding affine
center, and the common near-one constant can cover both the first
normalized mark and subsequent full clock/mark channels. Choosing alpha
so rho(1+C alpha)<1 proves the asserted all-order seminorm bound.

The long-interval inclusion is first made on an actually surviving path.
With fewer than J retained interactions, at most J free intervals cover
the elapsed age t>=h, so one has length at least h/J. The initial one
has the exact survival bound FST9. For a later prefix, affine norm
equivalence gives integral_0^ell |eta+uH|^sigma du>=c ell |eta|^sigma.
Only after this event inclusion does the proof discard the true finite
horizon constraint. No norm estimate for that indicator is presumed.

Projection onto n supplies a single history-dependent root. FHR's
center-uniform Hardy inequality costs alpha N^(-alpha)ell^(-alpha/sigma)
times the history seminorm. The first-age scale contributes L^(-alpha),
leaving exactly N^(-alpha/(1+sigma)). The sum of prefix norms converges;
J comparable to log N pays both the retained-count tail and initial
long-wait term. This proves FST2 uniformly over every t>=h. Its static
class and timewise conclusion are distinct from FHR's outgoing-phase
time-averaged statement. Neither bound can be summed without the number
of spatial modes to infer an unweighted density norm.

## Energy and Hausdorff conclusion

The positive Gaussian representation of the Riesz kernel, followed by
Gaussian Fourier inversion and Tonelli, proves the energy identity for
finite positive measures without a density assumption. A shell of
radius N costs N^(beta-alpha) times a logarithmic power, exactly as
claimed. The torus Bessel kernel has the same near-diagonal singularity
by its heat-kernel integral, and the weighted lattice calculation agrees.

Finite beta-energy makes the beta-potential finite almost everywhere
relative to the measure. Restriction to its bounded sublevel sets gives
the stated upper beta-Frostman estimate, also for arbitrary centers by
doubling the radius. A countable sequence beta increasing to alpha and
a countable positive-time strip cover yield ONE full-measure time set
with lower Hausdorff dimension at least alpha. Endpoint energy is not
asserted. The stronger exponent for the time-averaged measure follows
from its separate L1 Fourier bound and belongs only to that mixture.

## Countable full-activity row and actual law

The disjoint even B_j define a Borel row with one active Fourier atom
per mark, hence an FMP1 subprobability Fourier kernel. FMP-A supplies
the unique conservative actual law with exactly this full row; existence
and uniqueness are not inferred from the approximation alone.

The sets E_m increase to the whole perturbation support up to the zero
mark. Their omitted WEIGHTED Levy mass tends to zero, since
min(|w|^2,1) is integrable. The global second-difference bound proves
FHE7, uniformly in time and state. The unweighted activity need not
converge. For a compact smooth test, the full generator is continuous
in state at each fixed physical time by weighted dominated convergence.
Uniform upper stable activity gives tightness. The generator passage
uses the same physical time and a.e. Skorokhod state convergence;
FMP uniqueness then identifies the complete limiting sequence.

Continuity of the position path gives each fixed-time spatial
characteristic-function limit. Fatou passes the uniform FHR inequalities
to that SAME original full law. Positive measures give the energy
conclusions, and signed initial data can be treated by finite variation.
The analogous exhaustion applies to the static class just reviewed;
its squared timewise mode bound pays the conditional final FHE paragraph.

