# Audit of finite-cutoff scalarization and its two different limits

Date: 2026-10-30. Reviewer: /root.
Sources read in full: FAS, coupling_finite_annulus_scalarization_rate_gate.md,
0235351bbb0dbf7114c29642635ade30c0b118bc; SCO,
binary_scalar_cutoff_limit_obstruction.md,
f8547cb5ce72a8c5c2420097b59774dceb765d32; OLU,
binary_original_law_spatial_tag_upgrade.md,
dff516979027fa63cb85d0d789f7e5fd17514f06.
TSC and its independent audit retain their exact hashes listed in FAS.

Verdict: NO_GAP_FOUND at the stated conditional sharp-family scope.
These are reductions and a failed uniformity gate, not a target resolution.

## Finite-cutoff law and exact field drift

The affected stable mass above delta is finite, O(delta^-sigma).
The bounded positive likelihood ratio gives a true positive finite-rate
martingale and an L2 bound exp(C delta^-sigma), preserving the initial
tagged law. Evenness cancels the velocity truncation drift.

The field's changed drift pairs w and -w. Its total variation is
bounded by the SAME pathwise TSC absolute-curvature clock A, not by a
claim about the action on arbitrary forward tests. Cauchy--Schwarz
with E_Q A^2=O(alpha) pays E_P A by
C sqrt(alpha) exp(C delta^-sigma). The unchanged stable upper bounds
and deterministic sharp range pay the new-law maximal overshoot.
The integrable total field variation and range justify the class-D
martingale passage after localization. Hence the displayed near-bit
error is valid.

On a slowly vanishing cutoff, fixed smooth phase tests have a uniform
scalar generator error O(delta^(2-sigma)); tagged controlled compactness
therefore identifies a scalar weak limit. It does not by itself
identify the tag as a function of the limiting position.

## The rate obstruction is exact, not an impossibility theorem

OLU chooses classifier levels of size alpha s to turn the original
sharp modulus into separation at a FIXED Gaussian scale exp(-s).
An extra expected source variation eta costs at most n eta in the
capped receiver identity, and then costs eta/(alpha s) in classification.
The current square-root-alpha source transfer does not pay this ratio.

Replacing alpha by the larger error would require a stronger spatial
modulus at distances below one. It does not follow from the original
exponent-alpha field. Letting the observation scale move before taking
a weak limit is also not OLU's fixed-scale continuity argument.

The note establishes a missing bound, not a lower bound on the true
source cost. A sharper transfer or a new communication estimate remains
mathematically possible.

## Fixed delta has a valid stronger consequence

For EACH FIXED delta, apply the finite likelihood directly to OLU's
actual Q classifier rather than recomputing it from the degraded source.
TSC's O(alpha) source changes the fixed-cap optional-sampling estimate
by O(n alpha), so it retains OLU's structural Q classification rate eta_s.

Adjoin independent uniform observation time and Gaussian noise. The
density remains Z_T. For the error indicator E of that same classifier,

    P(E) <= ||Z_T||_(L2(Q)) sqrt(Q(E))
         <= C_delta sqrt(eta_s).

The bound is uniform in alpha at fixed delta. The optimal P risk is
no larger. First take the tagged alpha limit at each fixed Gaussian
radius; OLU's convolution continuity passes that risk. Then s tends
to infinity and recovers a nontrivial spatial label.

The control constraint k=c_* on |w|>delta is weak-star closed in the
finite weighted mark space: test its difference against L1 functions
supported there. Thus the limiting actual law really retains scalar
large marks and arbitrary bounded even small marks.

The constants C_delta diverge when delta decreases to zero. No
cutoff-uniform risk estimate has been obtained; the second limit does
not inherit the spatial label from the present argument. An exclusion
theorem for one fixed-cutoff class, or an adequately uniform
communication estimate, is a precisely stated sufficient next step.
A classical regularity theorem for that class would still address the
original small-mark difficulty, since replacing large marks only adds
a bounded source. No shortcut around that difficulty is claimed.

