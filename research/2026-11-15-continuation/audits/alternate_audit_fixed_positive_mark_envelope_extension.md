# Independent extension check of MTE v1

Date: 2026-11-15 UTC. Checker: `/root/independent_route`.

**Binding.**
`notes/lag_fixed_positive_mark_envelopes_allow_arbitrary_time_coefficients.md`,
Git blob `9fabdc59f96d7ca4a7ddca780af55255cd94c800` (MTE v1).

**Verdict: CHECKED / NO GAP FOUND in the stated extension.** I did not
derive MTE's time-dependent coefficient/envelope extension. I am a
coauthor of its inherited WPI input, however, so this is an independent
check of the extension and its interface, not a new independent audit
of WPI. WPI has the separate fresh spatial-worker audit
`f12d96b5b8c2bfdd863e2387b691e5891c1d4251`.

## 1. Actual row and finite-activity existence

The assumptions sum_j gamma_j<=1, |a_j|<=gamma_j and evenness in w
give a real, original-increment-even row in
[a_0-epsilon_*,a_0+epsilon_*]. The finite common physical support
has finite stable intensity, so this is a bounded finite-rate
perturbation of the complete stable baseline. Arbitrary measurable
time and mark dependence does not alter that construction.

The time-ordered expansion can be justified directly by interlacing.
Equivalently, time-simple approximations of the finite family a_j in
L1(time times the finite physical support) converge in the integrated
bounded perturbation norm. Taking time averages preserves the envelope,
evenness and real-part structure. No time derivative, uniform time
variation estimate, or phase-density assumption is required.

## 2. Exact Fourier majorant

I checked the two signed phases of the real-part decomposition. Their
coefficients are a_j and its complex conjugate, with factor 1/2.
Original increment evenness removes the odd sine contribution, and
their output-frequency symbols have absolute value bounded by

    A_j(eta)=integral gamma_j(w)[1-cos(eta.w)]nu_sigma(dw).

These positive symbols sum to at most |eta|^sigma. The fixed centers
retain exactly the DWG affine frequencies

    eta_l(u)=u(k+S_l)+Z_l-tS_l.

Only the scalar coefficient at physical time t-a_l changes. Thus
taking absolute values gives precisely MTE9, with the complete same
holding action. There is no exchange of input and output symbols,
no differentiation of a_j, and no deletion of a physical tail.

The row-mass bound W_K<=a_0^(-K) therefore survives, and the amplitude
series is uniformly absolutely convergent at epsilon_*<a_0. It remains
the expansion of the same actual finite-perturbation law.

## 3. Overlapping deterministic envelopes

Given a physical mark w, choosing j with probability gamma_j(w), killing
the auxiliary word with the remaining probability, and choosing a fair
sign realizes the positive symbols A_j/2 exactly. The labels do not
need disjoint physical supports. The sum condition is the precise
subprobability condition; no sum of separate time suprema is introduced.

Under WPI's recorded reference, this routing depends on the sampled
physical mark and the fixed envelope only. It is independent of the
latent external time inside the recorded Whitney cell. Recording its
label and sign therefore leaves that reference time uniform. The
retained true horizon still changes the interval only by intersection
with (new_age,infinity). Both the negative-width potential and the
true/reference likelihood calculation remain exactly those of WPI.

This argument routes the POSITIVE MAJORANT. It does not assert that
the actual complex time-dependent coefficient a_j is a probability,
nor silently put it into a time-independent reference selection rule.
Killing an expansion word is also correctly separated from killing
an actual physical trajectory.

## 4. Conclusions and exclusions

The long-interval extraction, suffix row bound, one-frequency
localization and all-order geometric reserve apply to MTE9 unchanged.
Consequently MTE4--5 have the stated constants, independent of the
template count, support activity and coefficient oscillations. The
rescaling formula preserves the deterministic envelope sum and finite
support intensity; the restart phase is a unit complex multiplier.

The explicit exclusions are essential and are retained:

- A merely timewise bound sum_j|a_j(r,w)|<=1 is insufficient for this
  proof if no fixed envelopes with sum at most one exist.
- Changing phase centers can destroy the affine external-time geometry.
- Infinite activity or an infinite template library needs a separate
  actual-law passage.
- The conclusion is single-frequency and small-ball power control,
  not spatial density, colored overlap or the unrestricted target.

The extension is therefore valid in its stated proper-class scope.

Exact inherited versions checked: WPI
`2973016110a34394105d2222f94bbc72d4601e3b`, DWG
`b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`, QFR
`ab4f2535159c194c7d61fa66488c0eb59b669efc`.
