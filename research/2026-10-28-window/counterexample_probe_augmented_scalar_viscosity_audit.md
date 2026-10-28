# Independent audit of augmented scalar viscosity controls

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in ASV1--ASV5.
Frozen source: `reset_trace_augmented_scalar_viscosity_holder.md`,
`cbef58ecc2b2f208b3ba33bf1322417d9d2b2a63`.

This is a fresh delta reconstruction beyond the separately audited UAT
(`counterexample_probe_nonproduct_ui_transfer_audit.md`,
638cc6f94492a1e939b97010f50cd9747c92d207). The theorem is an independent
fixed-exponent PDE proof of the existing proper-class row-window result,
not a resolution of the unrestricted target.

## 1. Augmented compact class

Retain the scalar reference A as a coordinate, together with the bounded
even multiplier k. On every finite increment annulus, joint convergence
of A and weak-star convergence of k give weak L2 convergence of k-A.
Lower semicontinuity and annular exhaustion preserve the global square
budget. Its squared norm is jointly convex in (A,k). Thus the stated
augmented class is compact, metrizable and convex. Translation in the
kinetic base, the full-time reflection, and increment dilation preserve
the same class. UAT's fixed-control reverse-Fatou argument and dense
near-minimizer selection therefore apply without a new product Jensen
identity.

## 2. The cutoff need not remain in the control class

The literal small-jump cutoff is lambda, not the selected state-dependent
A. Its exact factorized part is

    (A(z),lambda) dot (1_(|w|>=r),1_(|w|<r)),

whose factor norm product is at most sqrt(Lambda^2+lambda^2), uniformly
in r. Its residual is (k-A)1_(|w|>=r), whose GLOBAL logarithmic square
budget is at most B. Therefore EAD, the actual entropy theorem underlying
EDH, gives the uniform actual occupation entropy needed by UAT.

The cutoff coefficient generally leaves the original scalar global
control class because lambda-A persists through infinitely many small
logarithmic scales. The source states this explicitly. It causes no
loss: the proof needs the cutoff law's stable bounds, literal Markov
construction/restart and entropy bound, all verified by the displayed
decomposition. The cutoff operator error is taken on a fixed smooth
test after mollification, while the entropy constant remains independent
of that later cutoff choice. Thus UAT's order of limits is valid.

The initial wording attributing actual entropy directly to EDH was
corrected to EAD during this audit; no mathematical formula changed.
The exterior-payoff restriction from the UAT audit is retained.

## 3. Reference growth and scale invariance

The same-law residual absorption gives both signs of the viscosity
growth estimate using M_B^-(-u)=-M_B^+u. The scalar reference is a
control, so no statewise reference field must converge in this step.
The exact global class is invariant under w->Rw, and the entropy factor
norm and remainder budget remain uniform at every scale. The existing
nested-box growth argument therefore gives one positive Euclidean
exponent gamma depending only on the structural parameters and B.

For an ancient continuous profile, remote-velocity clipping costs
O(R^(alpha-sigma)), its norm is O(R^alpha), and the equal-time estimate
gains R^-gamma. Thus alpha<min(gamma,sigma,1) gives the written
phase-constant Liouville conclusion, including the terminal cap by
continuity. No arbitrary Borel exterior trace is used here.

## 4. Nested sliding classes and operator stability

Each finite window is a closed convex constraint on the augmented pair;
countably many rational centers suffice by continuity of window
integrals. Increasing the length gives nested compact classes. Their
intersection is exactly the global class because every compact annulus
eventually fits inside a permitted window and monotone exhaustion pays
the full integral.

At a patched contact, choose near-optimizing pairs from the increasing-
length classes and extract a joint subsequence. The limit lies in the
global class. The middle increment annulus passes by local uniform
receiving convergence and weak-star coefficient pairing. The smooth
patch pays small increments uniformly; alpha-growth with alpha<sigma
pays the large tail. Conversely every fixed global control belongs to
every sliding class. These two bounds give the required extremal
convergence, without selecting any common scalar over phase bases.

## 5. Fixed-alpha failure contradiction

Fix alpha below the reference gamma BEFORE taking a failure sequence.
If some finite window has a uniform weighted same-time alpha bound,
STF2 already suffices; otherwise choose increasing window lengths and
unbounded seminorms at that same alpha. All STF normalizations preserve
the augmented sliding class. The ancient sharp limit retains its two
distinct equal-time normalized values.

For essential sources, the original truncated extremal is continuous
in the base because the family of fixed-control integrals has one
common continuity modulus, supplied by the local classical jets and
bounded kernel range. Therefore the a.e. inequality extends before
inserting the touching patch, with the explicitly paid remote tail.
The nested-class operator passage gives a homogeneous global-class
sandwich. The reference Liouville theorem contradicts the sharp pair.

This proves the stated RWL conclusion by a route independent of
sharp-profile actual-law realization and the outer label limit. Its
scope still excludes arbitrary full-amplitude radial activity on every
logarithmic scale; no estimate on the sufficient window length is claimed.
