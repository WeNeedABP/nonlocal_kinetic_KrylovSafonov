# Scoped independent reconstruction of exponential source-history weighting

CANDIDATE_VERSION: `../notes/cohort_exponential_source_history_ledger.md`, Git blob `1900d6fc5a15c311f17a3e63d588c96c8c39c9b5`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root` independently read the complete candidate and reconstructed the source-count product generator, change of probability measure, stopped endpoint conversion, genealogy count and age integrations. The author is the separate worker `/root/cohort_communication`. This is a written mathematical review, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: ESH1--14 under the inherited literal OEG/QOC construction, its nonnegative corrected own deficit, true validity exit, finite even source split, and stated native parameter order. OEG's applicable source and weak Dynkin statements and QOC's conditional/birth/age calculations were inspected. This review does not re-prove the entire native failure-sequence construction or certify a Hölder solution. No communication, young-age uniform relative-density, unobserved carrier or exponential-height claim is checked because the candidate makes none.

VERDICT: NO_GAP_FOUND in the stated auxiliary theorem.

## Most fragile step reconstructed: the compensator and source cross term

Write `qtheta=exp(theta)`, `z=qtheta-1`, and let `n` be the count before a source jump. For `F(t,phase,n)=exp(theta n-z kappa t) U(t,phase)`, its source generator minus the unweighted source part is

    exp(theta n-z kappa t)
       z kappa int g(w) U(t,x,v+w) dw.

The explicit time derivative contributes `-z kappa F`. Their sum is exactly

    exp(theta n-z kappa t)
       z kappa int g(w)[U(t,x,v+w)-U(t,x,v)]dw.

Thus the operator acting on U becomes `L+z kappa L_g`, with no residual positive multiple of U. Evenness gives

    L_g U <= (C_g/2) W+C alpha q.

The condition `z kappa C_g<=c0` therefore leaves at least `c0/2` of the original curvature coefficient. This verifies ESH7--8 and the factor in ESH5. It is essential that the source channel is a genuine constant-rate channel of actual jumps, and that its original source term was already part of L.

## Probability and weak-generator interfaces

The Poisson exponential is a true martingale on every finite horizon. Tilting increases only the independent finite source rate and retains its mark law. The remaining independent driving objects keep their laws; their state-dependent acceptance functions respond to the new past. Accordingly the tilted process is the literal process with the displayed new row, not a post hoc shift of an original endpoint.

If the split source has marks within the additive core, the residual inner driver and the added finite channel remain translation invariant in the phase variable. Commutation with the phase mollifier survives. The residual stable lower component and finite potential outer clocks still give positive-age phase densities. Thus the same linear weak-Dynkin argument used in OEG applies at fixed preceding parameters; no nonlinear Pucci-mollification assertion is needed.

Optional sampling identifies the likelihood at `t wedge zeta` for the stopped endpoint. For the time occupation, conditional expectation of the terminal likelihood gives its value at the integration time. The true exit jump is counted; U is globally nonnegative there. Dropping that endpoint is consequently legitimate.

The increased finite compact-mark channel preserves stable upper bounds with fixed enlarged constants. Its polynomial Lyapunov estimate pays the q part of the drift. The `b,r` dependence stays in `alpha(1+b r^(2-sigma))` and the pre-existing native diagonal. Count/phase stopping, positivity and the tilted Lyapunov estimate justify the unbounded weight.

## Genealogies and recent cohorts

The exact inequality `binomial(N,m) z^m <= (1+z)^N` pays fixed-depth chronological choices with the stated `z^(-m)` constant. This is a count of choices from genuine source events, not insertion of independent artificial jumps.

For ESH12, replace the bounded causal post-mark factor by its upper bound and drop postbirth validity only after using U>=0. The ancestral exponential is pre-mark predictable, so ordinary source compensation is legal. Its receiving average is bounded by U, full absolute curvature and the polynomial corrector, all paid by ESH9.

After birth, QOC's original-law conditional Dynkin formula is multiplied by a nonnegative variable measurable at that birth. Truncation handles its unbounded ancestral weight. Integrating any probability age law uses mass one and its first moment for ESH13. For ESH14, exponential ages retain the nonnegative damping term and the birth contribution divided by h; uniform ages use the integrated conditional estimate divided by h. No damping formula for an arbitrary age density has been claimed.

## Remaining mathematical obligations

This result extends the family of *field-weighted* actual source populations with paid deficit and curvature. It does not control the density of an arbitrarily young cohort relative to the old phase law uniformly in age. It also does not identify a spatial decoder with an affine relation in physical velocity. A proof of spatial communication or a justified unobserved carrier trace remains necessary.
