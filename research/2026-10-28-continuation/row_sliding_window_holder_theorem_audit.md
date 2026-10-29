# Independent dependency and quantifier audit of the row-window theorem

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_sliding_window_holder_theorem.md`, blob
`9b9bbf3c8db64aa5099f63b8de36b37dce48b4f7`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction
of the complete RSH assembly. The reviewer separately audited TBI, ROR,
RWC and RGL, read the complete STF/STE/DSC/NPC and LSP notes, and inspected
MRP3--MRP6. The four associated audit files record their precise scopes and
versions. No formal proof assistant was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The added row-budget theorem and its
new original-law, compactness, label-exclusion and quantifier interfaces.
Imported analytic reductions retain their own assumptions and review
obligations. In particular, this is not a fresh reconstruction of all
internal NLB/ZEP/FVO/TVA arguments or EAD's entire FRA/HFA/THF chain and
external logarithmic-score source. The RGL audit expressly takes EAD's
actual-law entropy theorem as its analytic premise. The present verdict
must be read with that dependency scope, not as formal certification of
every upstream result.

**VERDICT: NO_GAP_FOUND**, for the assembled implication from the stated
inherited results and newly audited auxiliary statements.

The result concerns a proper class with one deterministic baseline and an
additional rowwise logarithmic square constraint. It does not resolve the
unrestricted target in `launch_message.txt`.

## The exact quantifier reconstruction

Fix `d,s,lambda,Lambda,B` first. For each `L>0`, let `C_L(B)` include all
admissible coefficients and all deterministic baselines satisfying the
stated row constraint, together with all classical solutions and bounded
sources in the fixed target domain. Uniformity is over this entire class.
The desired assertion has the form

    exists L>0, exists gamma in (0,1), exists C<infinity,
       for every datum in C_L(B), the target estimate holds.

Its negation gives, for **every** finite `L`, failure of **every** positive
exponent with **every** finite constant. Thus one may select any sequence
`L_n->infinity`, choose `alpha_n->0` below `beta/8`, and apply STF separately
inside each failed class. If that class had a uniform same-time estimate
of exponent `alpha_n`, STF2's temporal bridge would give a positive
Euclidean estimate; therefore the same-time estimate also fails.

For each outer index `n`, STF uses an inner classical failure sequence in
the fixed class `C_(L_n)(B)`. ROR realizes its sharp limiting profile and
retains the fixed window `L_n`, using its own inner subsequence. No uniform
inner convergence rate over the outer index is needed. One then selects
one realized law for each outer index and applies RWC to those laws. These
two limits do not interchange an uncontrolled window length.

All constants in the sharp modulus, compact initial receiver law, stable
moments and near-binary estimates are structural and uniform in the outer
index. The row-window length is not used to prove those estimates. The
new global row budget only appears after RWC. Consequently the contradiction
really yields some finite `L_*`, positive exponent and finite uniform
constant depending only on the fixed parameters, including `B`. It yields
no numerical value of that length or exponent.

## Exact interfaces in the chain

1. **Original coefficients are retained.** STF's translations and dilations
   preserve the row condition after replacing the baseline by `a(rw)`.
   ROR constructs the actual laws from these original rescaled classical
   equations. The smallest jumps are replaced by the same deterministic
   baseline, decreasing every row square integral. Fixed-cutoff endpoint
   densities pay only the almost-everywhere source/base exceptions. Tail
   errors, stopping and actual overshoots are controlled in the ROR audit.

2. **Initial purity is a statement about the profile.** DSC3 gives the
   common compact receiving law and `O(alpha_n)` tag deficit from the
   unrestricted sharp profile's viscosity inequalities. Its auxiliary
   unrestricted approximation is used only to prove that intrinsic
   inequality. The actual law uses ROR, not DSC4 or unrestricted MRP/TVA.
   Thus no claim that an unrestricted selector preserves the row constraint
   is inserted at this interface.

3. **All LSP inputs hold.** ROR realizes `u_n(-t,Z_t)` as a true tagged
   square-integrable martingale. Clipping gives a deterministic continuous
   field with the required sharp same-time modulus, continuous predictable
   BV source and `O(alpha_n)` mean deficit. The compact two-fibre initial
   mixture has tag masses exactly `1/2` and a uniform beta moment. Stable
   characteristics and all moment constants are uniform.

4. **The same limit retains both properties.** LSP removes one fixed finite
   testing channel. Subtract its multiplier `j(w)` from both the control
   and the deterministic baseline; the square difference is unchanged,
   and the lower ellipticity remains at least `lambda/2`. The bounded
   no-selected-jump likelihood preserves the initial law and tightness.
   Retaining the extra compact baseline variable in LSP's tagged
   path/relaxed-control extraction causes no loss of its argument. Its
   positive-noise risk is continuous under this path convergence, so its
   zero-noise visible label is obtained along the same subsequence to
   which RWC applies. RWC's closed-sublevel and barycenter argument gives
   the global budget `B` on that actual limit.

5. **The final contradiction is qualitative.** RGL applies with
   `lambda/2,Lambda,D=B`. Conditional on EAD, it gives scale- and
   restart-uniform spacetime occupation integrability. Density-point
   confinement and open-box communication then force positive occupation
   of each positive-volume spacetime set from either tag branch. The
   carrier of one branch has positive volume by occupation absolute
   continuity, contradicting zero occupation by the other. No endpoint
   positivity or Markov uniqueness is used. No quantitative lower bound
   uniform over the communicated measurable sets is required.

## Hypotheses and scope that must remain visible

The baseline is deterministic and independent of every physical base
variable. It may vary across coefficients and across the contradiction
sequence. The budget `B` is fixed before choosing the sufficient length.
The theorem does not admit an arbitrary history-dependent baseline.
It retains the stated local `C1` time/position and `C2` velocity classical
convention and bounded measurable receiving velocities.

The unrestricted pointwise bound only gives a row-window estimate
proportional to `L`. Substituting
`B=(Lambda-lambda)^2 |S^(d-1)| L_*` after invoking a theorem in which
`L_*` itself depends on `B` would be circular. No estimate on this
dependence is provided, so the unrestricted target remains open.

At a common fixed window length and budget, a deterministic pointwise
envelope bound implies the rowwise bound. The old SLW theorem and the
new theorem need not have the same existential sufficient length. The
reviewed RSH6 now states this distinction explicitly.

## Issues and repairs

No material gap was found in the assembled implication within the above
dependency scope. Two clarifications requested during review are present
in the reviewed files: ROR explicitly pulls back the coefficient under
elapsed-time reversal, and RSH6 limits its envelope-class inclusion to
the same length and budget. Neither changes the mathematical construction.

The completed audits are written mathematical checks, not a formal
certificate. Later changes to any imported theorem, especially EAD,
must be propagated to this verdict rather than treating the row-window
conclusion as independent of that theorem.
