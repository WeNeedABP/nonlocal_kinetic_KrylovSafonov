# Independent audit of the direct capped common calendar law

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Source: `../notes/communication_direct_capped_common_calendar_law.md`,
exact Git blob **5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6**.
Verdict: **NO_GAP_FOUND in the declared finite-stage construction**.
This review is not formal verification and does not close the target.

## 1. Exact input and active/inactive algebra

I read the complete source. The complete capped pair and its global
pointwise extremal inequality D1 are explicit inputs from the separately
audited GCP35 source. This review checks the new selector, actual law,
and all subsequent ledgers conditional on that input.

At every source at least one f_i equals the global maximum H. Its paired
increments are all nonpositive and its interior-time material derivative
is zero. If the other field is active, the complete selector D3 gives
exactly a P_i-b N_i for that field. Its widened endpoints supply
(lambda-a)P_i+(b-Lambda)N_i. For the inactive maximum, every row in
[a,b] gives at least a N_i of negative drift. Thus the common reserve
delta=min(lambda-a,b-Lambda,a) in D4 is correct. The source and the
literal receiving phase are the same in every paired increment.

As usual, material derivatives here are invoked at interior calendar
times. At a left endpoint where a maximum first begins to decrease,
the one-sided time derivative may be negative rather than zero, which
only improves the upper source inequality. The terminal single time
has no occupation mass. No endpoint derivative equality is required
for the construction or its ledgers.

## 2. Annular approximation and optional source smoothing

The global fixed-stage Hessian and cap bounds give D5. Replacing the
formal row by a outside the controlled annulus loses only negative
paired action on an active field, exactly as stated; at an inactive
maximum the same lower reserve a remains valid. Thus the annular
error is uniformly bounded by the full omitted absolute curvature.

In D6 the inactive field's factor is one. An active negative increment
therefore receives b exactly. An active positive increment receives
more than a only while it is at most epsilon min(|w|^2,1). This proves
D7 on the complete fixed annulus. The control cutoffs never suppress
the constant stable background.

The source map is uniformly continuous uniformly in marks on the fixed
annulus: its denominator is bounded below there, and all field values
and their receiving translations lie in a fixed enlarged compact, with
constant values outside it. Freezing time endpoints before convolution
preserves uniform convergence on the original strip. Positive source
convolution retains the bounds and increment evenness, and leaves the
row equal to a outside the annulus. The finite annular mass and bounded
receiving increments justify D8, proving D9 with the displayed error.

## 3. The actual conservative law

The source-independent a-stable process plus independent finite-rate
annular proposals has the stated complete generator. Acceptance uses
the predictable pre-jump state. Recursion through finitely many proposals
is pathwise, works also for the unsmoothed Borel control, and contains
no dependence on the initial color. The entire accepted kernel is even;
its symmetric-truncation drift is zero. Position remains continuous
with X'=V and physical calendar speed one throughout.

The law is conservative. Neither a height guard nor a phase cutoff is
part of its dynamics. The annulus bounds only the state-dependent excess
coefficient, not the actual small or large mark ranges.

## 4. All source, terminal, and exponential terms

The cap functions are globally bounded and constant outside a compact
phase set, with the necessary fixed-stage derivatives bounded. Full-tail
Dynkin and optional stopping therefore give D11 at every bounded actual
stop with the true receiver value. Its nonnegative terminal height
allows the curvature estimate. Since (Af_i)_+<=C_e, signed Dynkin gives
the exact negative-action and absolute-action estimates D12. The bound
|L_q f_i|<=b(P_i+N_i) then yields D13.

For G_i=exp(-s f_i), the convex jump remainder B_i has the correct
positive sign. Its integrated upper bound follows from

    E int B_i = E G_i(T)-E G_i(0)+s E int G_i A f_i
       <=1-E exp(-s f_i(0))+s C_e T
       <=s E f_i(0)+s C_e T.

This checks D14 without requiring an upper bound on the negative height
drift. The pointwise exponential inequality gives Gamma_q(G_i)<=4B_i.
The paired chain remainder gives
P_G+N_G<=s(P_f+N_f)+B_i/a, and |YG_i|<=s|Yf_i|.
All these comparisons keep every actual receiver. A bounded original
row is dominated by (Lambda/a)q only when applied to nonnegative
receiving integrands, as used in the candidate.

The O(s) conclusion is on a law whose OWN initial cap height is
structurally bounded (and o(1) in the native own-anchor limit). D11--14
retain E f_i(0) explicitly; they do not give an O(s) estimate for a
wrong-color height initially equal to H. The candidate's native
sentence explicitly uses own birth and is valid in that scope.

The maximal estimate D15 uses the first genuine crossing, including a
jump's full receiver and any overshoot. Continuing the conservative
law after that proof stop does not change the estimate.

## 5. Application and exact remaining gate

All structural source/ellipticity constants are independent of the
chosen annulus and smoothing modulus. Those implementation parameters
are selected only after the fixed native classical stage; their proposal
rate need not be uniform. No limiting rough process is asserted or
needed for D11--15.

Because the constructed law is a common Markov law, color restriction
and bounded calendar hazards retain the same phase row. IBC35 permits
even different projected rows, so its use is safe. The candidate retains
the singular terminal entropy clock and does not replace approximate
native classification by a zero fine face or a residence-time bound.

DCC35 therefore removes the auxiliary-clock and averaged-source issues
for this capped pair, while leaving a genuine native communication or
fine-face obligation. No broader theorem follows from this audit.
