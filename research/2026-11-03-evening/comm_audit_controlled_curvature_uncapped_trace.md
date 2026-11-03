# Independent audit of the uncapped trace on TSC's own controlled law

Date: 2026-11-03. Auditor: `/root/communication2`.
Candidate: `defect_controlled_curvature_uncapped_spatial_trace.md`,
frozen `1efa64a567829cba3b575c59c958dcdd58a5fbd6` (UCT).

Verdict: **NO_GAP_FOUND** in UCT6--13 under its stated controlled-law
premises. This is a mathematical reconstruction, not formal
verification. The result is on Q, with Q's population and row, and
does not transfer a curvature or trace bound back to the original P.

## 1. The paired linear calculation is valid for both labels

For `e_I=1-2I`, the raw deficit `Y=I+e_I U` has clipped deficit
`clip_[0,1]Y=|clip_[0,1]U-I|`. At every genuine receiver this clipped
deficit is at most its raw deficit plus `dist(U,[0,1])`. Integrate
that inequality against the finite even J. Pairing w and -w gives
exactly the centered response with coefficient `e_I/2`; the untouched
source contributes `q_J Y`. Bounding `Y<=d+o` and then taking the
absolute centered response proves the two lines of UCT6.

This uses the UNCLIPPED U in the centered curvature. Substituting the
clipped field there without a new argument would be invalid, but UCT
does not do that. It never replaces a receiving value by a source-row
value at another velocity. The finite receiver integral is well
defined from the global sub-sigma growth of U.

The factor `J(w)<=j_0 |w|^(-d-sigma)` pays its centered term by TSC's
own full absolute-curvature budget. No raw first-difference integral
at the singular origin, count process, or likelihood estimate enters
this step.

## 2. Every overshoot remains paid on Q

The complete TSC and AHB notes were read directly, at frozen hashes
`1e1aabb824239c92006303a1ae982093520012d7` and
`1f03dfed40ed048469ae409ca9921d6bc36be82c`, respectively. Their
actual controlled law retains the SAME deterministic field and
initial tagged law, has the fixed interval
`[lambda/2,Lambda+lambda/2]`, and supplies the own-law absolute
curvature, wrong-color and phase-moment bounds used here.

The deterministic global overshoot envelope is also valid at the
literal velocity receiver. The elementary product inequality for
`2+|z+(0,w)|`, followed by
`(1+log r)r^alpha<=C_beta r^(beta/2)` for `alpha<=beta/8`, bounds
that receiver overshoot by

    C alpha (2+|Z_t|)^(beta/2)(1+|w|)^(beta/2).

Both factors are integrable under Q and J: Q has its proved beta
phase moment, and J has moments of all orders below sigma. This
pays the complete receiver and source overshoots in UCT8. Together
with the source wrong-color bound and the centered curvature budget,
it yields the stated uncapped O(alpha) receiver integral.

## 3. The spatial rates follow on the same actual population

The GRB common-ball comparison was independently reconstructed in
`comm_audit_chronological_trace_and_growing_receiver.md`. For
`|v|<=R`, its normalized B_R receiver density costs `C R^sigma`
against J. Binary absolute error commutes with the average, so UCT9
gives UCT10 without a count cap or an additional square root.

The average preserves the sharp spatial alpha/q modulus. With
threshold `alpha s/(16q)`, opposite clean level sets are separated
by at least a fixed constant times `exp(-s/4)`. Therefore a spatial
Gaussian of width `exp(-s)` incurs only the displayed small tail,
and the actual source classifier error is `C R^sigma/s`. The
velocity cutoff is paid by Q's own tail, not by P's occupation.

With only the beta-moment premise, balancing that term against
`R^(-beta)` gives exponent `beta/(sigma+beta)`. In the specific
DSC compact-anchor application, DSC3.2's one fixed compact receiving
annulus and TSC's preservation of the initial law justify the stronger
`Q(sup|V|>R)<=C R^(-sigma)` bound. The large/small-jump maximum
argument needs no sigma-th velocity moment. Balancing instead
`R^sigma/s` with `R^(-sigma)` gives the claimed `C s^(-1/2)` rate.

The exact DSC source, frozen
`05030514477db8193b9b0181d14d1831ad114ec6`, was read in full in
the companion GRB audit. The stronger tail is correctly restricted
to that compact initial family.

## 4. Scope of the chronological use

CGT uses only the actual upper stable bound, evenness, kinetic
identity and retained initial tag. Those hypotheses hold for Q, so
its future-kernel and same-posterior comparisons apply with Q's
own posterior. UCT can therefore supply their rate without the
count-logarithm factor. This does not give a common additive forward
generator on arbitrary tests, transfer estimates to a new scalar
process, or force the two incoming colors to overlap. The manuscript
retains all of those remaining obligations.
