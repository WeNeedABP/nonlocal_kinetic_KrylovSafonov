# Root review — LFR36 logarithmic receiving-height reservoir

21 November 2026. Candidate: notes/particle_log_debit_fresh_receiver_reservoir.md,
Git blob 98452088618a025e8a070ea0b5568c8dba24ccfa.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root written reconstruction. The root proposed
the global sending rate and joint Jensen refinement in Sections 3 and 5, so this
is a coauthor/self-review for those inputs, not an independent audit of the
entire theorem. The principal logarithmic-debit derivation is by height_particles.
This is not formal verification. A separate independent audit may supplement it.

SCOPE_CHECKED_AND_NOT_CHECKED: Conditional on the actual HSP/DHR parent law,
its stated local supermartingale/characteristic hypotheses, genuine source
legality and all-time native lower trace. All L1--L21 calculations were checked.
Neither the original target nor HSP's underlying construction is re-proved here.

VERDICT: NO_GAP_FOUND in this explicitly conditional auxiliary scope.

## Exact checks

The local Doob--Meyer form H=M+At-C has C increasing. The full semimartingale
formula for log(1+H) has the continuous square, C integral and every jump
remainder D_log=r-1-log r on the favorable side. It includes physical and
height-only jumps, irrespective of how HSP's original singular control was
represented. Localization, nonnegative terminal logarithm and Fatou give L6.
Countable initial-height bands preserve original masses; a log moment is never
silently promoted to a first height moment.

For u in the fixed receiver compact, |u-v|<=C_U<v> gives the claimed global
subkernel c0<v>^(-d-sigma)rho(u). The acceptance factor vanishes sufficiently
at small physical marks that its total retained rate is finite. Since all
new uniforms are independent and only the sending height occurs in the rate,
the complete receiving velocity marginal is exactly rho; future paths are
unchanged. The marked joint height need not be independent of u.

The elementary inequality r<=2(D_log+1) follows from r-2 log r>=0. Multiplying
it by the first acceptance factor p0<=1 and summing yields an actual receiving
first-moment bound. The D_log contribution is charged once to the full height
jump reservoir; the constant contribution is exactly the finite-rate integral
of j(V). This establishes L13 and its first-event corollary, including when
the unmarked parent has infinite first height moment.

For W=log<v>, the Hessian is uniformly bounded and the symmetric small-mark
integral is finite. The large-mark difference is at most C+log(1+|w|) in
absolute value, uniformly in v; its stable tail integral is finite for every
sigma>0. Thus L15 uses only the declared logarithmic velocity moment. Joint
Jensen applies to log(1+H)+m W without an independence assumption. Conditional
on the first selected event, the expected additional number is bounded by
c0 delta. Hence E N <=(1+c0 delta)P(N>=1), which justifies the positive first
birth bound without claiming a Poisson law for its adapted rate.

The descendant formulas use tau_bar on the no-birth event and retain the
conditional stopping-age drift correctly. The genuine first selected height
has finite expectation, so the subsequent optional and maximal estimates
are available with its original cohort mass.

## Limitations retained

The receiver moment is for the actual auxiliary H and, by the explicit lower
trace, the native own height. It is not a prelimit receiving-moment uniform-
integrability assertion. A stopped/killed physical law loses live source time;
L16--L18 require the complete legal strip or an explicit correction for that
loss. Repeated births use one global logarithmic debit. Overlapping descendant
occupations cannot be added with unit multiplicity. No exact-position trace,
positive-age product law, density or spatial overlap is asserted.

