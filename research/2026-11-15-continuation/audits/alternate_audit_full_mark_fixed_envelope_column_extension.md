# Audit: full-mark fixed-envelope extension of the common spatial column bounds

Date: 2026-11-15 UTC.
Reviewer: /root/independent_route.
Reviewed CFE v1:
notes/lag_full_mark_fixed_envelope_rows_inherit_small_contrast_spatial_columns.md,
blob 507aa2ee372ac5c58b9d1588c354b09478fbb8e7.

Verdict: **CHECKED / NO_GAP_FOUND in the stated fixed-envelope finite-library scope.**

## Review scope and provenance

I coauthored CFR and authored AFC, and previously audited MTE. Accordingly
this is a fresh check of CFE's new combination/routing/actual-law passage,
not a fresh independent audit of my own CFR/AFC proof. CFE keeps those
inherited inputs and their exact hashes explicit. I read the complete
CFE version, and reopened its full exact text through the GitHub blob.

## Checks

1. For a finite physical perturbation, the complex signed coefficient
at the outgoing velocity frequency is bounded by A_j(eta)/2, where
A_j integrates the fixed nonnegative envelope gamma_j against the
complete 1-cos mark factor. The sum of those envelopes is at most
the complete stable symbol. Label routing gamma_j(w), with leftover
killing probability and a fair sign, is therefore a subprobability
kernel. Overlap of labels introduces no multiplicity factor.

2. The arbitrary physical-time amplitudes are bounded BEFORE the
positive-clock construction. The resulting routing and fixed phase
updates are independent of the latent joint (k,t) input conditional
on the recorded physical mark. Consequently CFR's convex posterior
and true-horizon halfspace remain literal. This would fail for a
mere timewise envelope or an unrecorded moving phase center; CFE
explicitly excludes those substitutions.

3. If an envelope is nonzero outside the finite physical support of
the actual amplitudes, its majorant remains legitimate because its
1-cos symbol is finite. Equivalently one can restrict gamma_j to
that support in the finite step. For the cutoff q_delta, taking
gamma_(j,delta)=1_(|w|>delta)gamma_j gives exactly the finite-activity
instance, with all the same structural constants.

4. A finite list of fixed centers gives the global state-Lipschitz
bound CFE6 uniformly on a finite time strip. No time or mark
derivative is used. The q_delta in CFE5 is EXACTLY MTS's original
cutoff row; it restores the stable baseline below delta rather
than removing small jumps. Its structural bounds, evenness and
state-Lipschitz constant agree with the required interface.

5. MTS fixed-frequency actual-law convergence can be integrated
against any signed initial finite measure using its total variation.
Fatou passes each dyadic block separately. There is no summation
of the frequency-growing coupling error. The final bounds retain
the cutoff-independent constants, so the individual finite-library
Lipschitz constant disappears from the conclusion.

6. Both the L1 absolute-Fourier and L2 block estimates survive this
passage. Thus CFR's density identification and AFC's exact time
interpolation apply without further regularity of the initial law
or of the coefficients in time/mark. Essential-time scope is
preserved; no instantaneous bound, lower density, or overlap is
asserted by CFE itself.

The extension is therefore supported. It does not treat arbitrary
time-dependent centers, a merely timewise Fourier-amplitude budget,
an infinite library without its own limit argument, or the full
measurable-kernel target.

This audit was created directly as a new GitHub blob after executor
access became unavailable.
